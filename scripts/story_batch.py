"""Local editorial records. No asset or production calls."""
import reference_guide
import story_originality
import football_memes
import unicodedata
import json, sys, uuid, re
from datetime import datetime
from pathlib import Path

root = Path(__file__).resolve().parents[1]
base = root / 'stories'
history = base/'history.json'
CAPS = dict(concept=20, hook=15, identity=15, impact=15, animation=15, cinema=10, world=5, sound=5)
SCRIPT = {k: CAPS[k] for k in ("concept","hook","impact")}
labels = ['Relevance','Hook','Impact','Clarity and payoff','Believability','Originality','Visuals','Feasibility']
caps = [20,15,15,15,10,10,10,5]
fields = 'title category incident relevance cast hook storyline scenes fiction exaggeration payoff realism seconds requirements difficulty images reuse score reasons youtube appeal'.split()
pitch_labels = ['Opening hook','Comedy or emotional impact','Football relevance and freshness','Payoff and rewatch','Personalities and interaction','Visual storytelling','Originality','Production feasibility']
pitch_caps = [20,20,15,15,10,10,5,5]

def exclusions():
    blocked = read(base/'unavailable_characters.json')
    registry = read(root/'assets/characters/character_registry.json')
    people = {p['id']: p for p in registry['people']}
    return {key: sorted({key, row['name'], *row['aliases'],
                         *people.get(key, {}).get('aliases', [])})
            for key, row in blocked.items()}

def words(value):
    text = unicodedata.normalize('NFKD', str(value).casefold())
    return ' '.join(re.findall(r'[^\W_]+', ''.join(c for c in text if not unicodedata.combining(c))))

def check_availability(stories, events):
    blocked = exclusions()
    for story in stories:
        event = events.get(story.get('incident'), {})
        # Ignore historical comparisons, URLs and research-only metadata.
        values = [story.get(k) for k in (
            'title','leads','cast','meme_subjects','hook','storyline','scenes','premise',
            'motivation','interaction','escalation','turn','mute','punchline','payoff',
            'fiction','exaggeration','requirements','visible_cause','youtube','relevance')]
        values.extend(event.get(k) for k in ('players','managers','facts','angle','quotes'))
        lines = [' ' + words(v) + ' ' for v in values if v]
        for key, names in blocked.items():
            for name in names:
                token = words(name)
                if token and any(' ' + token + ' ' in line for line in lines):
                    raise SystemExit(f"Unavailable character {name} ({key}) in {story.get('title')}. Choose an independent story.")

def validate_cast(stories, events):
    real = exchanges = fans = 0
    for s in stories:
        e = events[s['incident']]
        names = s.get('leads')
        fan = s.get('fan_led')
        check(type(fan) is bool and isinstance(names,list) and bool(names)!=fan and
              len(set(names))==len(names) and set(names)<=set(e['players']) and
              all(n.strip() for n in names), 'Check verified central cast')
        real += bool(names)
        fans += fan
        exchanges += len(names)>=2 and bool(s.get('interaction','').strip())
        check(e.get('evidence','').strip() and e.get('checked') and
              datetime.fromisoformat(e['checked']).date()>=datetime.fromisoformat(e['date']).date(), 'Recheck source content')
        check(s.get('punchline','').strip() and s.get('blockers','').strip(), 'Missing ending or blockers')
        check(25<=s['seconds']<=40 or s.get('duration_reason','').strip(), 'Explain duration')
    check(real>=4 and exchanges>=3 and fans<=1,'Need four real-led stories and three exchanges, maximum one fan story')

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    tmp.replace(p)
def check(ok,msg):
    if not ok: raise SystemExit(msg)
TREND_FIELDS = 'freshness interest recognition memes emotion comedy visual competition opportunity feasibility estimate evidence window'.split()
STAGES = 'breaking growing established saturated declining evergreen unknown'.split()


def trends(events):
    return {k:dict(stage='', **dict.fromkeys(TREND_FIELDS,'')) for k in events}


def check_trends(events, rows):
    check(set(events)==set(rows),'Cover each incident in the opportunity file')
    for k,row in rows.items():
        check(row.get('stage') in STAGES and all(isinstance(row.get(f),str) and row[f].strip()
              for f in TREND_FIELDS),'Missing trend evidence for '+k)


def learning_input(folder):
    memory=folder/"analytics/creative_learning.json"
    if not memory.is_file():
        return {}
    data=read(memory)
    return dict(updated=data["updated"],experiments=data["recommendations"][:5],
                evidence=[row for row in data["patterns"] if row["confidence"]=="exploratory"][:5])

def run(action, key='', number=''):
    now=datetime.now().astimezone()
    if action=='start':
        key=now.strftime('%Y%m%d-%H%M%S-')+uuid.uuid4().hex[:6]
    check(re.fullmatch(r'\d{8}-\d{6}-[a-f0-9]{6}',key),'Invalid batch ID')
    p=base/'batches'/(key+'.json')
    q=root/'research/football-events'/(key+'.json')
    if action=='start':
        save(q,dict(date=now.isoformat(),window='',sources={'S1':dict(title='',url='',published='')},events={'E1':dict(date='',competition='',players=[],clubs=[],facts='',unverified=[],quotes=[],angle='',relevance='',sources=[],checked='',evidence='',verified=False)}))
        save(p,dict(id=key,direction=3,rubric=3,status='draft',learning=learning_input(root),reference_methods=reference_guide.story(),stories=[dict.fromkeys(fields,'') | dict(mechanism='',meme_subjects=[],meme_ids=[],meme_decision='',visible_cause='',hold_reason='',silent_payoff='',premise='',motivation='',escalation='',turn='',mute='',feasibility=None,leads=[],fan_led=False,interaction='',punchline='',blockers='',duration_reason='')],recommendations=dict(overall='',comedy='',emotional='',easiest='')))
        draft=read(p)
        draft['excluded_at_start']=exclusions()
        draft['discovery']=dict(searched_at='',queries=[])
        draft['stories'][0]['originality']=story_originality.template()
        save(p,draft)
        print(key)
        return
    b,r=read(p),read(q)
    if action in ('eligibility', 'review'):
        check_availability(b['stories'], r['events'])
        if action == 'eligibility':
            print('No unavailable character names detected. Check indirect dependencies manually.')
            return
    if action=='compare' or (action=='review' and 'discovery' in b):
        comparison=story_originality.report(b,root)
        output=base/'comparisons'/(key+'.json')
        save(output,comparison)
        if action=='compare':
            print(output)
            return
        story_originality.validate(b,comparison,now)
    opportunities=root/'research/competitors'/(key+'-opportunities.json')
    if action=='memes':
        names=[]
        for event in r['events'].values():
            for group in ('players','clubs','managers','supporters','rivalries'):
                names.extend(event.get(group,[]))
        for story in b['stories']:
            names.extend(story.get('meme_subjects',[]))
            names.extend(story.get('leads',[]))
        check(names,'Populate incident participants first')
        result=football_memes.lookup(dict.fromkeys(names),football_memes.records())
        print(json.dumps(result,ensure_ascii=True,indent=2))
        if any(isinstance(x,dict) for x in result.values()):
            raise SystemExit(2)
        return
    if action=='trends':
        existing=read(opportunities) if opportunities.exists() else {}
        save(opportunities,{**trends(r['events']),**existing})
        return
    if action=='review':
        opps=read(opportunities)
        check_trends(r['events'],opps)
    h=read(history) if history.exists() else dict(batches={},preferences=[])
    stories=b['stories']
    check(b['id']==key and len(stories)==5 and len({s['title'] for s in stories})==5 and len({s['incident'] for s in stories})==5,'Need five distinct stories')
    v2=b.get('rubric')==3
    modern=v2 or b.get('rubric',1)==2
    if modern:
        validate_cast(stories,r['events'])
    limits,names,impact=(pitch_caps,pitch_labels,1) if modern else (caps,labels,2)
    if v2 and 'reference_methods' in b:
        methods=[str(row.get('mechanism','')).casefold().strip() for row in stories]
        check(all(methods) and len(set(methods))==5,'Explain five distinct causal mechanisms')
    if v2:
        limits,names,impact=list(SCRIPT.values()),list(SCRIPT),2
    lines=['# '+key,r['window'],b.get('notes','')]
    rows=[f'|#|Title|Category|Event|Age|Impact /{limits[impact]}|Realism|Score|Difficulty|Images|Reuse|','|---'*11+'|']
    prev=101
    for i,s in enumerate(stories,1):
        check(all(s.get(f) for f in fields),f'Missing fields in {i}')
        if b.get('direction')==3:
            football_memes.gate(s)
            lines.append('Evidence '+', '.join(s['meme_ids'])+' â€” '+s['meme_decision'])
        e=r['events'][s['incident']]
        check(e['verified'] is True and e['facts'] and e['sources'],'Unverified event')
        refs=[]
        for k in e['sources']:
            a=r['sources'][k]
            check(a['url'].startswith('https://') and a['published'] and a['title'],'Source gap')
            refs.append("[{title}]({url}) ({published})".format(**a))
        age=(datetime.fromisoformat(r['date']).date()-datetime.fromisoformat(e['date']).date()).days
        pts=s['score']
        total=sum(pts)
        if v2:
            check(age<=30 and all(isinstance(s.get(k),str) and s[k].strip() for k in
                  ('premise','motivation','escalation','turn','mute','interaction')), 'Check recency and fictional arc')
            check(type(s.get('feasibility')) is int and 0<=s['feasibility']<=5,'Feasibility 0-5')
            check(all(type(v) is int for v in pts),'Use whole points')
        check(age>=0 and len(pts)==len(s['reasons'])==len(limits) and all(s['reasons']) and all(0<=v<=c for v,c in zip(pts,limits)) and total<=prev,'Check dates, score or rank')
        prev=total
        t=0
        for end,beat in s['scenes']:
            check(t<end and beat,'Invalid scene')
            t=end
        check(t==s['seconds'] and s['difficulty'] in ['Low','Medium','High'] and str(s['realism'])[0] in '12345','Check duration or ratings')
        lines.extend([f"## {i}. {s['title']} Â· {s['category']}",e['date']+' Â· '+e['facts'],' Â· '.join(refs)])
        if v2:
            lines.extend(f"**{k.title()}** {s[k]}" for k in ('premise','motivation','interaction','escalation','turn','mute'))
            lines.append(f"Production feasibility {s['feasibility']}/5 (separate)")
        if action=='review':
            op=opps[s['incident']]
            if 'discovery' in b:
                info=s['originality']
                check(info['interest_url']!=r['sources'][e['sources'][0]]['url'],'Use a separate attention source')
                lines.append(f"**Why now** {info['interest_evidence']} [Attention source]({info['interest_url']}) · Revisit by {info['expires']}")
                lines.append(f"**Originality** {info['closest_reference']} · {info['technique']} · {info['different_cause']} · {info['different_ending']} · {info['prior_comparison']}")
            lines.append(f"**Timing** {op['stage']} | {op['evidence']} | {op['estimate']} | {op['window']}")
        for f in fields[3:]:
            if modern and f=='realism':
                for extra in ('punchline','blockers','duration_reason'):
                    if s.get(extra):
                        lines.append('**'+extra.replace('_',' ').title()+'** '+s[extra])
            if f=='scenes':
                t=0
                for end,beat in s[f]:
                    lines.append(f'**{t}â€“{end}s** {beat}')
                    t=end
            elif f=='score':
                lines.append(f'**Written pitch {total}/50**' if v2 else f'**Creative opportunity {total}/100**')
                lines.extend(f'- {n} {v}/{c} â€” {why}' for n,v,c,why in zip(names,pts,limits,s['reasons']))
            elif f!='reasons':
                lines.append('**'+f.title()+'**  '+str(s[f]))
        rows.append(f"|{i}|{s['title']}|{s['category']}|{e['facts']}|{age}d|{pts[impact]}|{s['realism']}|{total}|{s['difficulty']}|{s['images']}|{s['reuse']}|")
    check(all(b['recommendations'].get(k) for k in ('overall','comedy','emotional','easiest')),'Recommendations missing')
    if action=='review':
        check(b['status'] in ('draft','pending'),'Already decided')
        lines+=['## Comparison','\n'.join(rows)]+['**'+k.title()+'** '+v for k,v in b['recommendations'].items()]+['Which story would you like to produce? Select Story 1, 2, 3, 4 or 5.']
        p.with_suffix('.md').write_text('\n\n'.join(lines)+'\n',encoding='utf8')
        b['status']='pending'
        h['batches'][key]=[dict(title=s['title'],category=s['category'],status='proposed') for s in stories]
    elif action=='select':
        check(b['status']=='pending' and number in list('12345'),'Need a pending batch and choice 1â€“5')
        n=int(number)
        check_availability([stories[n-1]], r['events'])
        entries=h['batches'][key]
        check([a['title'] for a in entries]==[s['title'] for s in stories],'Review changes first')
        for j,a in enumerate(entries,1):
            a['status']='selected' if j==n else 'rejected'
        b.update(status='selected',choice=n)
        save(base/'selected'/(key+'.json'),dict(batch=key,choice=n,when=now.isoformat(),concept=stories[n-1]))
        h['preferences'].append(dict(batch=key,selected=n,category=stories[n-1]['category']))
    else: raise SystemExit('Use start, memes ID, trends ID, compare ID, review ID or select ID N')
    save(history,h)
    save(p,b)
    print(key,b['status'])
if __name__=='__main__':
    run(*sys.argv[1:])
