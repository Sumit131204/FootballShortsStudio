from pathlib import Path
import sys,json,math,hashlib,subprocess
import cv2,numpy as np
from PIL import Image
D=Path(__file__).resolve().parent
R=D.parents[1]; E=R/'episodes/after-you-001'
sys.path[:0]=[str(R/'scripts'),str(E)]
import production,story_assets as sa,cutout_and_slice as cs,sprite_tracks
def save(n,v): (D/n).write_text(json.dumps(v,indent=2),encoding='utf8')
M={a['id']:a for a in sa.read(E/'asset_manifest.json')['assets']}
cast=['danny_welbeck','joao_pedro']
poses='turn_to_goal hesitate_freeze step_back_a step_back_b gesture_after_you'.split()
faces='alert nervous shocked confused awkward'.split()
ids=['training_pitch_day','prop_football','ambience_daylight','sfx_backsteps','sfx_net_swish','sfx_freeze_skid','sfx_onside_ding']
for i,c in enumerate(cast):
 ids += [c+'_'+p for p in poses[:5-i]]+[c+'_expr_'+p for p in faces]
def path(k):return R/M[k]['path']
def verify():
 for k in ids:
  a=M[k];p=path(k)
  assert a['reviewed'] and a['technical'] and a['sha256']==sa.digest(p),k
  a['live']=sa.inspect(p,a['category'],10 if k=='ambience_daylight' else 0,None)
  if not a['ready']:print(k,a['reason'])
  assert a['ready'] or k=='prop_football',k
 save('test_assets.json',dict(scope='isolated 300 frames only',football_anchor=dict(center=[130,130],ground=[130,235]),inputs=[M[k] for k in ids],source='User-supplied matching sheets, registered cutouts. Internal parody test only. Tool licenses per ../after-you-001/LICENSES.md plus OpenCV Apache 2.0.'))
# half-scale source coordinates: neck, hip, sole anchors, separation and facial clearance
geo=[
[(169,141,155,131,181,150,[(106,120),(149,120),(184,132),(222,135)]),
(156,156,154,115,195,162,[(104,119),(136,127),(148,146),(185,151),(213,134)]),
(148,158,188,130,234,198,[(70,126),(112,134),(132,148),(171,154),(181,131)]),
(130,151,174,101,234,177,[(48,131),(89,131),(109,142),(149,148),(165,126)]),
(143,157,84,80,116,84,[(100,95),(110,131),(132,155),(156,170),(186,145),(231,100)])],
[(151,156,160,130,191,167,[(91,139),(132,142),(174,130),(229,173)]),
(156,171,174,117,213,156,[(96,140),(117,146),(125,172),(167,161),(193,137),(222,178)]),
(183,162,140,93,207,123,[(142,130),(154,158),(192,161),(222,157),(238,171),(238,131),(270,131)]),
(172,151,140,85,217,120,[(129,126),(145,149),(181,154),(207,155),(221,166),(223,132),(240,136),(260,136)])]]
def prepare():
 for i,c in enumerate(cast):
  for j,g in enumerate(geo[i]):
   a=np.array(Image.open(path(c+'_'+poses[j])))
   poly=g[-1];cv2.fillPoly(a,[np.int32([(poly[0][0],0)]+poly+[(poly[-1][0],0)])*2],(0,0,0,0))
   rgb=a[:,:,:3].astype(float)
   a[(np.indices(a.shape[:2])[0]>738)&(np.ptp(rgb,axis=2)<24)&(rgb.mean(axis=2)>95)]=0
   _,lab,stats,_=cv2.connectedComponentsWithStats((a[:,:,3]>50).astype('uint8'))
   a[lab!=1+np.argmax(stats[1:,4])]=0
   Image.fromarray(a).save(D/f'b{i}{j}.png')
  for h in faces:
   a=Image.open(path(c+'_expr_'+h));a=a.crop(a.getbbox())
   if (i and h in ['nervous','confused']):a=a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
   a=a.resize((round(300*a.width/a.height),300),Image.Resampling.LANCZOS)
   b=Image.new('RGBA',(300,300));b.paste(a,((300-a.width)//2,0));b.save(D/f'{i}{h}.png')
 cs.build_contact_sheet([D/f'b{i}{j}.png' for i in range(2) for j in range(5-i)],(poses*2)[:9],D/'clean.png',cols=5,cell=(185,230))
if __name__=='__main__' and 'prep' in sys.argv:
 verify();prepare();quit()




