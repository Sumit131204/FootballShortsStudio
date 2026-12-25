"""Live collector for a direct screenplay selection with a supplied source archive.
Scope limited to a private 540 x 960 review. No numbered, public, or final receipt.
"""
import hashlib,zipfile
from story_assets import verify_handoff,inspect,read,save,workspace,require,digest,lib
from direction import solve

def collect(e):
    c=e/'phase_c'
    save(e/'asset_readiness.json',dict(ready=False,scope='direct private preview',issues=['Verification incomplete']))
    verify_handoff(e,'B')
    hand=read(e/'handoff.json')
    spec=read(e/'collection.json')
    require(hand['selection']==spec['selection']=='User approved screenplay directly' and hand.get('art_decision') and hand['next_phase']=='C','Verify direct selection and approval')
    require(spec['resolution']==[540,960] and spec['scope']=='private preview' and not spec.get('batch'),'Direct preview only')
    for k,h in spec['reviewed'].items():
        require(digest(workspace(k))==h,'Refresh coverage review '+k)
    source=c/'user_sources.zip'
    require(spec['upload_sha256']==digest(source) and spec['upload_name'],'Verify actual attachment')
    with zipfile.ZipFile(source) as z:
        available={hashlib.sha256(z.read(f)).hexdigest():f.filename for f in z.infolist()}
    inventory=read(e/'phase_b/candidates.json')['files']
    registry={i['path']:i['sha256'] for a in read(lib.INDEX)['characters'] for i in a['files']}
    bound=read(c/'bindings.json')
    require(set(bound.values())<=set(inventory),'Unknown artwork')
    shots=read(e/'storyboard.json')['scenes']
    plan=read(c/'picture.json')
    require(plan['frames']==1200 and plan['fps']==30 and len(shots)==len(plan['camera']),'Wrong timeline')
    frames,report=solve(plan)
    uses={}
    for s,cam in zip(shots,plan['camera']):
        a,b=s['start_frame'],s['end_frame_exclusive']
        require([a,b]==[cam['start'],cam['end']],'Camera cut')
        for t in plan['tracks']:
            if a<t['end'] and b>t['start']:
                for _,key in t.get('frame_events',[]):uses.setdefault(bound[key],set()).add(s['scene_id'])
        for f in range(a,b):
            shown=[bound[t['frame_events'][0][1]] for t in plan['tracks'] if 'frame_events' in t and frames[t['id']][f][4]]
            require(sum('/backgrounds/' in k for k in shown)==1 and any('/poses/' in k or '/race_phone.' in k or '/race_hat.' in k or '/race_six.' in k for k in shown),'Empty subject '+str(f))
    rows=[]
    for path,item in inventory.items():
        q=workspace(path)
        meta=inspect(q,'graphic',0,None)
        ref=workspace(item['source'])
        original=available.get(digest(ref))
        if '/characters/' in path:
            require(registry.get(path)==digest(q) and meta['alpha'][0]==0 and original,'Check supplied source and roster '+path)
        if '/backgrounds/' in path:
            w,h=meta['size']
            require(w>=540 and h>=960,'Plate resolution')
        require(original or ref.name=='LICENSES.md','Missing source')
        rows.append(dict(path=path,sha256=digest(q),source=item['source'],upload_member=original,
            scenes=sorted(uses.get(path,[])),metadata=meta,rights='phase_b/README.md' if original else item['source']))
    audio=read(c/'mix_sources.json')
    from audio_rights import USER,allowed
    for k,item in audio.items():
        if item['path'].startswith('assets/audio/incoming/'):
            record=item.get('authorization',{})
            require(record in read(e/'audio/user_rights.json') and allowed(record,e.name,workspace(item['path']))
                    and item['license']==record['status'],'Verify permission and episode for '+k)
        require(item['license'] and digest(workspace(item['path']))==item['sha256'],'Recheck audio '+k)
    for hit in read(e/'audio/audio_plan.json')['cues']:
        require(audio[hit['id']]['path']==hit['path'] and hit.get('attack_ms',0)<1000/30,'Audio binding')
    require(digest(e/'audio/final_mix.m4a')==read(c/'validation.json')['final_mix.m4a']['sha256'],'Mix changed')
    inspect(e/'audio/final_mix.m4a','audio',40,None)
    for file in ('pilot/shot.mp4','sample/test.mp4'):
        inspect(c/file,'interaction',1,None)
    require(spec['reviewer'] and spec['contact_review'] and spec['rights_review'] and len(report['max_anchor_error_px'])>=7,'Inspect contacts')
    result=dict(ready=True,status='PASS',dry_run=False,scope=spec['scope'],resolution=spec['resolution'],final_authorized=False,
                selection=spec['selection'],upload=digest(source),review_hash=digest(e/'collection.json'),assets=len(rows),used=len(uses),audio_sources=len(audio))
    save(e/'asset_manifest.json',dict(receipt=result,assets=rows,audio=audio,coverage=report))
    save(e/'asset_readiness.json',result)
    return result

