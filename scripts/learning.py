"""Descriptive comparisons. Never pool different sources or observation ages."""
from collections import defaultdict
from statistics import median
from datetime import datetime,timedelta
import json,hashlib
from quality import write

def map_curve(points,seconds,scenes,events):
    result=[]
    ordered=sorted((float(x)*seconds,y) for x,y in points.items())
    for (a,b),(t,y) in zip(ordered,ordered[1:]):
        if y>=b: continue
        nearby=[e for e in events if a-.5<=e["second"]<=t+.5]
        checks=["opening clarity" if a<2 else "setup length" if t<seconds*.35 else
                "ending or loop" if t>=seconds*.85 else "scene clarity"]
        checks.extend({"dialogue":"dialogue density","camera":"transition readability",
          "punchline":"joke timing or predictability","reaction":"reaction delay"}.get(e["type"],"cue timing") for e in nearby)
        result.append(dict(review_hypotheses=sorted(set(checks)),interval=[round(a,3),round(t,3)],delta=round(y-b,5),
            scenes=[s["scene_id"] for s in scenes if s["start_sec"]<=t and s["end_sec"]>=a],
            nearby=nearby))
    return sorted(result,key=lambda x:x["delta"])

def features(data,published):
    d={**data,"duration":"<30s" if data["duration"]<30 else "30s+",
       "window":f"UTC {published.hour//6*6:02d}-{published.hour//6*6+5:02d}"}
    for k,val in d.items():
        for v in val if isinstance(val,list) else [val]:
            if v is not None and v!="": yield k,str(v)

def report(c,folder,at,definitions):
    stamp=at.isoformat(timespec="microseconds")
    cfg=dict(c.execute("select key,value from config"))
    uploads=c.execute("select uploads.*,creative,timeline,events from uploads left join episodes on episode=episodes.id order by published desc").fetchall()
    linked=[u for u in uploads if u["episode"]]
    lines=["# Channel review",f"Tracked Shorts {len(linked)} | Unlinked {len(uploads)-len(linked)}",
           "Last successful sync "+cfg.get("last_sync","unavailable"),"Last discovery "+cfg.get("last_discovery","unavailable"),
           "All values are observations. Reports can lag. Missing values are unknown.",
           "## Recent uploads and missing analytics"]
    recent=[u for u in linked if at-timedelta(days=7)<=datetime.fromisoformat(u["published"])<=at]
    lines.append(f"Published in the past 7 days {len(recent)} | "+", ".join(u["episode"] for u in recent))
    pools=defaultdict(dict)
    drops={}
    for u in uploads:
        v=u["id"]
        ep=u["episode"]
        if cfg.get("visibility:"+v)=="missing":
            lines.append(f"- {v} missing from discovery. Verify access and data removal before further analysis.")
            continue
        if not ep:
            lines.append(f"- Unlinked {v} ({u['confidence']})")
            continue
        pub=datetime.fromisoformat(u["published"])
        creative=json.loads(u["creative"])
        lines.append(f"### {ep} | {v} | published {pub.isoformat()}")
        latest={}
        for row in c.execute("select * from snapshots where video=? order by observed desc",(v,)):
            age=(datetime.fromisoformat(row["observed"])-pub).total_seconds()/3600
            for k,val in json.loads(row["metrics"]).items():
                if val is None: continue
                latest.setdefault(k,(val,row["observed"],row["source"]))
                if k not in ("views","engagedViews","averageViewPercentage","stayedToWatch","averageViewDuration"): continue
                for h in (6,24,48,72,168,720):
                    if abs(age-h)<=.1*h:
                        pool=pools[h,row["source"],k]
                        if ep not in pool or abs(age-h)<abs(pool[ep][1]-h):
                            pool[ep]=(val,age,list(features(creative,pub)))
        for k,(val,date,src) in latest.items():
            lines.append(f"- {k} {val} ({src}, {date})")
        ret=c.execute("select * from retention where video=? order by observed desc limit 1",(v,)).fetchone()
        if ret and (u["seconds"]!=creative["duration"] or "inferred" in u["confidence"]):
            lines.append("- Retention available. Scene mapping blocked pending cut verification.")
        elif ret:
            drops[ep]=map_curve(json.loads(ret["curve"]),creative["duration"],json.loads(u["timeline"]),json.loads(u["events"]))
            lines.append(f"- Retention {ret['observed']} {ret['source']} | largest drops near beats (hypotheses only) "+json.dumps(drops[ep][:3]))
        lines.append("- Unavailable "+", ".join(sorted(set(definitions)-set(latest)-({"retention"} if ret else set()))))
        fb=c.execute("select * from feedback where video=? order by observed desc limit 1",(v,)).fetchone()
        if fb: lines.append("- Sampled comment keywords, unrepresentative "+fb["themes"])
    lines+=["## Matched comparisons","Within 10% of age. Medians by feature. Ranks describe the observed sample only."]
    findings=[]
    for (h,src,k),pool in sorted(pools.items()):
        if len(pool)<2: continue
        rank=sorted(pool,key=lambda ep:pool[ep][0])
        lines.append(f"### {h}h {src} {k} | n={len(pool)}")
        if pool[rank[0]][0]!=pool[rank[-1]][0]:
            lines.append(f"Highest {rank[-1]} ({pool[rank[-1]][0]}) | lowest {rank[0]} ({pool[rank[0]][0]})")
        groups=defaultdict(lambda:defaultdict(dict))
        for ep,(value,age,attrs) in pool.items():
            for key,label in attrs:
                groups[key][label][ep]=[value,round(age,2)]
        for key,g in groups.items():
            if not g: continue
            stats={label:dict(n=len(rows),median=median(r[0] for r in rows.values()),evidence=rows) for label,rows in g.items()}
            lines.append(f"- {key} "+", ".join(f"{label} {s['median']} (n={s['n']})" for label,s in stats.items()))
            if len(g)<2: continue
            independent=sum(len(a) for a in g.values())==len(set().union(*g.values()))
            enough=independent and min(len(a) for a in g.values())>=3 and len(set(s["median"] for s in stats.values()))>1
            findings.append(dict(feature=key,metric=k,source=src,hours=h,groups=stats,
                confidence="exploratory" if enough else "insufficient",
                alternatives=["topic popularity","distribution and audience mix","reporting delay","other creative differences"],
                experiment=f"Vary {key} across original stories with similar topics and length. Compare {k} at {h}h." if enough else None))
    suggestions=list(dict.fromkeys(f["experiment"] for f in findings if f["experiment"]))
    lines+=["## Next experiments",*(suggestions or ["Insufficient comparable evidence. Collect more matched episodes."])]
    tests={}
    for row in c.execute("select * from experiments"):
        arms=json.loads(row["arms"])
        results={str(key):{e:[data[0],round(data[1],2)] for e,data in pool.items() if e in arms}
                 for key,pool in pools.items() if any(e in arms for e in pool)}
        tests[row["id"]]=dict(hypothesis=row["hypothesis"],created=row["created"],arms=arms,outcomes=results)
        lines.append(json.dumps(tests[row["id"]]))
    payload=dict(patterns=findings,recommendations=suggestions,retention=drops,experiments=tests)
    fingerprint=hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
    last=c.execute("select memory from findings order by created desc limit 1").fetchone()
    if last and json.loads(last[0])["fingerprint"]==fingerprint:
        memory=json.loads(last[0])
    else:
        memory=dict(updated=stamp,fingerprint=fingerprint,**payload)
        if c.execute("select 1 from findings where created=?",(stamp,)).fetchone():
            stamp=datetime.now(at.tzinfo).isoformat(timespec="microseconds")
            memory["updated"]=stamp
        c.execute("insert into findings values(?,?)",(stamp,json.dumps(memory)))
        c.commit()
    write(folder/"creative_learning.json",memory)
    body="\n\n".join(lines)
    (folder/"report.md").write_text(body,encoding="utf8")
    weekly=folder/at.strftime("week-%G-%V.md")
    weekly.write_text(body,encoding="utf8")
    return memory

