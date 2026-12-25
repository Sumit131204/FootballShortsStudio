"""HyperFrames direction compiler and local review renderer."""
import argparse
from story_assets import verify_handoff
import html
import json
import os
import subprocess
from pathlib import Path
from direction import solve
from sprite_tracks import track
from story_assets import ROOT,read,save,workspace,require,compile_assets,slug,digest

STYLE=read(ROOT/"style-bibles/STYLE_CONFIG.json")


def compose(plan,folder,assets,parts,css,first,last,guides=False):
    frames,report=solve(plan)
    save(folder/"continuity.json",report)
    rules=[]
    nodes=[]
    n=last-first
    require(0<=first<last<=plan["frames"],"Invalid preview range")

    def animate(values):
        name="pose"+str(len(rules))
        keys=[]
        prev=None
        for i,v in enumerate(values):
            if v!=prev:
                keys.append(f"{max(0,i-.001)*100/n:.7f}%{{{v}}}")
                prev=v
        rules.append("@keyframes "+name+"{"+"".join(keys)+"100%{"+prev+"}}")
        return f"animation:{name} {n/30}s steps(1,end) both"

    for t in plan["tracks"]:
        uid=t["id"]
        vals=frames[uid][first:last]
        if not any(v[4] for v in vals):
            continue
        anim=animate([f"transform:translate({x:.3f}px,{y:.3f}px) rotate({r:.3f}deg) scale({s:.6f});opacity:{a};z-index:{z}"
                      for x,y,s,r,a,z in vals])
        content=parts.get(uid,"")
        if "frame_events" in t:
            x,y=t.get("offset",[0,0])
            w,h=t["size"]
            style=f"left:{x}px;top:{y}px;width:{w}px;height:{h}px"
            if "mask" in t:
                style+=";clip-path:polygon("+",".join(f"{u}px {v}px" for u,v in t["mask"])+")"
            events=t["frame_events"]
            require(events[0][0]==0 and [f for f,_ in events]==sorted(set(f for f,_ in events))
                    and events[-1][0]<plan["frames"],"Sprite clock")
            local=[[max(0,f-first),v] for i,(f,v) in enumerate(events)
                   if f<last and (i==len(events)-1 or events[i+1][0]>first)]
            content=track(local,assets,n,30,rules,style,t.get("opaque",False))
        nodes.append(f'<div style="transform-origin:0 0;{anim}">{content}</div>')
    zone=plan.get("safe",STYLE["safe_zones_1080x1920"])
    l,r,top,bottom=[zone[k]/2 for k in ("left_margin_px","right_ui_reserved_px","top_margin_px","bottom_ui_reserved_px")]
    cap=zone["caption_y_range_px"][0]/2
    if guides:
        nodes.append(f'<div style="z-index:9999;left:{l}px;top:{top}px;width:{540-l-r}px;height:{960-top-bottom}px;border:2px dashed cyan"></div>')
        for band in ("caption_y_range_px","hero_face_y_range_px"):
            y0,y1=zone[band]
            nodes.append(f'<div style="z-index:9999;left:{l}px;top:{y0/2}px;width:{540-l-r}px;height:{(y1-y0)/2}px;border:1px dashed gold"></div>')
    for cue in plan["captions"]:
        line=html.escape(cue["text"])
        y=cue.get("y",cap)
        require(top<=y<=960-bottom-42 and len(cue["text"])<=23,"Reposition or shorten caption")
        anim=animate([f"opacity:{int(cue['start']<=f<cue['end'])}" for f in range(first,last)])
        nodes.append(f'<div style="z-index:999;left:{l}px;top:{y}px;width:{540-l-r}px;text-align:center;background:#101b30ef;color:#fff8df;border-radius:10px;font:700 26px/42px Noto Sans,sans-serif;paint-order:stroke;-webkit-text-stroke:1.5px #181412;{anim}">{line}</div>')
    effects(plan,frames,first,last,nodes,animate)
    page='<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;background:#101b30}main{position:relative;overflow:hidden;width:540px;height:960px}div{position:absolute;left:0;top:0;box-sizing:border-box}'+css+''.join(rules)
    page+=f'</style></head><body><main data-composition-id="production" data-start="0" data-width="540" data-height="960" data-duration="{n/30}">'+"".join(nodes)+"</main></body></html>"
    project=folder/"composition"
    project.mkdir(exist_ok=True)
    # Keep repeated artwork inside the project without exceeding the HTML cap.
    if len(page.encode("utf8"))>4*1024**2:
        import base64,hashlib,re
        media=project/"media"
        media.mkdir(exist_ok=True)
        def local_image(match):
            data=base64.b64decode(match[2],validate=True)
            dest=media/(hashlib.sha256(data).hexdigest()+"."+match[1])
            if not dest.exists() or dest.read_bytes()!=data:
                dest.write_bytes(data)
            return 'src="media/'+dest.name+'"'
        page=re.sub(r'src="data:image/(png|webp|jpeg);base64,([a-zA-Z0-9+/=]+)"',local_image,page)
    (project/"index.html").write_text(page,encoding="utf8")
    return project


def effects(plan,frames,first,last,nodes,animate):
    import math
    for fx in plan["effects"]:
        kind=fx["kind"]
        count,w,h,color={"lines":(3,36,3,"#fff1bf"),"impact":(7,20,4,"#ffce46"),"sweat":(1,9,14,"#85dbff"),
                         "tear":(1,6,11,"#bcecff"),"dust":(5,15,10,"#dbcda1"),"trail":(5,11,11,"#fff"),
                         "celebrate":(12,7,11,"#ffcf34"),"emphasis":(3,4,15,"#fff")}[kind]
        for j in range(count):
            values=[]
            for f in range(first,last):
                u=(f-fx["start"])/(fx["end"]-fx["start"])
                if not 0<=u<1:
                    values.append("opacity:0")
                    continue
                x,y=fx["xy"]
                if "target" in fx:
                    a,b=frames[fx["target"]][max(0,f-(j+1 if kind=="trail" else 0))][:2]
                    x,y=x+a,y+b
                rad=math.tau*j/count
                if kind in ("impact","celebrate","dust","emphasis"):
                    x+=math.cos(rad)*(14+55*u)
                    y+=math.sin(rad)*(14+55*u)+(110*u*u-70*u if kind=="celebrate" else 0)
                elif kind=="lines":
                    x-=60*u
                    y+=j*10
                    rad=0
                elif kind in ("tear","sweat"):
                    y+=28*u*u
                    rad=.3
                values.append(f"opacity:{(1-u)*(1-j/6 if kind=='trail' else 1)};transform:translate({x}px,{y}px) rotate({rad}rad)")
            nodes.append(f'<div style="z-index:90;width:{w}px;height:{h}px;border-radius:45%;background:{color};{animate(values)}"></div>')


def render(project,path,final):
    cli=ROOT/"tools/hyperframes/node_modules/.bin/hyperframes.cmd"
    env=dict(os.environ,DO_NOT_TRACK="1",HYPERFRAMES_TELEMETRY_DISABLED="1")
    env.setdefault("HYPERFRAMES_BROWSER_PATH",r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    subprocess.run([cli,"render",project,"-o",path,"--fps","30","-w","1","--quiet","--no-browser-gpu"]+
                   (["--resolution","portrait"] if final else []),check=True,env=env,cwd=ROOT)


def bind(folder,plan):
    """Resolve an artist's blocking against fresh collector evidence."""
    result=compile_assets(folder.name)
    require(result["ready"] and not result["dry_run"],"Resolve collector queue")
    manifest=read(folder/"asset_manifest.json")
    items={r["id"]:r for r in manifest["assets"] if r["ready"]}
    board=read(folder/"asset_plan.json")
    require(board["fps"]==30,"Reboard at 30 fps")
    scenes={s["scene_id"]:s for s in board["scenes"]}
    require(plan["frames"]==round(board["scenes"][-1]["end_sec"]*30),"Duration mismatch")
    creative=read(folder/"creative.json")
    plan["creative"]={k:creative[k] for k in ("scenes","jokes","mode")}
    for joke in creative["jokes"]:
        sid=joke["scene_id"]
        beat=plan["beats"][sid]
        a,b=beat["pause"]
        require(round(scenes[sid]["start_sec"]*30)<=a<b<=beat["reaction"]<round(scenes[sid]["end_sec"]*30),
                "Place pause and delayed reaction inside "+sid)
        require(any(s["start"]==beat["reaction"] for s in plan["camera"]) or
                any(f==beat["reaction"] for t in plan["tracks"] if t["scene"]==sid for f,*_ in t["keys"]) or
                any(f==beat["reaction"] for actor in scenes[sid]["characters"] for f,_ in actor["expression_sequence"]),
                "Reaction needs a keyed change")
    plan["context"]=result["context"]
    plan["audio"]=[]
    plan["silence"]=[]
    for beat in plan.get("beats",{}).values():
        if beat.get("mute"):
            plan["silence"].append(beat["pause"])
    for cue in read(folder/"audio_plan.json"):
        a,b=round(cue["start"]*30),round(cue["end"]*30)
        if cue["id"]=="silence":
            plan["silence"].append([a,b])
        else:
            plan["audio"].append(dict(cue,start=a,end=b))
    interactions=read(folder/"interaction_plan.json")
    for j in interactions:
        if j["id"] in items:
            require(j.get("contacts"),"Add timed contacts to collection "+j["id"])
            plan["contacts"].extend(j["contacts"])
            for t in plan["tracks"]:
                if t["id"] in j.get("ownership",{}):
                    t["owners"]=j["ownership"][t["id"]]
    for sid,s in scenes.items():
        start,end=round(s["start_sec"]*30),round(s["end_sec"]*30)
        actors={a["name"]:a for a in s["characters"]}
        acting={a["actor"] for a in plan["performance"] if a["scene"]==sid}
        require(acting==set(actors),"Direction required for "+sid)
        seen=set()
        for t in plan["tracks"]:
            if t["scene"]!=sid:
                continue
            t.setdefault("start",start)
            t.setdefault("end",end)
            require(start<=t["start"]<t["end"]<=end,"Track exceeds scene")
            if "sequence" in t:
                actor=actors[t["actor"]]
                field=t["sequence"]
                require(field in ("action_sequence","expression_sequence"),"Unknown sequence")
                events=[[f,actor.get("bindings",{}).get(state,slug(t["actor"])+"_"+slug(state))]
                        for f,state in actor[field]]
                require(events[0][0]==start and events[-1][0]<end,"Missing opening state")
                t["frame_events"]=([[0,events[0][1]]] if start else [])+events
                if field=="expression_sequence" and any(items[v]["category"]=="expression" for f,v in events):
                    require(t.get("mode")=="full_head","Use complete heads on a cleared base")
            t["opaque"]=bool(t.get("frame_events")) and all(items[v]["category"]=="background" for _,v in t.get("frame_events",[]))
            for _,uid in t.get("frame_events",[]):
                r=items[uid]
                require(sid in r["scenes"] and r["category"] in
                        ("pose","expression","prop","master","graphic","background","effect"),"Wrong binding "+uid)
                seen.add(uid)
                if r["category"]=="expression":
                    require(t.get("mode")=="full_head","Expression requires a cleared base")
                if r.get("anchors"):
                    t.setdefault("pose_anchors",{})[uid]=r["anchors"]
        for actor in actors.values():
            for field in ("action_sequence","expression_sequence"):
                seq=actor[field]
                timed=[t for t in plan["tracks"] if t["scene"]==sid and t.get("actor")==actor["name"] and t.get("sequence")==field]
                require(timed or (field=="expression_sequence" and seq==actor["action_sequence"]),
                        "Missing timed "+field+" for "+actor["name"])
                for f,state in actor[field]:
                    uid=actor.get("bindings",{}).get(state,slug(actor["name"])+"_"+slug(state))
                    require(uid in seen,"Missing replacement "+uid)
        require(all(r["id"] in seen for r in items.values() if sid in r["scenes"] and r["essential"]
                    and r["category"] in ("prop","background")),"Missing set layer "+sid)
    require(all(t["scene"] in scenes for t in plan["tracks"]),"Unknown track scene")
    return {uid:r["path"] for uid,r in items.items()},{}, ""


def render_stamp(plan,sources):
    import hashlib
    code=[digest(ROOT/"scripts"/file) for file in ("production.py","direction.py","sprite_tracks.py","studio_mix.py")]
    return hashlib.sha256(json.dumps([plan,STYLE,sources[0],code],sort_keys=True).encode()).hexdigest()

def main():
    from studio_mix import mix
    parser=argparse.ArgumentParser()
    parser.add_argument("episode",help="Selected episode slug")
    parser.add_argument("--shot",type=int,help="One-based shot index")
    parser.add_argument("--guides",action="store_true")
    parser.add_argument("--layout",action="store_true")
    parser.add_argument("--final",action="store_true")
    parser.add_argument("--version",type=int,default=1)
    parser.add_argument("--check-phase",choices=("A","B"),help="Verify handoff without rendering")
    args=parser.parse_args()
    require(not args.final or (args.shot is None and not args.guides),"Clean full episode only")
    episode=workspace("episodes/"+args.episode)
    require(episode.parent==ROOT/"episodes" and episode.name==args.episode,"Episode slug")
    if args.check_phase:
        status=verify_handoff(episode,args.check_phase)
        if args.check_phase=="B":
            from phase_b_sources import prepare
            status["source_package"]=prepare(episode)
        print(json.dumps(status,indent=2))
        return
    verify_handoff(episode,"B")
    plan=read(episode/"animation_plan.json")
    review_path=episode/"creative_review.json"
    if review_path.exists() and read(review_path).get("direction")==3:
        require(plan.get("creative_version")==3,"V3 review requires V3 performance plan")
    sources=bind(episode,plan)
    base=episode/"renders"/"direction"
    if args.shot is not None:
        require(1<=args.shot<=len(plan["camera"]),"Unknown shot")
        shot=plan["camera"][args.shot-1]
        first,last=shot["start"],shot["end"]
        base=base/f"shot-{args.shot}"
    else:
        first,last=0,plan["frames"]
    if args.guides:
        base=base/"guides"
    stamp=render_stamp(plan,sources)
    if args.final:
        qa=read(base/"review.json")
        receipt=read(base/"render.json")
        require(receipt["sha256"]==digest(base/"draft.mp4") and receipt["stamp"]==qa["stamp"]==stamp
                and read(episode/"qa/draft/package.json")["review"]==read(episode/"qa/draft/review.json")
                and read(episode/"qa/draft/package.json")["status"]=="PASS"
                and qa.get("evidence")==digest(episode/"qa/draft/package.json") and qa["approved"] is True and qa["observations"]
                and read(base/"validation.json")["technical"],"Review current preview")
        base=base/"final"
    base.mkdir(exist_ok=True,parents=True)
    save(base/"animation_plan.json",plan)
    project=compose(plan,base,*sources,first,last,args.guides)
    if args.layout:
        return
    out=ROOT/"exports"/f"{args.episode}_v{args.version}.mp4" if args.final else base/"draft.mp4"
    require(not args.final or not out.exists(),"Choose a new version")
    video=base/"preview.mp4"
    render(project,video,args.final)
    mix(plan,sources[0],base,first,last,video,out,STYLE["audio_standards"],args.final)
    save(base/"render.json",dict(stamp=stamp,file=out.relative_to(ROOT).as_posix(),sha256=digest(out)))
    print(out)


if __name__=="__main__":
    main()

