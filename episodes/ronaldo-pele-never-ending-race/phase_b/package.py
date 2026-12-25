import json,hashlib,subprocess,shutil
from pathlib import Path
from PIL import Image
import numpy as np
B=Path(__file__).parent.relative_to(Path.cwd());E=B.parent
def dump(p,d):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def read(p):return json.loads(p.read_text(encoding='utf8'))
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
roster={'R':'ronaldo_race_2026','P':'pele_race_1970','G':'angel_race_01'}
cast={k:Path('assets/characters')/v for k,v in roster.items()}
data={k:{} for k in cast};files={}
def cut(src,box,dest,alpha=True):
 dest.parent.mkdir(exist_ok=True,parents=True);x,y,x1,y1=box
 if not dest.exists():
  subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'crop={x1-x}:{y1-y}:{x}:{y}:exact=1','-frames:v','1',dest],check=True)
 im=Image.open(dest);assert im.size==(x1-x,y1-y)
 info=dict(source=src.as_posix(),crop=box,sha256=hashfile(dest))
 if alpha:
  a=np.array(im)[:,:,3];yy,xx=np.where(a>80);bounds=list(map(int,[xx.min(),yy.min(),xx.max()+1,yy.max()+1]));info['bounds']=bounds
  if min(bounds[0],bounds[1],im.width-bounds[2],im.height-bounds[3])<2:print('edge',dest,bounds,im.size)
  info['base']=[int(np.median(xx[yy>=yy.max()-4])),bounds[3]-1]
 files[dest.as_posix()]=info
 return info
def sheet(src,x,y,labels):
 for i,key in enumerate(labels.split()):
  a=i%(len(x)-1);b=i//(len(x)-1);k=key[0];name=key[1:];box=[x[a],y[b],x[a+1],y[b+1]]
  if src!='continuity' and key in ('Rboots','Rpickup','Pwatch','Preply'):continue
  dest=cast[k]/'poses'/(name+'.png') if k in cast else Path('assets/props/race_'+name+'.png')
  info=cut(B/(src+'.png'),box,dest)
  if k in cast:data[k][name]=dict(path=dest.as_posix(),**info)
sheet('r1',[0,512,1024],[0,479,1025,1536],'Rlift Rdip Rjump Rsiuuu Rlower Rphone')
sheet('r2',[0,418,836,1254],[0,416,821,1254],'Rup Rboots Rrun Rshoot Rspent Rcall Rinhale Rdeadpan Rcarry')
sheet('pele',[0,418,836,1254],[0,418,838,1254],'Proll Pplay Psip Ptap Pheel Pwatch Pseat Preply Pseatedkick')
sheet('keeper',[0,428,1080,1536],[0,478,1024],'Gset Gdive Gnod Gkneel Gpeel Gwalk')
sheet('extra',[0,512,1024],[0,424,1007,1536],'Rhero Rconfusion Rpocket Rpickup Gfirst Gdrop')
sheet('continuity',[0,627,1254],[0,615,1254],'Rboots Rpickup Pwatch Preply')
sheet('props',[0,418,836,1254],[0,418,836,1254],'-cup -boots -bench -coconut -gloves -cones -portrait -housing -wisp')
sheet('phones',[0,630,1147,1774],[0,887],'-phone -hat -six')
sheet('scores',[0,768,1536],[0,349,691,1024],'-board -counter -two -four -five -last')
for j,k in enumerate(['room','training','heaven','seat']):
 x=630 if j%2 else 3
 cut(B/('earth.png' if j<2 else 'sky.png'),[x,3,x+621,1251],Path('assets/backgrounds/race_'+k+'.png'),False)
cut(B/'earth.png',[3,350,624,747],Path('assets/props/race_cabinet.png'),False)
for n in ['football','practice_goal']:
 p=Path('assets/props/'+n+'.png');files[p.as_posix()]=dict(sha256=hashfile(p),source='episodes/after-you-001/LICENSES.md')
index=Path('assets/characters/asset_manifest.json');reg=read(index)
plan=read(E/'asset_plan.json')
for k,d in data.items():
 n,period,master,desc={'R':('Cristiano Ronaldo','2026','up','Tall and angular, close fade, uneven curled hairline, tapered jaw, red green gold 7.'),'P':('Pelé','1970','play','Round high hairline, cheek folds, relaxed lids, yellow green 10 and royal shorts.'),'G':('Angel goalkeeper','fiction','set','Stocky, freckled, ginger forelock, violet kit, cream gloves with orange cuffs, gold halo.')}[k]
 root=cast[k];mp=root/'master/front.png';mp.parent.mkdir(exist_ok=True);shutil.copyfile(d[master]['path'],mp);files[mp.as_posix()]=files[d[master]['path']]
 for key,v in d.items():
  v['shots']=[s['scene_id'] for s in plan['scenes'] for a in s['characters'] if a['name']==n and key in a['missing_assets']]
  v['anchor_space']='local pixels, whole replacement'
 dump(root/'identity.json',dict(character_id=roster[k],character_name=n,appearance_period=period,status='candidate',description=desc,master=mp.as_posix(),reference=(E/'references/index.json').as_posix() if k!='G' else 'original',inspection=(B/'README.md').as_posix()))
 dump(root/'poses.json',d);dump(root/'expressions.json',{key:dict(complete_drawing=v['path'],shots=v['shots']) for key,v in d.items()})
 reg['characters']=[x for x in reg['characters'] if x['id']!=roster[k]]+[dict(id=roster[k],identity=(root/'identity.json').as_posix(),status='candidate',design_standard='reference-first',author='FootballShortsStudio with OpenAI ImageGen',source=B.as_posix(),license='Account output terms, approval pending',files=[dict(path=p,sha256=v['sha256']) for p,v in files.items() if p.startswith(root.as_posix()+'/')])]
dump(index,reg)
assert set(plan['assets'])<=set(files),set(plan['assets'])-set(files)
plan['assets']={p:'candidate' if 'source' in v and not v['source'].endswith('.md') else 'existing' for p,v in files.items()}
plan['blocking_assets']=['User visual approval pending. Full animation out of scope.']
dump(E/'asset_plan.json',plan)
dump(B/'candidates.json',dict(status='static_review',files=files,audio=read(E/'audio/sources.json')))
print(len(files),'art bindings')

