import sys,hashlib,json,shutil
from pathlib import Path
from PIL import Image
c=Path(__file__).resolve().parent
root=c.parents[2]
sys.path.insert(0,str(root/'scripts'))
import character_library as lib
from sprite_tracks import track
def rel(p):return p.relative_to(root).as_posix()
def save(p,obj):lib.save(p,obj)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
B=root/'backups'/'bill_pilot_before_character_intake'
B.mkdir(exist_ok=True)
for p in [lib.REGISTRY,lib.INDEX]:
 if not (B/p.name).exists():shutil.copy2(p,B/p.name)
refs=["https://chatgpt.com/s/i_6b2d317d1fc48191a6a1bfe5f2f02252","https://chatgpt.com/s/i_6b2d317f14d48191b749f39dc0b0b1bf"]
H=[[[45,'hope'],[53,'puzzled'],[72,'narrow'],[75,'blink'],[77,'narrow'],[79,'glare'],[96,'notice'],[110,'glare'],[124,'spark'],[135,'plot'],[243,'plot'],[264,'laugh']],[[45,'bite'],[49,'chew'],[56,'polite'],[64,'chew'],[77,'smug'],[96,'polite'],[110,'smug'],[198,'chew'],[205,'shock'],[216,'heavy'],[218,'squeeze'],[221,'heavy'],[228,'side'],[243,'side'],[254,'sheepish'],[278,'sheepish']]]
P=[[[0,'serve'],[18,'return'],[45,'steady'],[53,'tilt'],[96,'reach'],[111,'guard'],[141,'pass'],[156,None],[243,'grip'],[264,'lift']],[[0,None],[18,'pin'],[23,'carry'],[45,'eat'],[51,'offer'],[96,'rest'],[111,'point'],[141,None],[171,'trap'],[180,'tap'],[188,'pay'],[198,'rest'],[243,'lower'],[286,'salute']]]
contacts=[{'serve':{'thumb':[165,307],'plate':[300,320]},'return':{'thumb':[155,275],'plate':[295,273]},'pass':{'thumb':[123,262],'folder':[285,280]}},{'pin':{'wrist':[204,136],'tines':[141,377]},'carry':{'wrist':[303,122],'tines':[146,317]},'trap':{'reader':[538,366],'brace':[138,444],'card':[749,471]},'tap':{'reader':[538,366],'brace':[138,444],'card':[589,545]},'pay':{'reader':[538,366],'brace':[138,444],'card':[589,545]}}]
result={}
for i,name in enumerate(['Florian Wirtz','Cody Gakpo']):
 uid=name.lower().replace(' ','_')+'_cafe_2026';d=lib.LIB/uid
 master=d/'master/front.png'
 heads={p.stem:rel(p) for p in (d/'aligned-sprites').glob('*.png')}
 poses={p.stem:rel(p) for p in (d/'poses').glob('*.png')}
 anchors=lib.read(d/'rig/anchors.json')
 assert set(heads)==set(v for _,v in H[i])
 assert set(poses)==set(v for _,v in P[i] if v)
 assert len(heads)==9 and len(anchors)==6
 for group in [heads,{k:v for k,v in poses.items() if k in anchors}]:
  rules=[];tags=track([[ix,n] for ix,n in enumerate(sorted(group))],group,len(group),30,rules,'')
  assert tags.count('<img')==len(group)
 for n in poses:
  with Image.open(root/poses[n]) as im:assert im.mode=='RGBA' and im.getextrema()[3][0]==0
 source=c/(['wirtz','gakpo'][i]+'.jpg')
 rig=dict(stage=[600,760],head_canvas=[344,366],neck=[300,365],head_origin=[122,90] if not i else [129,93],overrides={} if not i else {'eat':dict(head_origin=[103,93],front=rel(c/'fork_tip.png'),xy=[178,356])},origin='Native pixels from upper left, active arm shoulder elbow wrist, whole drawings for grip changes.',body=anchors,overhead=contacts[i],depth=['room and chairs','seated body','table foreground','drawn arm and held prop contact','whole head','bite tip if eating','near salt'])
 seq=dict(fps=30,clock='absolute, hidden keys do not carry across cuts',head=H[i],pose=P[i],head_windows=[[45,141],[243,300]] if not i else [[45,141],[198,300]],notes='Static key schedule only. Cut to T hands outside head windows. Drawn contact poses include objects. Suppress duplicates. Use complete drawings for changes of elbow bend.')
 save(d/'rig/pilot.json',seq)
 spec=dict(character_id=uid,character_name=name,aliases=[name.split()[1]],design_standard='reference-first',recording_frames=['A11','B9'],status='approved',review_scope='Internal still-art review for the selected cafe pilot. No motion or release approval.',master=rel(master),appearance_period='December 2026',face_characteristics=['Uneven brown fringe, high ear silhouette, tapered jaw, thin moustache, broken chin tufts, long angular nose.','Close curled top, square fade, high forehead, strong brow, rounded nose, dark angular beard.'][i],outfit=['Claret zipped track top with cream stripes','Teal overshirt with ochre pocket trim and white undershirt'][i],generation_prompt=lib.read(root/'research/characters'/uid.replace('_cafe_2026','')/'2026-12.json')['description']+' '+(out_text:=(c.parent/'phase_b/characters.md').read_text(encoding='utf8').split('## Drawing prompts')[-1]),author='FootballShortsStudio using OpenAI imagegen',generation_method='Shared UEFA portrait as likeness guide, original drawn heads, seated contact sheets and transparent sprite packing',license='Original generated artwork under applicable account terms. Portrait reference excluded from reuse. No release clearance.',reference=dict(link=refs[i],file=rel(source),sha256=sha(source),season=['2025/26','2026/27'][i],origin='UEFA via user-selected ChatGPT shared image. Research and likeness only.'),expression_library=heads,pose_library=poses,sequences={'pilot':rel(d/'rig/pilot.json')},rig=rig)
 lib.register(spec)
 item=lib.lookup(name)[0]
 assert item['character_id']==uid
 result[uid]=dict(identity=rel(d/'identity.json'),master=rel(master),heads=len(heads),seated=len(anchors),overhead=len(contacts[i]),master_sha256=sha(master),verified_sprite_loader=True)
save(c/'pilot_registry.json',result)
print(result)
