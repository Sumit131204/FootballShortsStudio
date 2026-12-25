"""Compile a selected storyboard into a reviewable, resumable asset package."""
import reference_guide
import argparse
import creative
import ast
import hashlib
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from PIL import Image
import character_library as lib

ROOT = lib.ROOT
read, save, workspace = lib.read, lib.save, lib.workspace
ROUTES = "MODIFY RESEARCH GENERATE LOCAL_CREATE DOWNLOAD USER_INPUT_REQUIRED BLOCKED".split()
ART = {"master", "pose", "expression", "prop", "background", "graphic", "effect"}
CONTACT = "positions scale hands feet anchors orientation gaze poses layers occlusion".split()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def selection(batch, choice):
    return creative.selection(ROOT, batch, choice)


def discover():
    index = defaultdict(list)
    for folder in ("assets", "research", "episodes", "animation-presets"):
        for p in (ROOT/folder).rglob("*"):
            if "reference-intelligence" in p.parts: continue
            if p.is_file() and p.suffix.lower() in ".png .jpg .webp .svg .wav .mp3 .ogg .m4a .json .md".split():
                index[slug(p.stem)].append(p.relative_to(ROOT).as_posix())
    return index


def inspect(p, category, duration, component):
    require(not any(p.resolve().is_relative_to(ROOT/folder) for folder in
                    ("research/reference-intelligence","references/creative-v3","references/images/v3")),
            "Study material cannot be a production asset")
    require(p.is_file() and p.stat().st_size, "Missing or empty file")
    if component and category in ("prop","background","graphic","effect","motion"):
        tree = ast.parse(p.read_text(encoding="utf8"))
        require(any(isinstance(n,ast.FunctionDef) and n.name==component for n in tree.body),
                "Missing drawing function")
        return {"source_only":component}
    if category == "audio" or p.suffix.lower() in (".mp4", ".mov", ".webm"):
        stream = "a:0" if category == "audio" else "v:0"
        probe = subprocess.check_output(["ffprobe","-v","error","-select_streams",stream,
            "-show_entries","stream=codec_name:format=duration","-of","json",str(p)],timeout=30)
        meta = json.loads(probe)
        length = float(meta["format"]["duration"])
        require(meta["streams"] and length > 0 and length+.04 >= duration, "Wrong stream or short media")
        subprocess.run(["ffmpeg","-v","error","-xerror","-nostdin","-i",str(p),"-map","0:"+stream,
                        "-f","null","-"],check=True,timeout=90)
        return {"seconds":length}
    if category=="interaction":
        raise ValueError("Need decoded movement test")
    if category in ART or category=="reference" or p.suffix.lower() in (".png",".webp",".jpg",".jpeg"):
        with Image.open(p) as im:
            im.load()
            alpha = im.convert("RGBA").getchannel("A").getextrema()
            require(alpha[1] > 0, "Blank image")
            if category in ("master","pose","expression","prop"):
                require(alpha[0] == 0, "Transparent cutout required")
            if category == "background":
                require(im.width >= 720 and im.height >= 1280 and im.width*16 == im.height*9,
                        "Need 9:16 background at draft size or larger")
            return {"size":list(im.size),"alpha":alpha}
    require(category in ("research","reference","tool","font","sequence","motion"), "Unsupported format")
    if p.suffix == ".json":
        read(p)
    return {"bytes":p.stat().st_size}


def expand(plan, spec, episode):
    jobs = {}
    for scene in plan["scenes"]:
        sid = scene["scene_id"]
        def add(uid, category, path, **kw):
            job = jobs.setdefault(uid, dict(id=uid, category=category, path=path, scenes=[], **kw))
            require(job["path"] == path and job["category"] == category, "Conflicting ID "+uid)
            if sid not in job["scenes"]:
                job["scenes"].append(sid)
        for actor in scene["characters"]:
            name = actor["name"]
            if name in spec.get("draft_only", []):
                continue
            master = actor["master"]
            aid = slug(name)
            add(aid,"master",master,character=name)
            for path in actor["reusable_assets"]:
                if path == master or path in spec.get("source_atlases",[]):
                    continue
                cat = "expression" if "aligned-sprites" in path else "pose"
                add(aid+"_"+slug(Path(path).stem),cat,path,character=name,master=master,dependencies=[aid])
            requests = {q["id"]:q for q in actor["generation_prompts"]}
            for state in sorted(set(actor["missing_assets"]).union(requests)):
                q = requests.get(state,{})
                cat = "expression" if state.startswith(("look","blink","talk")) else "pose"
                add(aid+"_"+slug(state),cat,q.get("path",f"assets/characters/incoming/{aid}_{slug(state)}.png"),
                    character=name,master=master,prompt=q.get("prompt"),dependencies=[aid],
                    action=actor["action"],angle=actor.get("view_angle") or scene["camera"],gaze=actor["eye_gaze"])
        for prop in scene["props"]:
            add("prop_"+slug(prop),"prop","assets/props/"+slug(prop)+".png",name=prop,route="LOCAL_CREATE")
        for item in scene.get("materials",[]):
            uid, cat, path = (item[k] for k in ("id","category","path"))
            add(uid,cat,path,**{k:v for k,v in item.items() if k not in ("id","category","path","scenes")})
    for extra in spec["assets"]:
        require(extra["id"] not in jobs, "Use overrides for existing IDs")
        jobs[extra["id"]] = extra.copy()
    for uid, change in spec.get("overrides",{}).items():
        require(not {"id","scenes"}.intersection(change),"Cannot override coverage")
        jobs[uid].update(change)
    return jobs


PHASE_INPUTS = """story.md retention_audit.md storyboard.md storyboard.json asset_plan.json
emotional_acting_plan.json character_requirements.md background_design.md audio_cue_sheet.json
AUDIO_ASSET_MANIFEST.md AUDIO_LICENSES.md MISSING_AUDIO.md production_plan.md handoff.json""".split()


def verify_handoff(folder, stage="A"):
    """Check the current inputs on disk. A pass never authorizes rendering."""
    artifacts = {}
    for name in PHASE_INPUTS:
        raw = (folder/name).read_text(encoding="utf-8-sig").strip()
        require(raw, "Empty "+name)
        artifacts[name] = json.loads(raw) if name.endswith(".json") else raw
        require(artifacts[name], "No content in "+name)
    hand = artifacts["handoff.json"]
    require(hand["episode"] == folder.name and hand["next_phase"] in ("B","C")
            and all(str(hand.get(k) or "").strip() for k in ("selection","owner","scope","stop","blockers"))
            and set(hand["inputs"]) == set(PHASE_INPUTS)-{"handoff.json"}, "Incomplete handoff")
    board, plan, acting = (artifacts[n+".json"] for n in ("storyboard","asset_plan","emotional_acting_plan"))
    cues = artifacts["audio_cue_sheet.json"]
    require(all(d["fps"] == 30 for d in (board,plan,acting,cues)), "Inconsistent frame rate")
    spans = re.findall(r"(?m)^(?:\*\*|##\s+S\d+\s+·\s*)(\d+(?:\.\d+)?)\s*[–-]\s*(\d+(?:\.\d+)?)",artifacts["story.md"])
    require(spans and all(len(d["scenes"]) == len(spans) for d in (board,plan,acting)), "Screenplay coverage")
    printed = re.findall(r"(?m)^#{2,3}\s+(S\d+)\s+·\s*([\d.]+)[–-]([\d.]+)",artifacts["storyboard.md"])
    require(len(printed)==len(spans),"Printed board coverage")
    clock = {}
    cursor = 0
    assets = plan["assets"]
    require(assets, "Missing asset inventory")
    for path, status in assets.items():
        p = workspace(path)
        require((stage=="A" and status=="planned") or
                (status in ("candidate","existing","approved") and p.is_file() and p.stat().st_size), "Unresolved "+path)
    for i,(left,right) in enumerate(spans):
        a,b = float(left),float(right)
        start,end = round(a*30),round(b*30)
        shots = [d["scenes"][i] for d in (board,plan,acting)]
        sid = shots[0]["scene_id"]
        require(printed[i][0]==sid and tuple(map(float,printed[i][1:]))==(a,b),"Printed timing "+sid)
        require(sid and sid not in clock and start==cursor and end>start, "Broken clock "+sid)
        for item in shots:
            require([item[k] for k in ("scene_id","start_sec","end_sec","start_frame","end_frame_exclusive","duration_frames")]
                    == [sid,a,b,start,end,end-start], "Timing mismatch "+sid)
        require(shots[0]["background_id"] and any(m["category"]=="background" for m in shots[1]["materials"]),"Missing plate "+sid)
        require(shots[0]["direction"] and shots[2]["acting_beats"]==shots[0]["acting_beats"],"Acting mismatch "+sid)
        clock[sid] = (start,end)
        cursor=end
    require(round(board["duration_sec"]*30)==cursor, "Duration mismatch")
    lib.requirements(plan)
    jobs=expand(plan,{"assets":[]},folder.name)
    for job in jobs.values():
        require(job["path"] in assets, "Unlisted asset "+job["path"])
    covered=set()
    for cue in cues["cues"]:
        sid=cue["scene_id"]
        start,end=clock[sid]
        a,b=cue["start_frame"],cue["end_frame_exclusive"]
        require(start<=a<b<=end and round(cue["start_sec"]*30)==a and round(cue["end_sec"]*30)==b,"Cue timing "+sid)
        require(not any(a<y and b>x for x,y in cues.get("silence",[])), "Cue in silence")
        covered.add(sid)
        if cue.get("missing"):
            require(cue["id"] and ("[missing:"+cue["id"]+"]") in artifacts["MISSING_AUDIO.md"],"Undocumented missing sound")
        else:
            path=workspace(cue["path"])
            require(path.is_file() and path.stat().st_size and cue["bus"],"Unavailable cue "+cue["id"])
    for sid,(a,b) in clock.items():
        require(sid in covered or any(x<=a<b<=y for x,y in cues.get("silence",[])), "Missing audio intent "+sid)
    if stage=="B":
        pack=read(folder/"phase_b/candidates.json")
        require(set(pack["files"])==set(assets),"Candidate inventory mismatch")
        for p,info in pack["files"].items():
            require(digest(workspace(p))==info["sha256"],"Changed art "+p)
        for cue in cues["cues"]:
            if not cue.get("missing"):
                info=pack["audio"][cue["id"]]
                require(info["path"]==cue["path"] and digest(workspace(info["path"]))==info["sha256"],"Changed cue "+cue["id"])
        require(any(p.endswith(".png") for p in hand["review"]),"No preview")
        for name in hand["review"]:
            path=workspace(name)
            require(path.is_file() and path.stat().st_size,"Missing review "+name)
        require(hand["review"] and (folder/"phase_b/README.md").read_text(encoding="utf8").strip(),"No review")
    return dict(episode=folder.name,stage=stage,shots=len(clock),frames=cursor,assets=len(assets),
                cues=len(cues["cues"]),result="inputs verified" if stage=="A" else "static review only",render_authorized=False)





def compile_assets(episode, dry=False):
    require(re.fullmatch("[a-z0-9_-]+",episode),"Invalid episode")
    import time
    started=time.monotonic()
    folder = workspace("episodes/"+episode)
    spec = read(folder/"collection.json")
    legacy = dry and episode == "bruno-christmas-nightmare-001"
    choice = None if legacy else selection(spec["batch"],spec["choice"])
    require(legacy or not spec.get("draft_only"), "Remove draft substitutes from live plans")
    save(folder/"asset_readiness.json",dict(episode=episode,ready=False,issues=["Check incomplete"]))
    inputs = [folder/"story.md",folder/"asset_plan.json"]
    if not legacy:
        inputs.append(folder/"storyboard.json")
        board = read(inputs[-1])
        require(board["title"] == choice["concept"]["title"],"Wrong selected story")
        inputs.extend(creative.review(folder, choice))
    require(all(p.read_text(encoding="utf8").strip() for p in inputs),"Empty input")
    plan = read(inputs[1])
    scenes = {s["scene_id"]:s for s in plan["scenes"]}
    require(scenes and len(scenes)==len(plan["scenes"]) and plan["fps"]>0,"Check scenes")
    if not legacy:
        require(list(scenes)==[s["scene_id"] for s in board["scenes"]],"Storyboard coverage mismatch")
    # Check the existing frame clock independently of missing files.
    clock = json.loads(json.dumps(plan))
    for shot in clock["scenes"]:
        for actor in shot["characters"]:
            actor["reusable_assets"]=[]
    cast = lib.requirements(clock)
    jobs = expand(plan,spec,episode)
    from character_reuse import Store,approved as approved_assets,preflight,apply_queue
    vault=Store(ROOT)
    reuse=preflight(vault,plan,jobs,episode,slug) if not legacy else None
    if reuse:save(folder/"character_reuse.json",reuse)
    files = {j["path"]:digest(workspace(j["path"])) for j in jobs.values()
             if j["category"]!="interaction" and workspace(j["path"]).is_file()}
    fingerprint = hashlib.sha256(("".join(map(digest,inputs))+json.dumps(
        [jobs,files,spec.get("sources"),spec.get("audio")],sort_keys=True)).encode()).hexdigest()
    issues = list(plan.get("blocking_assets",[]))
    if reuse:issues.extend(uid+" "+reason for uid,reason in reuse["blocking"].items())
    if spec.get("coverage_review") != fingerprint:
        issues.append("Review current story, shot coverage, tracks, contacts, rights and sources")
    if dry:
        issues.append("Inventory only")
    if not legacy:
        if not spec["sources"]:
            issues.append("Document factual or fictional basis")
        for sid, shot in scenes.items():
            for actor in shot["characters"]:
                aid = slug(actor["name"])
                if not actor.get("fictional"):
                    ref = jobs.get(aid+"_source",{})
                    if (ref.get("route")!="USER_INPUT_REQUIRED" or ref.get("category")!="reference"
                            or not ref.get("essential",True)
                            or aid+"_source" not in jobs[aid].get("dependencies",[])):
                        issues.append(aid+" needs supplied reference dependency")
                for field in ("expression_sequence","action_sequence"):
                    for frame,state in actor[field]:
                        binding = actor.get("bindings",{}).get(state,aid+"_"+slug(state))
                        target = jobs.get(binding,{})
                        if (sid not in target.get("scenes",[]) or not target.get("essential",True)
                                or target.get("category") not in ("expression","pose","master","motion","sequence")
                                or target.get("character") != actor["name"]):
                            issues.append(f"{sid} {aid} bind {state} at {frame}")
    index = discover()
    library = read(lib.INDEX)
    legacy_hashes = set(library["legacy_art_sha256"].values())
    registry = {f["path"]:(c,f) for c in library["characters"] if lib.eligible(c)
                for f in c["files"] if f["sha256"] not in legacy_hashes}
    if reuse:registry=approved_assets(vault)
    queuefile = folder/"generation_queue.json"
    old = {row["id"]:row for row in read(queuefile)} if queuefile.exists() else {}
    records, queue, hashes, cache = {}, [], defaultdict(list), {}
    reusable_sfx=None
    for uid,j in sorted(jobs.items()):
        require(re.fullmatch("[a-z0-9_-]+",uid) and j["scenes"] and set(j["scenes"])<=scenes.keys(),uid)
        cat, path = j["category"], j["path"]
        p = workspace(path)
        rev = spec.get("reviews",{}).get(uid,{})
        c, f = registry.get(path,({},{}))
        sha = digest(p) if p.is_file() else None
        if sha:
            hashes[sha].append(uid)
        reason = ""
        try:
            key = (path,cat,j.get("duration",0),j.get("component"))
            if key not in cache:
                cache[key] = inspect(p,cat,*key[2:])
            if f:
                require(f["sha256"]==sha,"Registry checksum mismatch")
        except (ValueError,OSError,KeyError,SyntaxError,subprocess.SubprocessError) as exc:
            reason = str(exc)
        technical = not reason
        reviewed = bool(sha and rev.get("sha256")==sha and rev.get("reviewer") and rev.get("evidence")
                        and workspace(rev["evidence"]).is_file())
        rights = {k:rev.get(k) or c.get(k) or j.get(k) for k in ("author","source","license","attribution")}
        if cat=='audio' and technical and path.startswith('assets/sound-effects/') and 'rights_checked' not in rev:
            if reusable_sfx is None:
                import sound_finder
                reusable_sfx={a['path']:a for a in sound_finder.inventory(ROOT,episode) if a['rights']=='reusable effect'}
            entry=reusable_sfx.get(path)
            if entry and entry['sha256']==sha and not any(x.get('conflict') for x in (rev,j)):
                catalog={k:entry[k] for k in ('author','source','license')}
                if all(not rights[k] or rights[k]==v for k,v in catalog.items()):
                    rights.update(catalog)
                    rights['attribution']=rights['attribution'] or 'Mixkit · '+entry['title']
                    rev=dict(rev,rights_checked=True)
        approved = reviewed and rev.get("approved") is True
        if technical and not approved:
            reason = "Inspect and approve current file"
        if not reason and not (all(rights.values()) and rev.get("rights_checked") is True):
            reason = "Document source, author, license, attribution and rights review"
        if not reason and cat in ("master","expression","pose") and not f:
            reason = "Register verified character file"
        if not reason and (cat=="prop" or cat=="interaction") and not j.get("anchors"):
            reason = "Define anchors"
        if cat=="interaction" and (not all(j.get(k) for k in CONTACT+["participants"]) or rev.get("movement_inspected") is not True
                                    or rev.get("test_context") != fingerprint):
            reason = reason or "Inspect movement with complete contact metadata"
        route = "MODIFY" if sha else j.get("route","GENERATE")
        if j.get("route")=="USER_INPUT_REQUIRED" and rev.get("user_supplied") is not True and not (reuse and any(x["source"]==path and uid==slug(x["request"]["name"])+"_source" for x in reuse["rows"])):
            reason = "User-supplied material required at "+path
            route = "USER_INPUT_REQUIRED"
        if j.get("route")=="BLOCKED":
            reason = j.get("blocker") or "Resolve documented blocker before approval"
            route = "BLOCKED"
        if sha in legacy_hashes:
            reason = "Legacy art excluded. Plan a fresh ID and path from recording frames."
            route, approved = "BLOCKED", False
        require(route in ROUTES,uid)
        records[uid] = dict(id=uid,name=j.get("name",uid.replace("_"," ")),category=cat,scenes=j["scenes"],
            path=path if sha else None,expected_path=path,sha256=sha,**rights,version=j.get("version",1),
            method=j.get("method","existing" if sha else route),essential=j.get("essential",True),
            dependencies=j.get("dependencies",[]),technical=technical,metadata=cache.get(key),
            reviewed=reviewed,quality="approved" if approved else "pending",reason=reason,
            status=route if reason else "READY",anchors=j.get("anchors"),character=j.get("character"),
            reuse_candidate=bool(f and technical),component=j.get("component"))
    done = set()
    def resolve(uid, stack):
        require(uid in records and uid not in stack,"Unknown or cyclic dependency "+uid)
        r = records[uid]
        if uid not in done:
            for dep in r["dependencies"]:
                resolve(dep,stack+[uid])
                if not records[dep]["ready"]:
                    r["reason"] += " | needs "+dep
                    if r["status"]=="READY":
                        r["status"]="BLOCKED"
            r["ready"] = r["status"]=="READY"
            r["reusable"] = r["ready"] and bool(spec.get("reviews",{}).get(uid,{}).get("reuse"))
            done.add(uid)
    for uid in records:
        resolve(uid,[])
    for uid,r in records.items():
        if r["ready"]:
            continue
        j = jobs[uid]
        cat = r["category"]
        shot = scenes[r["scenes"][0]]
        prior = old.get(uid,{})
        path = j["path"]
        prompt = j.get("prompt") or f"{r['name']} ({cat}) for {shot['interaction']}. Camera {shot['camera']}. "
        if cat in ("master", "pose", "expression"):
            if r["sha256"] in legacy_hashes or j.get("master") in library["legacy_art_sha256"]:
                prompt = "Start fresh for " + str(r["character"]) + ". "
            prompt += " Inspect V3 primary evidence via CHARACTER_DESIGN_V3.md and expand templates/characters/prompts.md. Use licensed appearance evidence separately. Preserve actor-side cues and use motivated facial asymmetry, coordinated whole-face acting and variable hand-drawn ink without added noise."
        elif cat in ART:
            prompt += " Use original organic black ink, flat saturated fills and minimal shade in the shot-specific V3 palette. "+("Hand-drawn 9:16 environment, perspective floor, clear acting space, intentional light, foreground cover, middle action plane and distant layer." if cat=="background" else "Clean transparent silhouette.")
        queue.append(dict(id=uid,episode=episode,scenes=r["scenes"],category=cat,character=r["character"],
            expression=j.get("expression",uid if cat=="expression" else None),pose=j.get("pose",uid if cat=="pose" else None),
            action=j.get("action",shot["interaction"]),angle=j.get("angle",shot["camera"]),gaze=j.get("gaze"),
            master=j.get("master") if j.get("master") in registry else None,
            previous=j.get("previous") if not r["character"] or j.get("previous") in registry else None,prompt=prompt,
            negative="No duplicate features, extra limbs, identity drift, stand-ins, baked captions or unlicensed media",
            expected_path=path,dependencies=r["dependencies"],priority=1 if r["essential"] else 2,
            route=r["status"],status=prior.get("status","pending") if prior.get("context")==fingerprint and prior.get("sha256")==r["sha256"] else "inspect" if r["path"] else "pending",
            retries=prior.get("retries",0),notes=prior.get("notes",""),quality=r["quality"],context=fingerprint,
            sha256=r["sha256"],candidates=[v for v in index[slug(Path(path).stem)]
                if v != path and v not in library["legacy_art_sha256"] and (not r["character"] or (v in registry and slug(r["character"]) in slug(v)))],reason=r["reason"]))
    if reuse:apply_queue(queue,reuse)
    queue.sort(key=lambda q:q["priority"])
    inventory = {}
    for sid,s in scenes.items():
        items = [r for r in records.values() if sid in r["scenes"]]
        inventory[sid] = [r["id"] for r in items]
        for category in ["background"] + (["interaction"] if s.get("interaction") else []):
            if not any(r["category"]==category and r["essential"] for r in items):
                issues.append(sid+" needs "+category)
        if not any(a["scene"]==sid for a in spec["audio"]):
            issues.append(sid+" needs audio or explicit silence")
    for cue in spec["audio"]:
        scene = scenes[cue["scene"]]
        require(scene["start_sec"]<=cue["start"]<cue["end"]<=scene["end_sec"],"Audio timing")
        if cue["id"]!="silence":
            r = records[cue["id"]]
            require(r["category"]=="audio" and cue["scene"] in r["scenes"] and r["essential"],"Audio binding")
            if r["technical"] and r["metadata"]["seconds"]+.04 < cue.get("offset",0)+cue["end"]-cue["start"]:
                issues.append("Short audio "+cue["id"])
    rows = list(records.values())
    essential = sum(r["essential"] for r in rows)
    ready = bool(essential and not issues and not any(q["priority"]==1 for q in queue))
    if reuse:
        bound=set()
        for row in reuse["rows"]:
            uid=row["request"]["job"]
            if uid in bound or row["action"]!="REUSE_EXISTING":continue
            if not records.get(uid,{}).get("ready") or records[uid]["path"]!=row["path"]:continue
            bound.add(uid)
            if ready:
                vault.event(dict(event_id=episode+"-"+uid+"-"+row["asset_id"],episode=episode,
                    event="reused",name=row["person_id"],asset_id=row["asset_id"]))
        reuse["metrics"].update(cleared_bindings=len(bound),collection_seconds=round(time.monotonic()-started,5))
        if ready:reuse["metrics"]["reused"]=len(bound)
        save(folder/"character_reuse.json",reuse)
        if ready and bound:vault.publish()
    stats = dict(total=len(rows),essential=essential,optional=len(rows)-essential,
        existing=sum(bool(r["path"]) for r in rows),reusable=sum(r["reuse_candidate"] or r["reusable"] for r in rows),
        cleared_reuse=sum(r["reusable"] for r in rows),
        collected=sum(r["method"]=="collected" and bool(r["path"]) for r in rows),
        generated=sum(r["method"]=="generated" and bool(r["path"]) for r in rows),
        technical=sum(r["technical"] for r in rows),reviewed=sum(r["reviewed"] for r in rows),
        missing=sum(not r["path"] for r in rows),blocked=sum(q["route"] in ("BLOCKED","USER_INPUT_REQUIRED") or "needs " in q["reason"] for q in queue),
        tests=sum(q["category"]=="interaction" for q in queue),complete=len(rows)-len(queue),
        percent=round(100*(len(rows)-len(queue))/len(rows),1) if rows else 0)
    result = dict(episode=episode,selection=choice and choice["choice"],dry_run=dry,ready=ready,
                  context=fingerprint,counts=stats,issues=issues,outstanding=[q["id"] for q in queue])
    outputs = dict(sound_requirements=reference_guide.sound(),asset_manifest=dict(assets=rows,scenes=inventory,duplicates=[v for v in hashes.values() if len({records[u]["path"] for u in v})>1]),
        asset_dependencies={k:r["dependencies"] for k,r in records.items()},generation_queue=queue,
        missing_assets=[r for r in rows if not r["ready"]],audio_plan=spec["audio"],
        reference_sources=dict(sources=spec["sources"],cast=cast["cast"],cache=index["asset_manifest"]),
        interaction_plan=[j for j in jobs.values() if j["category"]=="interaction"])
    for name,data in outputs.items():
        save(folder/(name+".json"),data)
    report = ["# "+episode, "Ready" if ready else "Hold", *issues,
              "Technical checks include source function presence. Reusable candidates still need use-specific clearance. "
              "Missing, blocked and test counts overlap. MODIFY includes checks on existing files.",
              "## Registered reuse candidates", ", ".join(r["id"] for r in rows if r["reuse_candidate"]),
              "## Counts",
              *[f"- {k} — {v}" for k,v in stats.items()], "## Outstanding work",
              *[f"- {','.join(q['scenes'])} · {q['id']} · {q['reason']} → {q['expected_path']}" for q in queue]]
    lib.atomic(folder/"ASSET_COLLECTION_REPORT.md","\n\n".join(report)+"\n")
    save(folder/"asset_readiness.json",result)
    return result


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("episode")
    parser.add_argument("--dry-run",action="store_true")
    parser.add_argument('--direct-preview',action='store_true',help='Direct screenplay with supplied artwork, private 540p review only')
    args = parser.parse_args()
    if not args.dry_run:
        verify_handoff(workspace("episodes/"+args.episode))
    if args.direct_preview:
        from direct_preview import collect
        require(not args.dry_run and re.fullmatch('[a-z0-9_-]+',args.episode),'Live preview slug')
        result=collect(workspace('episodes/'+args.episode))
    else:
        result = compile_assets(args.episode,args.dry_run)
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if args.dry_run or result["ready"] else 2)

