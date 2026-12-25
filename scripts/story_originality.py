"""Offline editorial comparisons. Scores measure shared words, never popularity or creative merit."""
from datetime import datetime
import json,re
import reference_guide as guide

def template():
    return dict(signature=['','','',''],closest_reference='',technique='',different_cause='',different_ending='',prior_comparison='',interest_url='',interest_evidence='',expires='')

def words(text):
    return set(re.findall(r'[^\W_]+',str(text).casefold()))-set('a an the in of to at on is by from over with into and or for his her their he she it they while as one'.split())

def signature(s):
    sig=s.get('originality',{}).get('signature')
    if sig:return sig
    return [s.get('premise') or s.get('hook'),s.get('mechanism') or s.get('storyline'),s.get('turn') or s.get('escalation'),s.get('silent_payoff') or s.get('payoff')]

def compare(a,b):
    def overlap(x,y):
        x,y=words(x),words(y)
        return len(x&y)/max(1,len(x|y))
    scores=[overlap(x,y) for x,y in zip(a,b)]
    return dict(overlap=round(sum(scores)/4,3),parts=[round(n,3) for n in scores],
                repeat=sum(n>=.8 for n in scores)>=3 or (scores[1]>=.8 and max(scores[2:])>=.8))

def report(batch,root):
    refs={k:r['signature'] for k,r in guide.get('storytelling/lessons').items()}
    archive=guide.get('storytelling/studio_history')
    old={}
    for path in sorted((root/'stories/batches').glob('*.json')):
        if path.stem==batch['id']:continue
        data=json.loads(path.read_text('utf-8-sig'))
        if data.get('status')=='draft':continue
        for i,s in enumerate(data['stories'],1):
            summary=signature(s)
            if not s.get('originality'):summary=archive.get(s['title'],summary)
            old[f"{path.stem}/{i} {s['title']}"]=summary
    episodes={p.parent.name:p.read_text('utf-8-sig') for p in sorted((root/'episodes').glob('*/story.md'))}
    result=[]
    for i,s in enumerate(batch['stories']):
        current=signature(s)
        def hits(bank):
            return sorted([dict(source=k,signature=v,**compare(current,v)) for k,v in bank.items()],key=lambda x:-x['overlap'])
        peers={str(j+1):signature(other) for j,other in enumerate(batch['stories']) if i!=j}
        terms=words(' '.join(map(str,current)))
        result.append(dict(title=s['title'],signature=current,references=hits(refs),history=hits(old),peers=hits(peers),
            episodes={k:sorted(terms&words(v)) for k,v in episodes.items()}))
    return dict(note='Check the actions and final images manually, including low-overlap paraphrases. Episode terms are leads only.',rows=result)

def validate(batch,report,now):
    def require(ok,why):
        if not ok:raise SystemExit(why)
    def date(value):
        try:return datetime.fromisoformat(value)
        except (TypeError,ValueError):raise SystemExit('Use ISO timestamps for discovery and expiry')
    d=batch['discovery']
    when=date(d.get('searched_at'))
    require(when.tzinfo and 0<=(now-when).total_seconds()<=86400,'Refresh the live topic search within 24 hours of review')
    require(isinstance(d.get('queries'),list) and any(str(q).strip() for q in d['queries']),'Record actual live queries')
    for s,row in zip(batch['stories'],report['rows']):
        info=s.get('originality',{})
        sig=info.get('signature')
        require(isinstance(sig,list) and len(sig)==4 and all(isinstance(v,str) and words(v) for v in sig),'Need four actor-neutral phrases')
        require(all(isinstance(info.get(k),str) and info[k].strip() for k in template() if k!='signature'),'Fill originality and interest evidence')
        require(info['closest_reference'] in {v['source'] for v in row['references']},'Identify nearest study')
        require(info['interest_url'].startswith('https://'),'Record attention source URL')
        expiry=date(info['expires'])
        require(expiry.tzinfo and expiry>now,'Refresh expired angle or replace it')
        for group in ('references','history','peers'):
            for hit in row[group]:
                require(not hit['repeat'],f"Repeated mechanism and outcome in {s['title']} against {hit['source']}. Rework the causal exchange.")
