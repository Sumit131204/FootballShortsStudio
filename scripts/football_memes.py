"""Local evidence cache and pre-screenplay research queue. No network credentials."""
from pathlib import Path
from datetime import date
import json,sys,unicodedata,re
from urllib.parse import urlsplit
DB=Path(__file__).resolve().parents[1]/'research/football-memes'
def norm(s):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c)).split())
def validate(r):
    for f in 'id origin context application confidence relevance event verified classification'.split():
        if not isinstance(r.get(f),str) or not r[f].strip(): raise ValueError(f)
    if not re.fullmatch('[a-z0-9-]+',r['id']): raise ValueError('id')
    for f in ['subjects','tags','sources']:
        if not isinstance(r.get(f),list) or not r[f]: raise ValueError(f)
    if any(not isinstance(s,str) or not norm(s) for s in r['subjects']+r['tags']): raise ValueError('empty label')
    if r['classification'] not in ['fact','meme','parody','uncertain','no-match']: raise ValueError('classification')
    if date.fromisoformat(r['verified'])>date.today(): raise ValueError('future verification')
    for s in r['sources']:
        u=urlsplit(s['url'])
        if u.scheme!='https' or not u.hostname or not s['published'].strip(): raise ValueError('source')
    return r
def records(folder=DB):
    rows=[validate(r) for p in sorted(folder.glob('*.json')) for r in json.loads(p.read_text(encoding='utf-8-sig'))]
    if len({r['id'] for r in rows})!=len(rows): raise ValueError('duplicate id')
    return rows
def lookup(names,rows):
    out={}
    for name in names:
        hits=[r for r in rows if norm(name) in map(norm,r['subjects']) and
              (date.today()-date.fromisoformat(r['verified'])).days <= (7 if 'recent' in r['tags'] else 180)
              and r['classification'] not in ('uncertain','parody')]
        out[name]=[r['id'] for r in hits] or {'research':[name+' football interview celebration reaction origin', name+' football fan joke meme context date',*[name+' football '+w for w in ('last 24 hours','last 7 days','last 30 days','historical rivalry','evergreen gesture')]]}
    return out
def gate(story,rows=None):
    names=story.get('meme_subjects')
    if not isinstance(names,list) or not names or any(not isinstance(s,str) or not norm(s) for s in names) or not set(story['leads'])<=set(names):
        raise ValueError('List leads and supporting personalities in meme_subjects')
    rows=records() if rows is None else rows
    ids=story.get('meme_ids',[])
    if not isinstance(ids,list) or not set(ids)<={r['id'] for r in rows}: raise ValueError('unknown evidence')
    plan=lookup(names,rows)
    for n,hits in plan.items():
        if not isinstance(hits,list) or not set(ids).intersection(hits):
            raise ValueError(f'football-meme-intelligence required for {n}: {hits}')
    for f in ('meme_decision','visible_cause','hold_reason','silent_payoff'):
        if not isinstance(story.get(f),str) or not story[f].strip(): raise ValueError('missing '+f)
    return plan
if __name__=='__main__':
    if sys.argv[1:2]==['add']:
        r=validate(json.loads(Path(sys.argv[2]).read_text(encoding='utf-8-sig')))
        if r['id'] in {x['id'] for x in records()}: raise ValueError('use new dated ID')
        with (DB/(r['id']+'.json')).open('x',encoding='utf8') as f: json.dump([r],f,ensure_ascii=False,indent=2)
    else:
        rows=records()
        result=lookup(sys.argv[1:],rows)
        print(json.dumps(result or {'validated':len(rows)},ensure_ascii=True,indent=2))
        sys.exit(2 if any(isinstance(x,dict) for x in result.values()) else 0)
