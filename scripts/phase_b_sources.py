"""Archive verified Phase B drawings without granting approval or assuming upload."""
from pathlib import Path
import hashlib, json, re, zipfile
from PIL import Image

def prepare(folder):
    root=folder.parents[1]
    def load(p):return json.loads(p.read_text(encoding='utf8'))
    pack=load(folder/'phase_b/candidates.json')
    hand=load(folder/'handoff.json')
    plan=load(folder/'asset_plan.json')
    masters={c['master'] for s in plan['scenes'] for c in s['characters'] if c.get('fictional') is False}
    if not masters:return {'required':False,'reason':'No named real cast flagged in plan'}
    name=hand.get('source_package',folder.name.replace('-','_')+'_phase_b_source_artwork.zip')
    if not re.fullmatch(r'[a-z0-9_-]+\.zip',name):raise ValueError('Unsafe package name')
    entries={}
    def add(p):
        p=p.resolve()
        key=p.relative_to(root.resolve()).as_posix()
        if p.suffix.lower() not in ('.json','.png','.md'):raise ValueError(key)
        entries[key]=hashlib.sha256(p.read_bytes()).hexdigest()
        return key
    cast={}
    for m in sorted(masters):
        if m not in pack['files']:raise ValueError(m)
        d=(root/m).parent.parent
        for file in ('identity.json','expressions.json','poses.json'):
            if (d/file).is_file():add(d/file)
        cast[d.name]=dict(local_master=m,registry_status=load(d/'identity.json')['status'],
                          production_approval=hand.get('art_decision','unrecorded'),upload='requires separate attachment verification')
        if (folder/'phase_b'/(d.name+'.png')).is_file():add(folder/'phase_b'/(d.name+'.png'))
    for f,item in pack['files'].items():
        key=add(root/f)
        if entries[key]!=item['sha256']:raise ValueError('Source changed '+key)
        with Image.open(root/f) as im:
            im.load()
            if '/poses/' in key and ('A' not in im.getbands() or im.getchannel('A').getextrema()[0]!=0 or im.getchannel('A').getextrema()[1]<240):
                raise ValueError('Check pose alpha '+key)
    for f in ('phase_b/candidates.json','phase_b/anchors.json','phase_b/README.md','phase_b/characters.png',
              'phase_b/expressions.png','phase_b/objects.png','phase_b/backgrounds.png','phase_b/contacts.png',
              'asset_plan.json','emotional_acting_plan.json','storyboard.json','references/index.json','character_requirements.md'):
        if (folder/f).is_file():add(folder/f)
    meta=dict(provider='OpenAI assistant public-figure animation',required=True,local_files_verified=True,
              cast=cast,sha256=entries,scope='Selected artwork only. No authority to render or publish.')
    target=root/'exports'/name
    target.parent.mkdir(exist_ok=True)
    if target.exists():
        with zipfile.ZipFile(target) as z:
            if json.loads(z.read('SOURCE_INDEX.json'))!=meta:
                raise ValueError('Preserve previous archive and version source_package in handoff.json')
    else:
        with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
            for key in sorted(entries):z.write(root/key,key)
            z.writestr('SOURCE_INDEX.json',json.dumps(meta,ensure_ascii=False,indent=2))
    with zipfile.ZipFile(target) as z:
        if len(z.namelist())!=len(entries)+1 or any(hashlib.sha256(z.read(k)).hexdigest()!=v for k,v in entries.items()):
            raise ValueError('Archive verification failed')
    result=dict(required=True,file='exports/'+name,files=len(entries),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                provider=meta['provider'],cast=cast,render_authorized=False)
    evidence=hand.get('user_attachment')
    if evidence:
        archive=(folder/evidence['archive']).resolve()
        archive.relative_to(folder.resolve())
        if hashlib.sha256(archive.read_bytes()).hexdigest()!=evidence['sha256']:
            raise ValueError('Attachment changed')
        with zipfile.ZipFile(archive) as z:
            hashes={hashlib.sha256(z.read(i)).hexdigest() for i in z.infolist() if i.filename.lower().endswith('.png')}
        def matches(item):
            if item['sha256'] in hashes:
                return True
            sheet=(root/item['source']).resolve()
            sheet.relative_to(root.resolve())
            return hashlib.sha256(sheet.read_bytes()).hexdigest() in hashes
        for actor,record in result['cast'].items():
            art=[(k,i) for k,i in pack['files'].items() if '/'+actor+'/' in k]
            valid=all(matches(i) for _,i in art)
            if not art or not valid:raise ValueError('Incomplete uploaded sources for '+actor)
            record['upload']='verified against '+evidence['filename']
        result['attachment_sha256']=evidence['sha256']
    (folder/'phase_b/source_package.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    return result

