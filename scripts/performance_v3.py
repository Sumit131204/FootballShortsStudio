"""Compile frame-exact local drawing, articulation, grip and sound schedules. No renderer."""
import reference_guide
from math import cos,sin,radians,isfinite
import json,sys
from pathlib import Path
PHASES='event perception realization reaction hold recovery'.split()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def transform(parent,local):
    x,y,a,s=parent
    u,v,b,t=local
    r=radians(a)
    return [x+s*(u*cos(r)-v*sin(r)),y+s*(u*sin(r)+v*cos(r)),a+b,s*t]
def sample(keys,f):
    prev=keys[0]
    for nxt in keys[1:]:
        if f<nxt[0]:
            u=(f-prev[0])/(nxt[0]-prev[0])
            if prev[2]=='step': return prev[1]
            if prev[2]=='ease': u=u*u*(3-2*u)
            return [a+(b-a)*u for a,b in zip(prev[1],nxt[1])]
        prev=nxt
    return prev[1]
def compile_shot(d):
    guidance=[reference_guide.acting(b) for b in d['beats']]
    length=d['frames']
    require(type(length)==int and length>0,'length')
    def valid(f):return type(f)==int and 0<=f<length
    nodes=d['nodes']
    require(nodes and 'camera' not in nodes,'reserved camera')
    tracks={k:v['keys'] for k,v in nodes.items()}
    tracks['camera']=d.get('camera',[[0,[0,0,0,1],'step']])
    if len(tracks['camera'])>1: require(d.get('camera_reason','').strip(),'unmotivated move')
    for keys in tracks.values():
        last=-1
        for f,x,mode in keys:
            require(valid(f) and f>last and len(x)==4 and all(map(isfinite,x)) and x[3]>0 and mode in ('step','ease','linear'),'bad key')
            last=f
        require(keys and keys[0][0]==0,'missing start')
    swaps={}
    for name,node in nodes.items():
        drawings=node.get('drawings',[])
        require(all(valid(f) and art for f,art in drawings) and len(dict(drawings))==len(drawings),'drawing conflict')
        if drawings: require(0 in dict(drawings),'initial drawing')
        swaps[name]=dict(drawings)
    holds={}
    for beat in d['beats']:
        times=[beat[k] for k in PHASES]
        actor=beat['node']
        require(actor in nodes and all(valid(t) for t in times) and times==sorted(times) and times[-2]<times[-1] and beat['cause'].strip() and beat['target'].strip(),'reaction order or cause')
        span=set(range(*times[-2:]))
        require(not holds.setdefault(actor,set()).intersection(span),'overlap')
        holds[actor].update(span)
        require(not set(swaps[actor]).intersection(span-{times[-2]}),'replacement inside hold')
    cues={}
    for cue in d.get('audio',[]):
        if 'beat' in cue:
            require(type(cue['beat'])==int and 0<=cue['beat']<len(d['beats']) and cue.get('phase') in PHASES,'audio reference')
        f=d['beats'][cue['beat']][cue['phase']]+cue.get('offset',0) if 'beat' in cue else cue['frame']
        require(valid(f) and cue['id'],'audio outside shot')
        cues.setdefault(f,[]).append(dict(id=cue['id'],sample=f*1600))
    grips={}
    for g in d.get('grips',[]):
        require(valid(g['start']) and type(g['end'])==int and g['start']<g['end']<=length and g['prop'] in nodes and g['hand'] in nodes,'grip')
        vec=g['offset']
        require(len(vec)==4 and all(map(isfinite,vec)) and vec[3]>0,'grip transform')
        for f in range(g['start'],g['end']):
            k=(g['prop'],f)
            require(k not in grips,'two owners')
            grips[k]=g
    result=[]; art={}
    for f in range(length):
        world={};visiting=set()
        def solve(k):
            if k in world:return world[k]
            require(k in nodes and k not in visiting,'missing joint or cycle')
            visiting.add(k)
            g=grips.get((k,f))
            parent=g['hand'] if g else nodes[k].get('parent')
            x=g['offset'] if g else sample(tracks[k],f)
            if parent is not None:x=transform(solve(parent),x)
            world[k]=x
            visiting.remove(k)
            return x
        for k in nodes:
            solve(k)
            if f in swaps[k]: art[k]=swaps[k][f]
        result.append(dict(frame=f,world=world,drawings=art.copy(),camera=sample(tracks['camera'],f),audio=cues.get(f,[]),holding=[k for k in holds if f in holds[k]]))
    reference_guide.contacts(result,d.get("contact_locks",[]))
    result[0]["reference_guidance"]=guidance
    return result
if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    print(json.dumps(compile_shot(data),allow_nan=False))
