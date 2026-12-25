"""Retrieve evidence. Advice never supplies media, rights, scores or shot approval."""
import json,sys,re,math
from pathlib import Path
import football_memes as fm
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'research/reference-intelligence'
def get(name):
    return json.loads((D/(name+'.json')).read_text(encoding='utf-8-sig'))
def cast(recording):
    """Study only. Suggested identifications never enter the alias lookup."""
    roles=get('characters/roles')[recording]
    notes=get('characters/design_notes')
    named=[]
    for p in get('characters/profiles'):
        note=notes.get(p['subject'],{})
        for field,source in [('study',p['frames']),('comparison',note.get('compare',''))]:
            for key,times in re.findall(r'(R\d+) ([\d.,]+)',source):
                if key==recording:
                    named.append(dict(subject=p['subject'],basis=field,seconds=[float(t) for t in times.split(',')],confidence=note.get('confidence')))
    return dict(recording=recording,subjects=named,roles=roles,overview=str(D/'videos'/recording/'overview.jpg'))

def player_design(name,studies,notes=None):
    if notes is None:notes=get('characters/design_notes')
    keys=[k for k,v in notes.items() if fm.norm(name) in map(fm.norm,[k,*v.get('aliases',[])])]
    note=notes.get(studies[0]['subject']) if len(studies)==1 else notes[keys[0]] if not studies and len(keys)==1 else None
    # Provide a place to inspect, never an automatic identity assignment.
    leads=[]
    if not studies:
        for recording,rows in get('characters/roles').items():
            for row in rows:
                if row.get('possible') and fm.norm(row['possible'])==fm.norm(name):
                    leads.append(dict(recording=recording,second=row['second'],role=row['role'],status='unverified'))
    return dict(subject=name,studies=studies,direction=note,
        unverified_leads=leads,
        method=get('characters/method') if not studies else None,
        next_step='Inspect cited frames and verify identity for the period' if studies else 'No indexed match. Use individual evidence and verify the period',
        check='Record the defining feature, supporting contour and independent body gesture. Compare with kit hidden and head covered.')

def character(name):
    key=fm.norm(name)
    if not key:raise ValueError('empty character')
    notes=get('characters/design_notes')
    profiles=get('characters/profiles')
    matches=[p for p in profiles if key in map(fm.norm,[p['subject'],*p.get('aliases',[]),*notes.get(p['subject'],{}).get('aliases',[])])]
    if len(matches)>1:matches=[]
    rows=fm.records()
    facts=fm.lookup([name],rows)[name]
    return dict(studies=matches,player_design=player_design(name,matches,notes),context=facts,documented=[r for r in rows if isinstance(facts,list) and r['id'] in facts],guide='research/reference-intelligence/CRAFT.md',
        research=[] if matches and isinstance(facts,list) else [name+' official profile period gesture celebration interview',name+' fan reaction counterexamples footage rights'])

def emotion(state,cause,target):
    lib=get('expressions/library')
    if not all(isinstance(t,str) and t.strip() for t in (state,cause,target)) or state not in lib['states']:raise ValueError('one contextual emotion, cause and target required')
    row=lib['states'][state]
    return dict(row,**lib['modes'][row['mode']],cause=cause,target=target)
def select(reason,target):
    states=get('expressions/library')['states']
    hits=[k for k,v in states.items() if fm.norm(v['reason'])==fm.norm(reason)]
    if len(hits)!=1:raise ValueError("Choose one supported narrative reason or use emotion explicitly")
    return dict(state=hits[0],**emotion(hits[0],reason,target))
def story(ids=()):
    timing=get('comedy-timing/profiles')
    fans=get('football-memes/supporters')
    lessons=get('storytelling/lessons')
    return {k:dict(fan_sample=fans.get(k),device=r['mechanism'],principle=r['principle'],source=r['evidence'],
        transfer=lessons[k]['lesson'],avoid=lessons[k]['signature']) for k,r in timing.items() if not ids or k in ids or set(ids).intersection(r['evidence'])}
def timing(key):
    profiles=get('comedy-timing/profiles')
    if key not in profiles:raise ValueError('unreviewed reference')
    r=profiles[key]
    return dict(r,windows=get('comedy-timing/windows')['rows'].get(key,{}),intervals=[round(b['end']-b['start'],3) for b in r['beats']])
def board(ids):
    hits=story(ids) or story()
    lessons=get('storytelling/lessons')
    return {k:dict(timing(k),scene_study=lessons[k]['scene'],internal_sheet=f'research/reference-intelligence/storytelling/backgrounds/{k}.jpg') for k in hits}
def acting(beat):
    key=beat.get('study','R11')
    profile=timing(key)
    state=beat.get('state','').casefold()
    if state in get('expressions/library')['states']:
        profile['principle']+=' '+emotion(state,beat.get('reason'),beat.get('gaze'))['body']
    if 'emotion' in beat:
        if state and state!=beat['emotion']:raise ValueError('conflicting state')
        pose=emotion(beat['emotion'],beat.get('cause') or beat.get('reason'),beat.get('target') or beat.get('gaze'))
        profile['principle']+=' '+pose['face']+' / '+pose['body']
    return dict(study=key,windows=profile['windows'],device=profile['mechanism'],comparison=profile['intervals'],note=profile['principle'])
def sound():
    files=[p for name in ('audio','sound-effects','music') for p in (ROOT/'assets'/name).rglob('*') if p.suffix.lower() in ('.wav','.mp3','.flac','.ogg','.m4a','.aac') and p.is_file()]
    result={}
    cues=get('sound-design/cues')
    for k,(vid,t,job,pattern) in get('sound-design/requirements').items():
        paths=[p.relative_to(ROOT).as_posix() for p in files if pattern and re.search(pattern,p.stem,re.I)]
        result[k]=dict(source=vid,time=t,function=job,heard=cues[vid]['heard'],local_candidates=paths,status='intent only' if not pattern else 'check rights and audition' if paths else 'missing by name')
    return result
def checks():
    return {k:dict(v,status='NOT_VERIFIED',second=None,evidence='') for k,v in get('quality-benchmarks/checks').items()}
def compare(rows,duration):
    states={}
    for name in checks():
        r=rows.get(name,{})
        t=r.get('second')
        valid=type(t) in (int,float) and 0<=t<duration and str(r.get('evidence') or '').strip().lower() not in ('','unknown','tbd','pending')
        states['reference '+name]='NEEDS_CORRECTION' if r.get('status')=='FAIL' else 'PASS' if valid and r.get('status')=='PASS' else 'NOT_VERIFIED'
    return states
def contacts(schedule,locks):
    for lock in locks:
        a,b=lock['start'],lock['end']
        tol=lock['pixels']
        if not 0<=a<b<=len(schedule) or not math.isfinite(tol) or tol<0:raise ValueError('contact window')
        for frame in schedule[a:b]:
            point=frame['world'][lock['joint']][:2]
            target=frame['world'][lock['other']][:2] if 'other' in lock else lock['point']
            err=math.dist(point,target)
            if not math.isfinite(err) or err>tol:raise ValueError(f"contact drift {lock['joint']} at {frame['frame']}")
if __name__=='__main__':
    cmd,*args=sys.argv[1:]
    print(json.dumps(dict(character=character,cast=cast,select=select,emotion=emotion,story=lambda *ids:story(ids),board=lambda *ids:board(ids),motion=timing,sound=sound,quality=checks)[cmd](*args),indent=2))
