"""One-time historical inventory. Never migrate older approvals to V3."""
from character_vault import Store,read,save,ROOT,guide,norm,new_person,LEGACY,need,digest
from pathlib import Path
def migrate():
    s=Store()
    need(not s.path.exists(),'already initialized, use dashboard to rebuild views')
    old=read(s.base/'asset_manifest.json')
    episodes={f.parent.name:f.read_text(encoding='utf8') for f in (ROOT/'episodes').glob('*/asset_manifest.json')}
    for c in old['characters']:
        key=c['id']
        i=read(s.base/key/'identity.json')
        name=i['character_name']
        p=s.find(name)
        if not p:
            p=new_person(name,fictional=key in ('angel_race_01','christmas_caller','christmas_reporter','nico_flint','santa_claus'))
            s.people.append(p)
            if not p['fictional']:
                data=guide.character(name)
                p['studies']=data['studies']
                p['meme_ids']=[x['id'] for x in data['documented']]
                p['missing']=['Confirm period and intended use','V3 visual approval']
            if key.startswith('cristiano'):p['aliases'].append('Ronaldo')
        p['aliases']=sorted(set(p['aliases']+[key]+i.get('aliases',[])))
        p['design'][key]={k:i[k] for k in ['appearance_period','face_characteristics','proportions','rig','reference','review_scope','license'] if k in i}
        p['history'].append(dict(version=key,status=LEGACY,original_status=c.get('status'),identity=c.get('identity') or f'assets/characters/{key}/identity.json',period=i.get('appearance_period')))
        for ep,content in episodes.items():
            if f'assets/characters/{key}/' in content and ep not in p['episodes']:p['episodes'].append(ep)
        files={f['path']:f['sha256'] for f in c['files']}
        for f in (s.base/key).rglob('*'):
            if f.is_file() and f.suffix.lower() in ('.json','.png','.jpg') and f.name not in ('identity.json','asset_manifest.json','character_profile.json'):
                files.setdefault(s.rel(f),digest(f))
        for path,h in files.items():
            file=Path(path)
            kind='animation' if file.suffix=='.json' else 'master' if path==i.get('master') else 'contact_sheet' if 'contact' in path else 'expression' if 'expression' in path or 'aligned-sprites' in path else 'pose' if 'poses/' in path else 'body'
            p['assets'].append(dict(id=key+'_'+str(len(p['assets'])),version=key,kind=kind,path=path,sha256=h,label=file.stem,status=LEGACY,author=c.get('author'),license=c.get('license'),provenance=c.get('source'),period=i.get('appearance_period')))
        ref=i.get('reference')
        if isinstance(ref,dict) and ref.get('file') and (ROOT/ref['file']).exists():
            p['sources'].append(dict(path=ref['file'],sha256=ref['sha256'],authorization='study',provenance=ref['origin'],period=ref['season'],user_supplied=False))
        if key in ('danny_welbeck','joao_pedro','bruno_fernandes'):
            for f in (s.base/'incoming').glob(key+'*.png'):
                p['sources'].append(dict(path=s.rel(f),sha256=digest(f),authorization='study' if key=='bruno_fernandes' else 'animation',user_supplied=True,period='2026-27' if key!='bruno_fernandes' else '2026',provenance=i['license'],evidence=s.rel(s.base/key/'identity.json')))
    for f in (ROOT/'research/characters').glob('*/*.json'):
        data=read(f)
        if not isinstance(data,dict) or not data.get('name'):continue
        p=s.find(data['name'])
        if not p:continue
        p['legacy_research'].append(s.rel(f))
        for k in ('nationality','role'):
            p[k]=data.get(k) or p[k]
        if data.get('club'):p['clubs'].append(data['club'])
        refs=[dict(url=r['url'],published=r.get('published') or 'undated',context=r.get('rights') or 'prior study') for r in data.get('references',[]) if r.get('url')]
        for k,v in [('identity',data.get('name')),('anatomy',data.get('features')),('kit',data.get('kit'))]:
            if not refs or not v:continue
            p['research'].setdefault(k,[]).append(dict(finding=v,sources=refs,period=data['period'],checked=data['research_date'],confidence='medium' if k=='identity' else 'low',club=data.get('club')))
    save(s.path,s.db)
    print(s.publish())
if __name__=='__main__':migrate()
