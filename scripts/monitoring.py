"""Publication-relative UTC windows and source-separated offline calculations."""
import json
from datetime import datetime, timedelta

date = datetime.fromisoformat


def windows(age):
    if age < 72:
        light, detail = int(age//3)*3, int(age//6)*6
        return light, detail, light+3, detail+6
    if age < 168:
        current, step = int(age//24)*24, 24
    elif age < 720:
        current, step = int(age//168)*168, 168
    else:
        current, step = 720+int((age-720)//168)*168, 168
    following = min(720,current+step) if age<720 else current+step
    return current,current,following,following


def schedule(cfg,v,pub,at):
    age=(at-pub).total_seconds()/3600
    light,detail,nl,nd=windows(max(age,0))
    counters=pub+timedelta(hours=nl if cfg.get(f"{v}:{light}:data") else light)
    key=f"{v}:{detail}"
    reports=pub+timedelta(hours=nd)
    if not cfg.get(key):
        for kind in ("summary","traffic","playback","deviceType","country","retention"):
            sub=key+":"+kind
            if cfg.get(sub): continue
            tried=cfg.get(sub+":attempt")
            retry=date(tried)+timedelta(hours=6 if age<72 else 24) if tried else pub
            reports=min(reports,retry)
    return max(at,counters),max(at,reports)


def ready(c,at):
    cfg=dict(c.execute("select key,value from config"))
    if cfg.get("monitor_status") not in (None,"ok") and cfg.get("monitor_failed"):
        if at-date(cfg["monitor_failed"])<timedelta(hours=1): return False
    if not cfg.get("monitor_started"): return True
    if at-date(cfg["last_discovery"])>=timedelta(days=1): return True
    for v,published in c.execute("select id,published from uploads where episode is not null"):
        if cfg.get("visibility:"+v)=="public" and min(schedule(cfg,v,date(published),at))<=at:
            return at-date(cfg["last_discovery"])>=timedelta(minutes=10)
    return False


def calculate(rows):
    previous={}
    for stamp,source,raw in rows:
        m=json.loads(raw)
        old,last,rate,span=previous.get(source,({},stamp,None,0))
        hours=(date(stamp)-date(last)).total_seconds()/3600
        values={}
        flags=[]
        views=m.get("views")
        if views:
            for k in ("likes","comments","engagedViews","subscribersGained"):
                if m.get(k) is not None: values[k+"Per100Views"]=100*m[k]/views
        for k in ("views","engagedViews","estimatedMinutesWatched","averageViewDuration","averageViewPercentage"):
            if m.get(k) is not None and old.get(k) is not None:
                values[k+"Delta"]=m[k]-old[k]
        if "engagedViews" in m: values["engagedViews"]=m["engagedViews"]
        speed=None
        if source=="data" and hours>0 and "viewsDelta" in values:
            speed=values["viewsDelta"]/hours
            values.update(intervalHours=hours,viewsPerHour=speed)
            if speed<0: flags.append("counter decreased")
            if rate is not None and min(speed,rate)>=0:
                change=speed-rate
                values["changeInViewsPerHour"]=change
                values["viewsPerHourSquared"]=2*change/(span+hours)
                if abs(change)>=max(10,abs(rate)*.5):
                    flags.append("acceleration" if change>0 else "deceleration")
        if abs(values.get("averageViewPercentageDelta",0))>=10: flags.append("average viewed shifted")
        if source.endswith("-curve"):
            shared=m.keys() & old.keys()
            if shared:
                pos=max(sorted(shared),key=lambda x:abs(m[x]-old[x]))
                delta=m[pos]-old[pos]
                values.update(elapsedFraction=float(pos),largestWatchRatioChange=delta,matchedBins=len(shared))
                if abs(delta)>=.1: flags.append("retention shifted")
        previous[source]=(m,stamp,speed,hours)
        if values or flags:
            yield dict(observed=stamp,source=source,previous=last if hours else None,
                       metrics={k:round(x,5) for k,x in values.items() if x is not None},flags=flags)


def trends(c,folder):
    output=[]
    for v, in c.execute("select id from uploads where episode is not null"):
        rows=c.execute("""select observed,source,metrics from snapshots where video=?
            union all select observed,source||'-curve',curve from retention where video=? order by 1,2""",(v,v))
        output.extend(dict(video=v,**entry) for entry in calculate(rows))
    for name,rows in (("trends",output),("review_queue",[r for r in output if r["flags"]])):
        path=folder/(name+".json")
        tmp=path.with_suffix(".tmp")
        tmp.write_text(json.dumps(rows,indent=2,allow_nan=False),encoding="utf8")
        tmp.replace(path)
