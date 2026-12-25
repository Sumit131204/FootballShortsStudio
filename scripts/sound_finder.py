"""Local sound search and read-only scouting. No mixing or automatic clearance."""
import argparse,hashlib,json,re,wave
from pathlib import Path
import audio_rights
import reference_guide as guide

ROOT=guide.ROOT
CHOICES=guide.get('sound-design/choices')
FAMILIES=guide.get('sound-design/families')
EXT={'.wav','.mp3','.m4a','.flac','.ogg','.aac','.aif','.aiff'}

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def words(t):
    return ' '.join(re.findall(r'[^\W_]+',t.casefold()))

def inventory(root=ROOT,episode=None):
    root=root.resolve()
    if episode and not re.fullmatch(r'[a-zA-Z0-9_-]+',episode):
        raise ValueError('Use an episode slug')
    permissions=root/'episodes'/(episode or '_')/'audio/user_rights.json'
    reviews=read(permissions) if episode and permissions.is_file() else []
    assets=root/'assets'
    reuse_file=assets/'audio/reusable_sfx.json'
    reuse=read(reuse_file) if reuse_file.is_file() else {}
    catalogs=[*assets.glob('sound-effects/**/effects.json'),*assets.glob('audio/incoming/*review.json'),
              *root.glob('episodes/*/phase_b/effects.json'),assets/'audio/sound_index.json']
    records={}
    for catalog in catalogs:
        if not catalog.is_file():continue
        for row in read(catalog):
            path=row.get('path') or row.get('file')
            if path:
                key=Path(path).as_posix()
                records[key]={**records.get(key,{}),**row}
    for folder in ['sound-effects','audio','music']:
        for p in sorted((assets/folder).rglob('*')):
            if not p.is_file() or p.suffix.lower() not in EXT or not p.resolve().is_relative_to(assets/folder):continue
            path=p.relative_to(root).as_posix()
            with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
            row=records.get(path,{})
            mismatch=bool(row.get('sha256') and row['sha256']!=h)
            if mismatch:row={}
            ties=[a for a in reviews if a.get('episode')==episode and a.get('sha256')==h]
            blocked=mismatch or any(a.get('conflict') or a.get('status')==audio_rights.RESTRICTED for a in ties)
            blocked=blocked or bool(row.get('conflict')) or row.get('status')==audio_rights.RESTRICTED
            ok=next((a for a in ties if audio_rights.allowed(a,episode,p)),None)
            status='blocked' if blocked else 'episode evidence' if ok else 'licence review' if row.get('source') and row.get('license') and row.get('sha256')==h else 'unverified'
            known=reuse.get('files',{}).get(path)
            if (status=='licence review' and folder=='sound-effects' and known
                    and all(known.get(k) and known[k]==row.get(k) for k in ('sha256','source','author','license','download'))
                    and reuse.get('terms') and reuse.get('scope')):
                status='reusable effect'
            seconds=row.get('duration') if row.get('sha256')==h else None
            if p.suffix.lower()=='.wav':
                try:
                    with wave.open(str(p)) as f:seconds=round(f.getnframes()/f.getframerate(),4)
                except (wave.Error,EOFError,ZeroDivisionError):
                    if status!='blocked':status='decode review'
            title=row.get('title') or p.stem
            heard=row.get('heard','')
            yield dict(path=path,title=title,heard=heard,sha256=h,seconds=seconds,rights=status,
                       source=row.get('source'),terms=reuse['terms'] if status=='reusable effect' else row.get('terms'),author=row.get('author','unknown'),
                       license=row.get('license','unverified'),evidence=ok.get('evidence') if ok and not blocked else None,
                       scope=episode if status=='episode evidence' else reuse['scope'] if status=='reusable effect' else None,kind='music' if folder=='music' else row.get('kind','effect'),
                       tags=row.get('tags',[]))

def find(query,items,limit=4,intent=None):
    q=words(query)
    if not q:raise ValueError('Specify an effect')
    if q in ('quiet','silence'):return dict(query=q,state='intentional quiet',candidates=[])
    # An exact catalogue tag can identify a more specific sound than a family alias.
    if q not in FAMILIES and not intent:
        items=list(items)
        exact=[item for item in items if any(words(tag)==q for tag in item['tags'])]
        if exact and len({item['kind'] for item in exact})==1:
            items=exact
            if exact[0]['kind']=='music':
                return dict(find('music',items,limit),query=q)
    family=q
    if q not in FAMILIES:
        aliases=[(len(term),key) for key,r in FAMILIES.items() for term in [key,*r['matches']]
                 if key not in ('quiet','music') and ' '+term+' ' in ' '+q+' ']
        if aliases:family=max(aliases)[1]
    rule=FAMILIES.get(family,{})
    phrases=list(dict.fromkeys([q,*rule.get('matches',[])]))
    results=[]
    for item in items:
        if (family=='music')!=(item['kind']=='music'):continue
        text=' '+words(' '.join([item['title'],item['heard'],*item['tags']]))+' '
        matched=[p for p in phrases if ' '+p+' ' in text or ' '+p+'s ' in text]
        if family!='music' and not matched:continue
        if family=='music' and not item['tags'] and not item.get('heard'):continue
        if family=='music' and intent:
            matched=[intent] if intent in item['tags'] else []
            if not matched:continue
        rank={'episode evidence':0,'reusable effect':0,'licence review':1,'unverified':2,'decode review':3,'blocked':4}[item['rights']]
        detail=len(set(text.split())&set(q.split()))
        results.append((rank,-detail,-len(matched),item['path'],dict(item,matched=matched)))
    results.sort(key=lambda r:r[:-1])
    state='audition' if results and results[0][0]==0 else 'review rights' if results and results[0][0] in (1,2) else 'missing'
    selected=results[0][-1]['path'] if state=='audition' and family!='music' else None
    return dict(query=q,family=family,state=state,selected=selected,search=rule.get('search',query),
                discovery_only=rule.get('lead'),candidates=[r[-1] for r in results[:limit]])

def recommend(key):
    c=CHOICES[key]
    k=c['study']
    heard=guide.get('sound-design/cues')[k]
    return dict(**c,heard=heard['heard'],measured_quiet=heard['quiet'],
                story=guide.get('storytelling/lessons')[k]['title'])

def plan(data,root=ROOT):
    fps=data.get('fps',30)
    if fps!=30:raise ValueError('Expected 30 fps studio timeline')
    items=list(inventory(root,data.get('episode')))
    rows=[]
    if not data.get('beats'):raise ValueError('Provide sound beats')
    for b in data['beats']:
        frame,end=b['frame'],b['end_frame']
        if type(frame)!=int or type(end)!=int or not 0<=frame<end:raise ValueError('Check frame range')
        if not all(isinstance(b.get(k),str) and b[k].strip() for k in ('scene','cause','listener','tail','role','sound')):
            raise ValueError('Missing beat details')
        if b['role'] not in ('lead','support','quiet'):raise ValueError('Check sound role')
        query=b['sound']
        if (b['role']=='quiet')!=(words(query) in ('quiet','silence')):raise ValueError('Specify deliberate quiet consistently')
        if any(frame<r['end_frame'] and end>r['frame'] and
               ('quiet' in (r['role'],b['role']) or r['role']==b['role']=='lead') for r in rows):
            raise ValueError('Resolve overlapping leads or split the bed around quiet')
        ref=recommend(b['intent'])
        search=find(query,items,intent=b['intent'])
        if words(query)=='music':
            search['search']=ref['music']
        for pick in search['candidates']:
            duration=pick['seconds']
            pick['duration_check']='probe' if not isinstance(duration,(int,float)) else 'shorter than window' if duration<(end-frame)/fps else 'check offset and tail'
        rows.append(dict(**b,start_sec=round(frame/fps,4),end_sec=round(end/fps,4),
                         evidence=ref['study'],effect_direction=ref['effects'],
                         score='Mute all layers' if b['role']=='quiet' else ref['music'],search=search))
    rows.sort(key=lambda r:r['frame'])
    return dict(episode=data.get('episode'),fps=fps,stage='scouting only',cues=rows,
                gaps=[r['frame'] for r in rows if r['search']['state'] in ('missing','review rights')])

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=['inventory','find','intent','plan','memory'])
    cli.add_argument('value',nargs='?',default='')
    cli.add_argument('--episode')
    args=cli.parse_args()
    if args.action=='memory':print(memory());return
    if args.action=='plan':out=plan(read(Path(args.value)))
    elif args.action=='intent':out=recommend(args.value) if args.value else {k:v['when'] for k,v in CHOICES.items()}
    else:
        items=list(inventory(episode=args.episode))
        out=items if args.action=='inventory' else find(args.value,items)
    print(json.dumps(out,indent=2,ensure_ascii=True))

def memory():
    lines=['# Football sound finder | Listening notebook','',
           'All 14 recordings. The descriptions below come from the cached listening pass. Timing and level measurements describe mixed audio. No audio files were extracted for reuse. The suggested treatments are original editorial choices, not track identifications.',
           '', 'Read the picture first. Identify the action, who hears it and what the audience should notice. Choose a single foreground event. If it already conveys the change, omit the score. Keep ambience only when it places the listener. A quiet bed and a full mute are separate choices.',
           '', 'Quiet intervals below are measured stretches of at least 0.30 s inside the action. Exclude capture lead-ins, end fades and replays. Reference seconds are never production offsets.',
           '', '| Intent | Recording | Listen near (s) | Story pressure |','|---|---|---|---|']
    for key,r in CHOICES.items():
        lines.append(f"| [{key}](#{key}) | {r['study']} | {r['inspect_seconds']} | {r['when']} |")
    preferences=guide.D/'sound-design/PREFERENCES.md'
    if preferences.exists():
        lines.extend(['',preferences.read_text(encoding='utf8').strip()])
    for key in CHOICES:
        x=recommend(key)
        k=x['study']
        length=guide.get('comedy-timing/profiles')[k]['beats'][-1]['start']
        gaps=[f'{a:g}–{b:g}' for a,b in x['measured_quiet'] if a>0 and b<length and b-a>=.299]
        lines.extend(['','## '+key,'',f"[{k} · {x['story']}](../storytelling/STORIES.md#{k.lower()}) · [Level and onset data](../videos/{k}/sound.csv) · [Original review](../videos/{k}/review.md)",'',
                      '**Heard, approximate seconds**  '+x['heard']+'.','',
                      '**Interior quiet candidates**  '+(', '.join(gaps)+' s' if gaps else 'None retained by the duration and tail filter.'),'',
                      '**Effect choice**  '+x['effects']+' Search terms include '+', '.join(x['suggestions'])+'.','',
                      '**Music decision**  '+x['music']])
    return '\n'.join(lines)+'\n'

if __name__=='__main__':main()
