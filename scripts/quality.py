"""Evidence collection and offline publishing gate. No publishing endpoints."""
import reference_guide
import argparse, json, math, re, subprocess
from datetime import date
from fractions import Fraction
from pathlib import Path
from story_assets import ROOT, read, digest, require

from creative import CAPS as WEIGHTS
GATES="assets technical facts identity rights audio captions contacts parody disclosure file".split()
ROUTES=dict(hook="audience-retention-analyst",joke="football-comedy-writer",
            expression="football-character-generator",pose="story-asset-collector",
            contact="football-animation-director",camera="camera-and-motion-designer",
            audio="football-audio-designer",fact="football-fact-checker",
            edit="short-form-video-editor",rights="copyright-and-licence-reviewer")
STATUS=["PASS","NOT_VERIFIED","NEEDS_CORRECTION","BLOCKED"]
POLICY=[f"https://support.google.com/youtube/answer/{n}?hl=en" for n in
        (1311392,14328491,2801973,2802268,2797466,6162278)]
PROFILES="casual expert international newcomer animation comedy editor mobile".split()
FIELDS="footballers clubs category incident hook comedy emotion scenes dialogue animation camera punchline loop sound complexity freshness editing rivalry".split()

def write(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False),encoding="utf8")
    tmp.replace(path)

def command(*args):
    return subprocess.run(args,capture_output=True,check=True,encoding="utf8",errors="replace")

def inspect(video,out):
    out.mkdir(parents=True,exist_ok=True)
    sha=digest(video)
    cache=out/"technical.json"
    if cache.exists() and read(cache)["sha256"]==sha and all((out/f).exists() for f in ("sheet.jpg","wave.png")):
        return read(cache)
    info=json.loads(command("ffprobe","-v","error","-show_streams","-show_format","-of","json",video).stdout)
    v=next(s for s in info["streams"] if s["codec_type"]=="video")
    a=next((s for s in info["streams"] if s["codec_type"]=="audio"),{})
    t=float(info["format"]["duration"])
    ff=["ffmpeg","-nostdin","-y","-hide_banner","-xerror","-i",video]
    log=command(*ff,*(["-af","silencedetect=n=-45dB:d=0.25,loudnorm=print_format=json"] if a else []),
                "-f","null","-").stderr
    m=re.search(r'\{\s*"input_i".*?\}',log,re.S)
    levels=json.loads(m[0]) if m else {}
    command(*ff,"-vf",f"fps=16/{t}:round=up,scale=135:240,tile=4x4","-frames:v","1",out/"sheet.jpg")
    if a:
        command(*ff,"-filter_complex","showwavespic=s=800x120:colors=teal","-frames:v","1",out/"wave.png")
    stream_ok=(v["codec_name"]=="h264" and v["pix_fmt"]=="yuv420p" and Fraction(v["avg_frame_rate"])==30
               and v["width"]*16==v["height"]*9 and a.get("codec_name")=="aac"
               and abs(float(a.get("duration",-1))-float(v["duration"]))<.1)
    header=video.read_bytes()
    final=bool(stream_ok and v["width"]==1080 and 20<=t<=45 and video.suffix.lower()==".mp4"
               and 0<header.find(b"moov")<header.find(b"mdat"))
    report=dict(sha256=sha,duration=t,streams=info["streams"],decoded=True,preview_spec=stream_ok,
                final_spec=final,lufs=levels.get("input_i"),peak=levels.get("input_tp"),
                silence=re.findall(r"silence_(?:start|end): [\d.]+",log))
    write(cache,report)
    return report

def form(tech):
    style=read(ROOT/"style-bibles/STYLE_CONFIG.json")["audio_standards"]
    return dict(reference_checks=reference_guide.checks(),acting_review="",sha256=tech["sha256"],threshold=85,target=style["target_integrated_lufs"],
                tolerance=4,peak_limit=style["max_true_peak_dbtp"],
                feasibility=[None,""], scores={k:[None,None,""] for k in WEIGHTS},perspectives=dict.fromkeys(PROFILES,""),
                coverage=dict.fromkeys(["motion","listening","muted","retention_plan","mobile"],""),
                gates={k:["NOT_VERIFIED",""] for k in GATES},policy_date="",checked_urls=[],issues=[],
                metadata=dict(titles=[""]*5,recommended="",description="",hashtags=[],tags=[],
                              cover_second=None,pinned="",topic="",audience="",timing=None,
                              sources=[],attribution="",disclosure="",published=None),
                creative=dict.fromkeys(FIELDS,None),events=[])

def decision(q,t,stage,bound=False):
    require(q["sha256"]==t["sha256"],"Stale review")
    states={}
    total=0
    defaults=form(t)
    for key,cap in WEIGHTS.items():
        n,sec,why=q["scores"].get(key,[None,None,""])
        if n is None or sec is None or why.strip().upper() in ("","UNKNOWN","PENDING","UNVERIFIED","NOT_VERIFIED","TBD"):
            states[key+" score"]="NOT_VERIFIED"
            continue
        require(type(n) in (int,float) and 0<=n<=cap and type(sec) in (int,float) and 0<=sec<t["duration"],key)
        total+=n
    if any(k.endswith(" score") for k in states):
        total=None
    feasible, basis=q.get("feasibility",[None,""])
    if type(feasible) is not int or not 0<=feasible<=5 or not basis.strip():
        states["feasibility"]="NOT_VERIFIED"
    require(0<q["threshold"]<=100,"Threshold")
    if total is not None and total<q["threshold"]:
        states["creative"]="NEEDS_CORRECTION"
    for k in GATES:
        s,reason=q["gates"].get(k,["NOT_VERIFIED",""])
        require(s in STATUS,k)
        states[k]=s if reason.strip().upper() not in ("","UNKNOWN","PENDING","UNVERIFIED","NOT_VERIFIED") or s!="PASS" else "NOT_VERIFIED"
    def limit(key,state):
        states[key]=max(states.get(key,"PASS"),state,key=STATUS.index)
    if not t["decoded"] or not t["final_spec" if stage=="final" else "preview_spec"]:
        limit("technical","NEEDS_CORRECTION")
    if stage=="final" and not bound:
        limit("file","BLOCKED")
    if stage=="fixture":
        limit("file","BLOCKED")
    if not t["peak"] or not math.isfinite(float(t["peak"])) or not t["lufs"] or not math.isfinite(float(t["lufs"])) or float(t["peak"])>min(0,q["peak_limit"]) or abs(float(t["lufs"])-q["target"])>q["tolerance"]:
        limit("audio","NEEDS_CORRECTION")
    for group in ("coverage","perspectives"):
        for k in defaults[group]:
            if q[group].get(k,"").strip().upper() in ("","UNKNOWN","PENDING","UNVERIFIED") or q[group][k].startswith("NOT_VERIFIED"):
                limit(group+" "+k,"NOT_VERIFIED")
    if stage=="final" and any(q["creative"].get(k) is None for k in FIELDS if k!="scenes"):
        limit("characteristics","NOT_VERIFIED")
    if stage!="draft":
        m=q["metadata"]
        if not (len(set(m["titles"]))==len(m["titles"])==5 and all(s.strip() and len(s)<=100 for s in m["titles"])
                and m["recommended"] in m["titles"] and all(m.get(k) for k in
                "description hashtags pinned topic audience sources attribution disclosure".split())
                and m["cover_second"] is not None and 0<=m["cover_second"]<t["duration"]):
            limit("package","NOT_VERIFIED")
        if q["policy_date"]!=date.today().isoformat() or set(POLICY)-set(q["checked_urls"]):
            limit("disclosure","NOT_VERIFIED")
    fixes=[]
    for issue in q["issues"]:
        require(0<=issue["second"]<t["duration"] and issue["fix"].strip() and issue["shot"]>=1,"Issue")
        fixes.append(dict(**issue,owner=ROUTES[issue["kind"]]))
        limit("issues","NEEDS_CORRECTION")
    return dict(stage=stage,score=total,checks=states,corrections=fixes,
                status=max(states.values(),key=STATUS.index))


def phase_b(ep,video,stage):
    import production
    base=ep/"renders/direction"
    if stage=="final":
        base=base/"final"
    receipt=read(base/"render.json")
    plan=read(ep/"animation_plan.json")
    src=production.bind(ep,plan)
    require(receipt["sha256"]==digest(video) and ROOT/receipt["file"]==video and
            receipt["stamp"]==production.render_stamp(plan,src) and read(base/"validation.json")["technical"],
            "Stale or unrelated Phase B render")
    return receipt

def timeline_events(plan):
    events=[]
    for k,rows in (("camera",plan["camera"]),("audio",plan["audio"])):
        for r in rows:
            events.append(dict(second=r["start"]/30,type=r.get("bus",k),detail=r.get("shot",r.get("id"))))
    for scene,beat in plan.get("beats",{}).items():
        for key in ("reaction","punchline"):
            if isinstance(beat.get(key),int):
                events.append(dict(second=beat[key]/30,type=key,detail=scene))
    return events

def review(video,out,stage,ep=None):
    t=inspect(video,out)
    path=out/"review.json"
    if not path.exists():
        write(path,form(t))
    q=read(path)
    receipt=phase_b(ep,video,stage) if ep else None
    result=decision(q,t,stage,bool(receipt))
    result.update(video=video.relative_to(ROOT).as_posix(),sha256=t["sha256"],review=q,technical=t)
    if stage=="final" and (video.parent!=ROOT/"exports" or not video.name.startswith(ep.name+"_v")):
        raise ValueError("Use the versioned export")
    if ep:
        result["episode"]=ep.name
        plan=read(ep/"renders/direction/animation_plan.json")
        if plan.get('creative_version')==3:
            result['checks'].update(reference_guide.compare(q.get('reference_checks',{}),t['duration']))
            result['status']=max(result['checks'].values(),key=STATUS.index)
        from direction import audit_acting
        notes = audit_acting(plan) if "acting_beats" in plan else ["Missing acting timeline"]
        result["acting_notes"] = notes
        if "acting_beats" not in plan or not q.get("acting_review","").strip():
            result["checks"]["acting"]="NOT_VERIFIED"
            result["status"]=max(result["checks"].values(),key=STATUS.index)
        result["events"]=timeline_events(plan)+q["events"]
        for event in result["events"]:
            require(0<=event["second"]<t["duration"] and event["type"],"Invalid event")
        result["timeline"]=read(ep/"asset_plan.json")["scenes"]
        result["creative"]={**q["creative"],"duration":t["duration"],"score":result["score"],
                            "scenes":len(result["timeline"])}
    sec=q["metadata"]["cover_second"]
    if sec is not None and 0<=sec<t["duration"]:
        require(math.isfinite(sec),"Invalid cover timestamp")
        command("ffmpeg","-v","error","-y","-ss",str(sec),"-i",video,"-frames:v","1",out/"cover.png")
        require((out/"cover.png").is_file(),"Check cover timestamp")
        result["cover"]="cover.png"
        result["cover_sha256"]=digest(out/"cover.png")
    write(out/"package.json",result)
    rating="Unscored" if result["score"] is None else str(result["score"])+"/100"
    lines=[f"# {stage} | {result['status']} | {rating}",result["video"],t["sha256"],
           "Only a passing final is eligible for manual upload.","## Simulated perspectives"]
    lines.extend(f"- {k} — {v}" for k,v in q["perspectives"].items())
    lines.extend(["## Acting review",*result.get("acting_notes",[]),q.get("acting_review","")])
    lines.append("## Score evidence")
    lines.append(f"Separate feasibility (0-5) {q.get('feasibility', 'unverified')}")
    lines.extend(f"- {k} {n}/{WEIGHTS[k]} at {s}s — {why}" for k,(n,s,why) in q["scores"].items() if k in WEIGHTS)
    lines.extend(f"- {k} {s} — {q['gates'].get(k,['',''])[1]}" for k,s in result["checks"].items())
    lines.extend(f"- {i}" for i in result["corrections"])
    lines.extend(["## Inspection limits",*map(str,q["coverage"].items())])
    (out/"qa_report.md").write_text("\n\n".join(lines),encoding="utf8")
    if ep:
        (ep/"qa_report.md").write_bytes((out/"qa_report.md").read_bytes())
        if stage=="draft":
            write(ep/"renders/direction/review.json",dict(stamp=receipt["stamp"],approved=result["status"]=="PASS",
                  observations=q["scores"],evidence=digest(out/"package.json")))
        else:
            (ep/"seo.md").write_text("\n\n".join(f"**{k}** {v}" for k,v in q["metadata"].items()),encoding="utf8")
    return result

def retry(ep,result):
    require(result["stage"]=="draft" and result["status"]=="NEEDS_CORRECTION" and result["corrections"],
            "Only corrected drafts with routed issues")
    path=ep/"qa/cycles.json"
    cycles=read(path) if path.exists() else []
    require(len(cycles)<2,"Two correction passes exhausted. Report blocker.")
    shots=sorted({i["shot"] for i in result["corrections"]})
    cycles.append(dict(source=result["sha256"],issues=result["corrections"],done=[]))
    write(path,cycles)
    import sys
    for shot in shots:
        subprocess.run([sys.executable,ROOT/"scripts/production.py",ep.name,"--shot",str(shot)],check=True)
        cycles[-1]["done"].append(shot)
        write(path,cycles)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("stage",choices=["draft","final","fixture","retry"])
    p.add_argument("episode",nargs="?")
    p.add_argument("--version",type=int,default=1)
    a=p.parse_args()
    if a.stage=="fixture":
        r=review(ROOT/"exports/bruno_direction_v3/bruno_direction_v3.mp4",ROOT/"reports/phase-c","fixture")
    else:
        require(a.episode and re.fullmatch("[a-zA-Z0-9_-]+",a.episode),"Episode slug")
        ep=ROOT/"episodes"/a.episode
        if a.stage=="retry":
            retry(ep,read(ep/"qa/draft/package.json"))
            raise SystemExit()
        final=a.stage=="final"
        video=ROOT/f"exports/{ep.name}_v{a.version}.mp4" if final else ep/"renders/direction/draft.mp4"
        out=ep/"qa"/(video.stem if final else "draft")
        if (out/"review.json").exists() and read(out/"review.json")["sha256"]!=digest(video):
            old=read(out/"review.json")
            write(out/(old["sha256"]+".json"),old)
            write(out/"review.json",form(inspect(video,out)))
        r=review(video,out,a.stage,ep)
    print(r["status"],r["score"],r["checks"])

