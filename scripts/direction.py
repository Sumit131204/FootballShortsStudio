"""Sample a directed shot on the studio frame clock. No browser state or timers."""
import reference_guide
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"animation-presets"))
from penalty_motion import ease
from story_assets import require

CURVES = {
    "linear": lambda t:t, "hold":lambda t:0, "in":lambda t:t*t,
    "out":lambda t:1-(1-t)**2, "smooth":lambda t:ease(t,0,1),
    "overshoot":lambda t:1+(t-1)**2*(2.45*t-1),
    "anticipate":lambda t:t*t*(2*t-1), "impact":lambda t:t**3,
    "recoil":lambda t:1-(1-t)**4, "follow":lambda t:math.sin(t*math.pi/2),
    "settle":lambda t:1-(1-t)**3
}
SHOTS = "establishing wide medium two close extreme shoulder pov reaction reveal tracking".split()
CUTS = "hard reaction match action sound fade loop".split()
FIELDS = "intention emotion focus gaze expression posture hands weight timing intensity relationship objects".split()


def sample(keys, f):
    # [frame,x,y,scale,angle, incoming curve, optional vertical arc]
    a = keys[0]
    for b in keys[1:]:
        if f < b[0]:
            t = CURVES[b[5] if len(b)>5 else "smooth"](max(0,(f-a[0])/(b[0]-a[0])))
            v = [x+(y-x)*t for x,y in zip(a[1:5],b[1:5])]
            if len(b)>6:
                v[1] -= b[6]*4*t*(1-t)
            return v
        a = b
    return a[1:5]


def idle(seed, start, end, amount):
    rng = random.Random(seed)
    keys = [[start,0,0,1,0]]
    f = start
    while f+30 < end:
        f += rng.randint(26,45)
        if f >= end:
            break
        sign = 1 if len(keys)%2 else -1
        keys.append([f,rng.uniform(-1,1)*amount,-sign*rng.uniform(.6,1.3)*amount,1,
                     sign*amount*rng.uniform(.12,.32)])
    return keys+[[end,0,0,1,0]]


def point(pose, anchor):
    x,y,s,r = pose
    u,v = anchor
    c,d = s*math.cos(math.radians(r)), s*math.sin(math.radians(r))
    return x+c*u-d*v,y+d*u+c*v


def held(events, f, default=None):
    return next((value for at,value in reversed(events) if f>=at),default)


def check_v3(plan):
    """Cross-check native HyperFrames tracks against story beats, before composition."""
    require(plan.get('acting_beats'), 'V3 needs acting beats')
    layers={t['id']:t for t in plan['tracks']}
    for layer in layers.values():
        require('idle' not in layer, 'Key motivated motion instead of procedural idle')
    for shot in plan['camera']:
        if len({tuple(k[1:5]) for k in shot['keys']})>1:
            require(shot.get('move_reason','').strip(), 'Specify information revealed by movement')
    for b in plan['acting_beats']:
        reference_guide.acting(b)
        event=b['trigger_frame']
        reaction=event+b['delay']
        hold=reaction+b['transition']
        recovery=hold+b['hold']
        require(all(type(b.get(k)) is int for k in ('perception','realization')) and
                event<=b['perception']<=b['realization']<=reaction<=hold<recovery<=plan['frames'],
                'Perception and realization must precede response')
        t=layers[b['drawing_track']]
        keys=t['frame_events']
        require(t.get('start',0)<=hold<recovery<=t.get('end',plan['frames']) and
                held(keys,hold)==b['drawing'] and not any(hold<f<recovery and a!=b['drawing'] for f,a in keys),
                'Drawing does not cover reaction hold')
        times=dict(event=event,perception=b['perception'],realization=b['realization'],
                   reaction=reaction,hold=hold,recovery=recovery)
        for cue in b.get('sync',[]):
            expected=times[cue['phase']]+cue.get('offset',0)
            matches=[x['start'] for x in plan['audio'] if x.get('id')==cue['id']]
            require(matches==[expected] and 0<=expected<plan['frames'],'Check cue sync')


def solve(plan):
    n = plan["frames"]
    require(plan["fps"]==30 and isinstance(n,int) and n>0,"Frame clock")
    shots = plan["camera"]
    layers = plan["tracks"]
    ids = {t["id"]:t for t in layers}
    require(len(ids)==len(layers),"Duplicate layer")
    if plan.get("creative_version")==3:
        check_v3(plan)
    check_speech(plan)
    acting_notes = audit_acting(plan) if "acting_beats" in plan else ["Missing acting timeline"]
    heads = {}
    for layer in layers:
        if layer.get("mode")=="full_head":
            spans = heads.setdefault(layer.get("cleared_base"), [])
            a,b = layer.get("start",0), layer.get("end",n)
            require(all(b<=x or a>=y for x,y in spans),"Conflicting expression tracks")
            spans.append((a,b))
    for c in plan["contacts"]+plan["effects"]+plan["captions"]:
        require(0<=c["start"]<c["end"]<=n,"Event outside timeline")
    for t in layers:
        for field in ("owners","layers"):
            times=[f for f,_ in t.get(field,[])]
            require(times==sorted(set(times)) and all(0<=f<n for f in times),"Ownership or depth clock")
        if t.get("mode")=="full_head":
            require(t.get("cleared_base") in ids and ids[t["cleared_base"]].get("mode")=="headless",
                    "Full head needs approved cleared body")
    for actor in plan["performance"]:
        require(all(actor.get(k) for k in FIELDS),"Missing acting direction")
    continuity = []
    for i,shot in enumerate(shots):
        require(shot["shot"] in SHOTS and shot["cut"] in CUTS and shot["why"],"Motivate shot")
        require(shot["start"]==(shots[i-1]["end"] if i else 0) and shot["end"]>shot["start"],"Shot gap")
        if i:
            prev = shots[i-1]["continuity"]
            changes = [k for k in set(prev)|set(shot["continuity"]) if prev.get(k)!=shot["continuity"].get(k)]
            continuity.append(dict(frame=shot["start"],changes=sorted(changes),reason=shot.get("bridge")))
            require(not changes or shot.get("bridge"),"Explain continuity change "+str(changes))
    require(shots[-1]["end"]==n,"Shot coverage")
    drift = {}
    for t in layers+shots:
        times = [k[0] for k in t["keys"]]
        require(times==sorted(set(times)) and all(type(f)==int and 0<=f<=n for f in times),"Motion clock")
        if "idle" in t:
            drift[t["id"]] = idle(*t["idle"])
        if "phases" in t:
            phases=t["phases"]
            events=dict(t["frame_events"])
            require(len(phases)==5 and phases==sorted(set(phases)) and all(k in events for k in phases)
                    and len(set(events.values()))>=3,"Need start, anticipation, action, follow and recovery poses")
    frames = {uid:[] for uid in ids}
    errors = {}
    for f in range(n):
        shot = next(s for s in shots if s["start"]<=f<s["end"])
        camera = sample(shot["keys"],f)
        world = {}
        active = set()

        def anchor(uid,key):
            layer = ids[uid]
            state = held(layer.get("frame_events",[]),f)
            return layer.get("pose_anchors",{}).get(state,layer.get("anchors",{}))[key]

        def locate(uid):
            if uid in world:
                return world[uid]
            require(uid not in active,"Attachment cycle")
            active.add(uid)
            t = ids[uid]
            x,y,s,r = sample(t["keys"],f)
            if uid in drift:
                dx,dy,_,dr = sample(drift[uid],f)
                x,y,r = x+dx,y+dy,r+dr
            parent = held(t.get("owners",[]),f,t.get("parent"))
            if parent:
                if isinstance(parent,str):
                    p = locate(parent)
                    x,y = point(p,(x,y))
                else:
                    owner,hand,grip = parent
                    p = locate(owner)
                    x,y = point(p,anchor(owner,hand))
                    dx,dy = point((0,0,s*p[2],r+p[3]),anchor(uid,grip))
                    x,y = x-dx,y-dy
                s,r = s*p[2],r+p[3]
            active.remove(uid)
            world[uid]=(x,y,s,r)
            return world[uid]

        for uid,t in ids.items():
            x,y,s,r = locate(uid)
            depth = t.get("depth",1)
            cx,cy,z,angle = camera
            z=1+(z-1)*depth
            x,y = point((270,480,z,angle*depth),(x-270-(cx-270)*depth,y-480-(cy-480)*depth))
            alpha = int(t.get("start",0)<=f<t.get("end",n))
            if shot["cut"]=="fade":
                alpha *= min(1,(f-shot["start"])/shot.get("fade_frames",5))
            frames[uid].append((x,y,s*z,r+angle*depth,alpha,held(t.get("layers",[]),f,t.get("z",0))))
        for c in plan["contacts"]:
            if c["start"]<=f<c["end"]:
                def pos(ref):
                    return point(world[ref[0]],anchor(*ref)) if isinstance(ref[0],str) else ref
                err = math.dist(pos(c["a"]),pos(c["b"]))
                # Matched world anchors may separate under parallax or a hidden layer.
                if all(isinstance(c[k][0],str) for k in ('a','b')):
                    def screen(ref):
                        pose=frames[ref[0]][f]
                        require(pose[4]>0 or shot["cut"]=="fade",f"Hidden contact {c['id']} frame {f}")
                        return point(pose[:4],anchor(*ref))
                    err=max(err,math.dist(screen(c["a"]),screen(c["b"])))
                errors[c["id"]] = max(errors.get(c["id"],0),err)
                require(err<=c.get("tolerance",1),f"Contact {c['id']} frame {f}: {err:.2f}px")
    require(len(errors)==len(plan["contacts"]),"Contact outside timeline or duplicate")
    guidance=[reference_guide.acting(b) for b in plan['acting_beats']] if plan.get('creative_version')==3 else []
    return frames,dict(reference_guidance=guidance,acting_notes=acting_notes,cuts=continuity,max_anchor_error_px=errors)


def hybrid_joint(uid, owner, socket, pivot, size, poses, turns, *, z=0, depth=1):
    """Build a normal direction track. Poses are (frame, asset ID, local anchors).
    Turns are (frame, relative degrees[, incoming curve]). Art origin is top left.
    """
    require(poses and turns and poses[0][0]==turns[0][0]==0, "Joint needs initial state")
    anchors = {}
    for frame, asset, points in poses:
        require(pivot in points and anchors.setdefault(asset,points)==points, "Check pivot or reused pose")
    events = [[f,a] for f,a,_ in poses]
    require([f for f,_ in events]==sorted(set(f for f,_ in events)), "Joint pose clock")
    keys = [[f,0,0,1,angle,*curve] for f,angle,*curve in turns]
    return dict(id=uid, parent=[owner,socket,pivot], size=size, frame_events=events,
                keys=keys, pose_anchors=anchors, z=z, depth=depth)


def action_keys(action, start, states, pace=1):
    """Board helper. Bind artist-specified states before collection, never synthesize a pose."""
    import json
    offsets=json.loads((Path(__file__).resolve().parents[1]/"animation-presets/actions.json").read_text())[action]
    times=[start+round(i*pace) for i in offsets]
    require(len(set(times))==5 and pace>0 and len(states)==5 and len(set(states))>=3 and all(states),
            "Supply five directed keys and at least three distinct drawings")
    return [[f,key] for f,key in zip(times,states)]


def check_speech(plan):
    for cue in plan["audio"]:
        if cue["bus"]!="dialogue":
            continue
        t=next(t for t in plan["tracks"] if t["id"]==cue["speaker_track"])
        closed=set(t["closed"])
        events=t["frame_events"]
        a,b=cue["start"],cue["end"]
        require(any(a<=f<b and name not in closed for f,name in events),"Missing speaking drawing")
        for start,end in cue.get("pauses",[])+[[b,min(b+1,t.get("end",plan["frames"]))]]:
            require(all(held(events,f) in closed for f in range(start,end)),"Close mouth on pause")



def audit_acting(plan):
    """Reject contradictory clocks. Return artistic prompts for human review."""
    require(plan['fps']==30 and plan['acting_beats'], "Supply acting beats at 30 fps")
    notes, previous, changes, starts = [], {}, {}, {}
    for b in sorted(plan['acting_beats'], key=lambda b:b['trigger_frame']+b['delay']):
        who = b['character']
        fields = "character trigger knowledge intent previous state personality relationship significance reason gaze head body drawing"
        require(all(isinstance(b.get(k),str) and b[k].strip() for k in fields.split()),"Missing motivation or dominant state")
        require(b['intensity'] in ('subtle','moderate','exaggerated'),"Intensity")
        f,d,t,h = (b[k] for k in ('trigger_frame','delay','transition','hold'))
        require(all(type(i)==int for i in (f,d,t,h)) and min(f,d)>=0 and t>=0 and h>0
                and f+d+t+h<=plan['frames'],"Invalid transition timing")
        at=f+d
        if who in previous:
            end,state=previous[who]
            require(at>=end,"Conflicting expression tracks")
            if state!=b['previous']:
                notes.append(f"{who} F{at} explain discontinuity")
        previous[who]=(at+t+h,b['state'])
        if not b.get('synchrony_reason'):
            for other in starts.get(at,[]):
                notes.append(f"F{at} review simultaneous responses of {other} and {who}")
        starts.setdefault(at,[]).append(who)
        if h<15 and b.get('important',True):
            notes.append(f"{who} F{at} short hold")
        if b.get('secondary') and not b.get('support_reason'):
            notes.append(f"{who} F{at} justify secondary")
        seq=changes.setdefault(who,[])
        seq.append((at,b['drawing']))
        if len(seq)>=3 and at-seq[-3][0]<21 and len(set(x for _,x in seq[-3:]))>1:
            notes.append(f"{who} F{at} rapid cycling")
    for layer in plan.get('tracks',[]):
        if layer.get('idle') and layer['idle'][2]-layer['idle'][1]>60 and layer['idle'][3]:
            notes.append(f"{layer['id']} review repeated idle")
        if layer.get('mode')=='full_head' or layer.get('sequence')=='expression_sequence':
            keys=layer.get('frame_events',[])
            for (a,_),(b,_),(c,_) in zip(keys,keys[1:],keys[2:]):
                if c-a<21:
                    notes.append(f"{layer['id']} F{c} rapid cycling or blink")
    for actor in {r['actor'] for r in plan.get('performance',[])} - set(previous):
        notes.append(f'{actor} missing acting beats')
    for action,cue in plan.get('sync_frames',[]):
        require(all(type(i)==int and 0<=i<plan['frames'] for i in (action,cue)), 'Sync clock')
        if plan.get('audio') and not any(row['start']==cue for row in plan['audio']):
            notes.append(f'F{cue} missing scheduled sound')
        if abs(action-cue)>1:
            notes.append(f"F{action} check sound at F{cue}")
    return notes

def audit_refinement(plan,frames,assets,root,cues):
    """Raise on technical contradictions. Return prompts for human review only."""
    notes=[]
    spec=plan['refinement']
    for t in plan['tracks']:
        for _,key in t.get('frame_events',[]):
            require(key in assets and (root/assets[key]).is_file(),'Missing production asset '+key)
    for b in spec.get('beats',[]):
        require(isinstance(b.get('trigger'),int) and 0<=b['trigger']<plan['frames'] and b.get('intent') and b.get('character'),'Missing trigger or intent')
        require(b.get('hold',0)>0,'Missing reaction hold')
        if len(set(b['states']))>1 and not b.get('bridge'):
            notes.append(b['character']+' check unrelated states or missing intermediate')
    for h in spec.get('holds',[]):
        a,b=h['start'],h['end']
        require(0<=a<b<=plan['frames'],'Hold interval')
        poses=frames[h['track']][a:b]
        require(len(poses)==b-a and all(v[4] and v==poses[0] for v in poses),'Motion in deliberate hold')
    for hit in spec.get('strikes',[]):
        f=hit['frame']
        t=next(t for t in plan['tracks'] if t['id']==hit['track'])
        # Use world coordinates. A camera cut can change the apparent position.
        if not hit.get('arrival'):
            require(all(sample(t['keys'],j)==sample(t['keys'],f) for j in range(t.get('start',0),f)),'Ball moved before strike')
        require(sample(t['keys'],f+1)[:2]!=sample(t['keys'],f)[:2],'Missing release')
        require(any(c['id']=='kick' and abs(c['start_frame']+c.get('attack_ms',0)*plan['fps']/1000-f)<=1 for c in cues),'Kick audio out of sync')
    for pin in spec.get('plants',[]):
        t=next(t for t in plan['tracks'] if t['id']==pin['track'])
        a,b=pin['start'],pin['end']
        require(a<b,'Empty foot plant')
        def sole(f):
            u=t
            pos=point(sample(u['keys'],f),pin['sole'])
            while u.get('parent'):
                u=next(x for x in plan['tracks'] if x['id']==u['parent'])
                pos=point(sample(u['keys'],f),pos)
            return pos
        require(max(math.dist(sole(f),sole(a)) for f in range(a,b))<=pin.get('tolerance',1),'Foot sliding')
    for cut in spec.get('cuts',[]):
        if not cut.get('reason'):notes.append('Unmotivated cut F'+str(cut['frame']))
    for change in spec.get('swaps',[]):
        if not change.get('bridge'):
            notes.append('Inspect abrupt pose change F'+str(change['frame']))
        if change.get('trigger') is None:notes.append('Missing expression trigger F'+str(change['frame']))
    views=[(s['shot'],tuple(s['keys'][0][1:5])) for s in plan.get('camera',[])]
    for i in range(2,len(views)):
        if views[i-2]==views[i-1]==views[i]:notes.append('Review repeated composition at shot '+str(i+1))
    return notes

