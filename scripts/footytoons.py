"""Read-only tracking for the owner-reported Phase D upload. No release decisions."""
import json
from datetime import datetime, timedelta
from quality import ROOT, read, digest, require
from learning import map_curve

EP = "ronaldo-pele-never-ending-race"


def match_first(c, items):
    if c.execute("select 1 from uploads where episode=?", (EP,)).fetchone():
        return
    folder = ROOT / "episodes" / EP
    tracking = read(folder / "publishing/tracking.json")
    candidates = []
    for v, _, public in items:
        row = c.execute("select * from uploads where id=?", (v,)).fetchone()
        title = row["title"].casefold().replace("é", "e")
        if public and not row["episode"] and abs(row["seconds"]-tracking["duration_seconds"]) <= 1:
            if ("ronaldo" in title or "cr7" in title) and "pele" in title:
                candidates.append(v)
    if len(candidates) != 1:
        return
    master = ROOT / "exports/final/ronaldo_pele_never_ending_race_FINAL.mp4"
    render = read(folder / "phase_d/render.json")
    require(digest(master) == render["sha256"] == tracking["sha256"], "Master mismatch")
    scenes = read(folder / "storyboard.json")["scenes"]
    cuts = read(folder / "phase_d/motion.json")["cuts"]
    require([s["start_frame"] for s in scenes] == [0]+[x["frame"] for x in cuts]
            and scenes[-1]["end_frame_exclusive"] == render["frames"] == 1200, "Timing mismatch")
    audio = read(folder / "audio/audio_plan.json")
    events = [dict(second=x["frame"]/30, type="camera") for x in cuts]
    events += [dict(second=x["start_sec"], type="dialogue" if x["bus"]=="vocals" else "sound",
                    cue=x["id"]) for x in audio["cues"]]
    events += [dict(second=a/30, type="silence") for a,b in audio["silence"]]
    creative = dict(tracking["creative"], duration=tracking["duration_seconds"])
    meta = dict(titles=[tracking["recommended_title"]], sha256=render["sha256"], tracking_only=True)
    c.execute("insert or ignore into episodes values(?,?,?,?,?,?)",
              (EP,master.name,*map(json.dumps,[creative,meta,scenes,events])))
    c.execute("update uploads set episode=?,confidence=?,status='tracked' where id=?",
              (EP,"unique named pair and runtime, cut inferred",candidates[0]))


def review(c, folder, at, hours, due):
    cfg = dict(c.execute("select key,value from config"))
    if "profile" not in cfg:
        return
    date = datetime.fromisoformat
    lines = ["# FootyToons audience review", "Channel verified "+cfg["verified"], cfg["profile"],
             "Report generated "+at.isoformat(),
             "Observation times are UTC. Analytics may cover fewer days. Missing rows have unknown values."]
    for row in c.execute("select uploads.*,timeline,events,creative from uploads join episodes on episode=episodes.id"):
        v = row["id"]
        if cfg.get("visibility:"+v) != "public":
            continue
        pub = date(row["published"])
        age = (at-pub).total_seconds()/3600
        from monitoring import windows,schedule
        slot = windows(age)[1]
        key = f"{v}:{slot}"
        target = next((h for h in hours if h>age), due(age)+168)
        counters,reports=schedule(cfg,v,pub,at)
        lines += ["## "+row["episode"], row["title"].replace("\n"," ")+" | "+row["url"],
                  f"Published {pub.isoformat()} | {row['seconds']} s | {row['confidence']}",
                  "Public counters, owner reports and Studio imports have separate observation times."]
        seen = set()
        for sample in c.execute("select * from snapshots where video=? order by observed desc",(v,)):
            source = sample["source"]
            if source in seen:
                continue
            seen.add(source)
            lines.append(f"- {source} {sample['observed']} {sample['metrics']}")
        for name in ("summary","traffic","playback","deviceType","country","retention"):
            sub = key+":"+name
            lines.append(f"- {name} | window starting at {slot}h | "+cfg.get(sub+":state","pending"))
        lines += ["Comment sample | "+cfg.get(f"{v}:{due(age)}:comments:state","pending"),
                  "Next milestone "+str(target)+"h at "+(pub+timedelta(hours=target)).isoformat(),
                  "Counters due "+counters.isoformat()+" | Owner reports due "+reports.isoformat(),
                  "[Trends](trends.json) | [Flags for review](review_queue.json)",
                  "Stayed to watch and swiped away require Studio import. SHORTS counts referrals only."]
        ret = c.execute("select * from retention where video=? order by observed desc limit 1",(v,)).fetchone()
        if row["seconds"]!=json.loads(row["creative"])["duration"] or "inferred" in row["confidence"]:
            lines.append("Scene mapping blocked pending cut and timing verification.")
            continue
        if not ret:
            lines.append("No retention observations. Scene interpretation deferred.")
            continue
        points = json.loads(ret["curve"])
        seconds = json.loads(row["creative"])["duration"]
        scenes = json.loads(row["timeline"])
        drops = map_curve(points,seconds,scenes,json.loads(row["events"]))
        lines += ["### Watch ratios by local scene",ret["observed"]+" "+ret["source"],
                  "Approximate alignment assumes the same cut. Ratios can exceed one. Changes cannot establish cause."]
        for s in scenes:
            a,b = s["start_sec"],s["end_sec"]
            segment = [(round(float(x)*seconds,3),y) for x,y in points.items()
                       if a<round(float(x)*seconds,3)<=b or a==float(x)==0]
            lines.append(f"- {s['scene_id']} {a}–{b}s | "+(str(sorted(segment)) if segment else "no samples"))
        lines.append("Intervals to inspect and hypotheses "+json.dumps(drops[:5]))
    (folder/"footytoons.md").write_text("\n\n".join(lines),encoding="utf8")
