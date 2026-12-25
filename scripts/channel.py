"""Local channel ledger. UTC observation times, immutable sparse snapshots."""
import argparse,csv,json,math,re,sqlite3,sys
from datetime import datetime,timezone,timedelta
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from collections import Counter
from youtube_read import API,Failure,connect,disconnect,METRICS
from quality import ROOT,read,write,digest,require

BASE=ROOT/"analytics"
DEFS=dict(zip(METRICS.split(","),["Short starts/replays since 2025-03-31","continued watching",
    "likes","comments","shares","minutes watched","mean seconds","mean percent",
    "subscriptions gained","subscriptions lost"],strict=True),
    returningViewers="Studio returning viewers",stayedToWatch="Studio stayed percent",
    swipedAway="Studio swipe percent",traffic="views by source",retention="watch ratio by elapsed fraction")
DEFS.update(country="views by country",deviceType="views by device",shortsFeedViews="SHORTS_FEED playback views",
            playback="views by playback location", shortsFeedEngaged="SHORTS_FEED engaged views")
HOURS=[6,24,48,72,168,720]
def now(): return datetime.now(timezone.utc).replace(microsecond=0)
def dt(s):
    require(s,"Supply timestamp")
    v=datetime.fromisoformat(s)
    require(v.tzinfo is not None,"Include UTC offset")
    return v.astimezone(timezone.utc)
def db(folder=BASE):
    folder.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(folder/"channel.sqlite3",timeout=15)
    c.row_factory=sqlite3.Row
    c.execute("pragma foreign_keys=on")
    version=c.execute("pragma user_version").fetchone()[0]
    require(version<=1,"Unknown database schema")
    if version==0:
        c.executescript("""
        BEGIN;
        CREATE TABLE config(key TEXT PRIMARY KEY,value TEXT);
        CREATE TABLE definitions(metric TEXT PRIMARY KEY,meaning TEXT);
        CREATE TABLE episodes(id TEXT PRIMARY KEY,filename TEXT,creative JSON,metadata JSON,timeline JSON,events JSON);
        CREATE TABLE uploads(id TEXT PRIMARY KEY,url TEXT,title TEXT,published TEXT,seconds REAL,channel TEXT,
            episode TEXT UNIQUE REFERENCES episodes,confidence TEXT,status TEXT);
        CREATE TABLE snapshots(video TEXT REFERENCES uploads,observed TEXT,source TEXT,metrics JSON,
            PRIMARY KEY(video,observed,source));
        CREATE TABLE retention(video TEXT REFERENCES uploads,observed TEXT,source TEXT,curve JSON,
            PRIMARY KEY(video,observed,source));
        CREATE TABLE feedback(video TEXT REFERENCES uploads,observed TEXT,themes JSON,PRIMARY KEY(video,observed));
        CREATE TABLE findings(created TEXT PRIMARY KEY,memory JSON);
        CREATE TABLE experiments(id TEXT PRIMARY KEY,created TEXT,hypothesis TEXT,arms JSON);
        CREATE TABLE failures(at TEXT,operation TEXT,reason TEXT);
        PRAGMA user_version=1;
        COMMIT;
        """)
    existing=dict(c.execute("select metric,meaning from definitions"))
    c.executemany("insert or ignore into definitions values(?,?)",[(k,v) for k,v in DEFS.items() if k not in existing])
    c.commit()
    require(c.execute("pragma quick_check").fetchone()[0]=="ok" and not c.execute("pragma foreign_key_check").fetchall(),"Ledger integrity")
    return c

def setting(c,key,value=None):
    if value is not None:
        c.execute("insert or replace into config values(?,?)",(key,value))
    row=c.execute("select value from config where key=?",(key,)).fetchone()
    return row[0] if row else None

def vid(value):
    u=urlsplit(value)
    if u.hostname in ("youtube.com","www.youtube.com","m.youtube.com","youtu.be"):
        value=parse_qs(u.query).get("v",[u.path.rstrip("/").split("/")[-1]])[0]
    require(re.fullmatch(r"[-\w]{11}",value,re.ASCII),"Invalid video ID")
    return value

def add_package(c,p):
    r=read(p)
    require(r["stage"]=="final" and r["status"]=="PASS","Need passing final")
    from quality import decision,phase_b,inspect
    f=(ROOT/r["video"]).resolve()
    require(p.resolve().parent==(ROOT/"episodes"/r["episode"]/"qa"/f.stem).resolve(),"Wrong package location")
    require(read(p.parent/"review.json")==r["review"],"Review changed")
    phase_b(ROOT/"episodes"/r["episode"],f,"final")
    require(decision(r["review"],inspect(f,p.parent),"final",True)["status"]=="PASS","Recheck final package")
    if c.execute("select 1 from episodes where id=?",(r["episode"],)).fetchone():
        require(not c.execute("select 1 from uploads where episode=?",(r["episode"],)).fetchone(),"Already tracked")
        
    require(f.parent==ROOT/"exports" and digest(f)==r["sha256"] and digest(p.parent/"cover.png")==r["cover_sha256"],"Package changed")
    c.execute("insert into episodes values(?,?,?,?,?,?) on conflict(id) do update set filename=excluded.filename,creative=excluded.creative,metadata=excluded.metadata,timeline=excluded.timeline,events=excluded.events",(r["episode"],f.name,*map(json.dumps,
              [r["creative"],r["review"]["metadata"],r["timeline"],r["events"]])))

def link(c,v,ep,confidence="confirmed"):
    row=c.execute("select * from uploads where id=?",(v,)).fetchone()
    require(row and row["episode"] in (None,ep),"Unknown or already linked video")
    c.execute("update uploads set episode=?,confidence=?,status='tracked' where id=?",(ep,confidence,v))

def identify(c,row):
    matches=[]
    for e in c.execute("select * from episodes"):
        meta=json.loads(e["metadata"])
        if row["title"].casefold() not in [s.casefold() for s in [e["id"],Path(e["filename"]).stem,*meta["titles"]]]: continue
        if abs(row["seconds"]-json.loads(e["creative"])["duration"])>1: continue
        if not meta.get("published") or abs((dt(meta["published"])-dt(row["published"])).total_seconds())>3600: continue
        matches.append(e["id"])
    return matches

def discover(c,api):
    channel,playlist=api.channel()
    require(setting(c,"channel") in (None,channel),"Different channel. Use a separate ledger.")
    setting(c,"channel",channel)
    setting(c,"profile",json.dumps(api.profile))
    seen=set()
    for page in api.pages(playlist):
        for item in page:
            s=item["snippet"]
            if s["channelId"]!=channel: continue
            v=vid(item["id"])
            seen.add(v)
            match=re.fullmatch(r"P(?:(\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",item["contentDetails"]["duration"])
            if not match: continue
            seconds=sum(int(x or 0)*k for x,k in zip(match.groups(),[86400,3600,60,1]))
            published=dt(s["publishedAt"]).isoformat()
            c.execute("""insert into uploads values(?,?,?,?,?,?,NULL,'unknown','unlinked')
              on conflict(id) do update set title=excluded.title,published=excluded.published,
              seconds=excluded.seconds,channel=excluded.channel""",
              (v,"https://www.youtube.com/watch?v="+v,s["title"],published,seconds,channel))
            row=c.execute("select * from uploads where id=?",(v,)).fetchone()
            public=item["status"]["privacyStatus"]=="public"
            setting(c,"visibility:"+v,item["status"]["privacyStatus"])
            if public and not row["episode"]:
                matches=identify(c,row)
                if len(matches)==1 and not c.execute("select 1 from uploads where episode=?",matches).fetchone():
                    link(c,v,matches[0],"unique title/time/duration")
                elif matches:
                    c.execute("update uploads set confidence='ambiguous' where id=?",(v,))
            yield v,item.get("statistics",{}),public

    for row in c.execute("select id from uploads where channel=?",(channel,)):
        if row["id"] not in seen:
            setting(c,"visibility:"+row["id"],"missing")

def snapshot(c,v,at,source,data):
    if data:
        before=c.execute("select metrics from snapshots where video=? and observed=? and source=?",(v,at,source)).fetchone()
        merged=json.loads(before[0]) if before else {}
        require(all(k not in merged or merged[k]==x for k,x in data.items()),"Conflicting snapshot")
        c.execute("insert or replace into snapshots values(?,?,?,?)",(v,at,source,json.dumps(merged|data,allow_nan=False)))

def curve(c,v,at,source,points):
    if points:
        require(all(0<=float(k)<=1 and math.isfinite(y) and y>=0 for k,y in points.items()),"Invalid retention")
        old=c.execute("select curve from retention where video=? and observed=? and source=?",(v,at,source)).fetchone()
        require(not old or json.loads(old[0])==points,"Conflicting snapshot")
        c.execute("insert or ignore into retention values(?,?,?,?)",(v,at,source,json.dumps(points)))

def manual(c,path,observed=None):
    headers=dict(zip(["Views","Engaged views","Likes","Comments","Shares","Watch time (hours)",
        "Average view duration","Average percentage viewed (%)","Subscribers gained","Subscribers lost",
        "Returning viewers","Stayed to watch (%)","Swiped away (%)"],list(DEFS)))
    curves={}
    with path.open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            raw=row.get("video") or row.get("Content")
            if raw=="Total": continue
            v=vid(raw)
            at=dt(row.get("observed") or observed).isoformat()
            u=c.execute("select published from uploads where id=?",(v,)).fetchone()
            require(u and dt(u[0])<=dt(at)<=now(),"Register upload and verify observation time")
            data={}
            for key,value in row.items():
                k=headers.get(key,key)
                if k not in DEFS or k in ("traffic","retention","country","deviceType","playback") or value in ("","-","—","N/A",None): continue
                parts=value.strip().rstrip("%").replace(",","").split(":")
                n=sum(float(x)*60**i for i,x in enumerate(reversed(parts)))
                require(math.isfinite(n) and n>=0,"Invalid measurement")
                if k in ("stayedToWatch","swipedAway"): require(n<=100,"Invalid measurement")
                data[k]=n*60 if key=="Watch time (hours)" else n
            snapshot(c,v,at,"studio",data)
            if row.get("elapsed"):
                batch=curves.setdefault((v,at),{})
                pos=str(float(row["elapsed"]))
                require(pos not in batch or batch[pos]==float(row["ratio"]),"Conflicting snapshot")
                batch[pos]=float(row["ratio"])
            else:
                require(data,"No recognized measurements")
    for (v,at),points in curves.items(): curve(c,v,at,"studio",points)

def themes(lines,names):
    patterns={"jokes":r"lol|funny|joke|laugh|😂","story requests":r"next|please|part 2",
              "animation":r"motion|animation|drawing|artwork","confusion":r"confus|don't get|what happened",
              "positive":r"love|great|amazing|brilliant","criticism":r"should|too slow|fix|could improve"}
    counts=Counter()
    for line in lines:
        for k,p in patterns.items():
            if re.search(p,line,re.I): counts[k]+=1
        for name in names:
            if name and name.casefold() in line.casefold():
                for k,p in [("favorite","love|best|favorite"),("requested","next|please|make")]:
                    if re.search(p,line,re.I): counts[k+" "+name]+=1
    return dict(sample=len(lines),counts=dict(counts))

def due(age):
    return max([n for n in HOURS if n<=age]+([720+168*int((age-720)//168)] if age>=720 else [0]))

def collect(c,api,at,baseline=False):
    from monitoring import windows
    stamp=at.isoformat()
    errors=0
    items=list(discover(c,api))
    from footytoons import match_first
    match_first(c,items)
    setting(c,"verified",stamp)
    setting(c,"profile:"+stamp,setting(c,"profile"))
    c.commit()
    for v,stats,public in items:
        row=c.execute("select * from uploads join episodes on episode=episodes.id where uploads.id=?",(v,)).fetchone()
        if not row or not public: continue
        start=dt(row["published"])
        age=(at-start).total_seconds()/3600
        if age<0: continue
        light,slot,_,_=windows(age)
        key=f"{v}:{slot}"
        counter=f"{v}:{light}:data"
        if stats and (baseline or not setting(c,counter)):
            snapshot(c,v,stamp,"data",{k:int(stats[m]) for k,m in
                [("views","viewCount"),("likes","likeCount"),("comments","commentCount")] if m in stats})
            setting(c,counter,stamp)
        if setting(c,key): continue
        complete=True
        for kind,dim,metric in [("summary","",METRICS),("traffic","insightTrafficSourceType","views"),
                                 ("country","country","views"),("deviceType","deviceType","views"),
                                 ("playback","insightPlaybackLocationType","views,engagedViews"),
                                 ("retention","elapsedVideoTimeRatio","audienceWatchRatio"),("comments","","")]:
            sub=key+":"+kind
            if kind=="comments" and (slot!=due(age) or setting(c,"comments403:"+v)): continue
            if setting(c,sub): continue
            tried=setting(c,sub+":attempt")
            if tried and (at-dt(tried)).total_seconds()<(21600 if age<72 else 86400):
                complete=False
                continue
            setting(c,sub+":attempt",stamp)
            try:
                if kind=="comments":
                    counts=themes(api.comments(v),json.loads(row["creative"]).get("footballers") or [])
                    c.execute("insert or ignore into feedback values(?,?,?)",(v,stamp,json.dumps(counts)))
                else:
                    rows=api.report(v,str((start-timedelta(days=1)).date()),str(at.date()),dim,metric)
                    if not rows:
                        setting(c,sub+":state","no rows (possible delay or suppression)")
                        if age-slot>=48:
                            setting(c,sub,"unavailable")
                            continue
                        complete=False
                        continue
                    if kind=="retention":
                        curve(c,v,stamp,"analytics",{str(r[dim]):r[metric] for r in rows})
                    else:
                        if kind=="playback":
                            values={"playback":{r[dim]:r.get("views") for r in rows}}
                            for r in rows:
                                if r[dim]=="SHORTS_FEED":
                                    values.update(shortsFeedViews=r.get("views"),shortsFeedEngaged=r.get("engagedViews"))
                        else:
                            values=rows[0] if not dim else {kind:{r[dim]:r[metric] for r in rows}}
                        snapshot(c,v,stamp,"analytics-"+kind,values)
                setting(c,sub,stamp)
                setting(c,sub+":state","received")
            except Failure as e:
                setting(c,sub+":state",str(e))
                if "Reconnect" in str(e) or str(e)=="HTTP 401":
                    c.commit()
                    raise
                c.execute("insert into failures values(?,?,?)",(stamp,kind,str(e)))
                if kind=="comments" and str(e)=="HTTP 403":
                    setting(c,sub,"unavailable")
                    setting(c,"comments403:"+v,stamp)
                else:
                    complete=False
                    errors+=1
        if complete: setting(c,key,stamp)
        c.commit()
    setting(c,"last_discovery",stamp)
    if not errors: setting(c,"last_sync",stamp)
    c.commit()
    return errors


def main():
    from learning import report
    p=argparse.ArgumentParser()
    cmds=p.add_subparsers(dest="action",required=True)
    for action in ("init","connect","disconnect","sync","monitor","status","health","report","unlinked"):
        cmds.add_parser(action)
    cmds.add_parser("package").add_argument("path",type=Path)
    reg=cmds.add_parser("register")
    reg.add_argument("episode")
    reg.add_argument("url")
    reg.add_argument("--published")
    imp=cmds.add_parser("import")
    imp.add_argument("path",type=Path)
    imp.add_argument("--observed")
    cmds.add_parser("experiment").add_argument("path",type=Path)
    a=p.parse_args()
    if a.action=="connect":
        connect()
        print("Consent received. Run sync.")
        return
    if a.action=="disconnect":
        disconnect()
        print("Grant revoked and local token removed. Follow the data removal instructions.")
        return
    c=db()
    errors=0
    try:
        with c:
            if a.action in ("sync","monitor"):
                from monitoring import ready
                at=now()
                if a.action=="monitor" and not ready(c,at): return
                errors=collect(c,API(),at,a.action=="monitor" and not setting(c,"monitor_started"))
                if a.action=="monitor":
                    setting(c,"monitor_started",at.isoformat())
                    setting(c,"monitor_status","partial" if errors else "ok")
            elif a.action=="status":
                for key in ("monitor_started","monitor_status","last_discovery","last_sync","monitor_failed"):
                    print(key,setting(c,key))
                for row in c.execute("select * from failures order by rowid desc limit 5"):
                    print(*row)
                return
            elif a.action=="health":
                api=API()
                channel,_=api.channel()
                if setting(c,"channel") not in (None,channel): raise Failure("Channel ID mismatch")
                print("Verified",api.profile,"Last sync",setting(c,"last_sync"))
                return
            elif a.action=="package":
                add_package(c,a.path)
            elif a.action=="register":
                v=vid(a.url)
                if a.published:
                    e=c.execute("select * from episodes where id=?",(a.episode,)).fetchone()
                    require(e,"Index passing package first")
                    c.execute("insert or ignore into uploads values(?,?,?,?,?,?,NULL,'unknown','unlinked')",
                        (v,"https://www.youtube.com/watch?v="+v,json.loads(e["metadata"])["recommended"],
                         dt(a.published).isoformat(),json.loads(e["creative"])["duration"],setting(c,"channel")))
                link(c,v,a.episode)
            elif a.action=="unlinked":
                for row in c.execute("select id,published,confidence from uploads where episode is null"):
                    print(*row)
                return
            elif a.action=="import":
                manual(c,a.path,a.observed)
            elif a.action=="experiment":
                exp=read(a.path)
                arms=exp["arms"]
                require(len(set(arms.values()))>=2 and exp["hypothesis"].strip(),"Specify distinct arms")
                for ep in arms:
                    require(not c.execute("select 1 from episodes where id=?",(ep,)).fetchone()
                        and not (ROOT/"episodes"/ep/"animation_plan.json").exists(),"Register before production")
                c.execute("insert into experiments values(?,?,?,?)",(exp["id"],now().isoformat(),exp["hypothesis"],json.dumps(arms)))
        report(c,BASE,now(),DEFS)
        from footytoons import review
        review(c,BASE,now(),HOURS,due)
        from monitoring import trends
        trends(c,BASE)
        print("Report",BASE/"report.md")
        if errors: raise Failure("Partial sync. Check failures table.")
    except Exception as e:
        reason=str(e) if isinstance(e,Failure) else type(e).__name__
        if a.action=="monitor":
            setting(c,"monitor_status",reason)
            setting(c,"monitor_failed",now().isoformat())
        c.execute("insert into failures values(?,?,?)",(now().isoformat(),a.action,reason))
        c.commit()
        raise
    finally:
        c.close()

def a_safe_error(e):
    return type(e) is ValueError and len(e.args)==1 and str(e) in {
        "Supply timestamp","Include UTC offset","Register upload and verify observation time",
        "Unknown or already linked video","Index passing package first","Invalid video ID",
        "Different channel. Use a separate ledger.","Need passing final","No recognized measurements",
        "Conflicting snapshot","Invalid retention","Review changed","Package changed","Already tracked"}

if __name__=="__main__":
    try: main()
    except Exception as e:
        print(str(e) if isinstance(e,Failure) or (a_safe_error(e))
              else type(e).__name__+". Check inputs and Phase C setup.",file=sys.stderr)
        sys.exit(1)

