"""Internal analysis sheets. Run from studio root. Never writes to inputs."""
from pathlib import Path
import cv2,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
d=Path(__file__).parent
s=json.loads(Path('research/reference-intelligence/registry.json').read_text('utf8'))['sources']
def ref(id,t):
 cap=cv2.VideoCapture(next(p for p,v in s.items() if v['id']==id))
 cap.set(0,t*1000)
 ok,f=cap.read()
 return Image.fromarray(f[:,:,::-1])
def old(n):return Image.open('assets/characters/'+n+'/master/front.png').convert('RGBA')
a,b=[Image.open(d/f'version_{n}.png') for n in 'ab']
o=old('cristiano_ronaldo_organic_2018')
ink='#122337'
def label(x,y,t,size=22,c=ink):
 dr.text((x,y),t,font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',size),fill=c)
def start(w,h,title,sub):
 global board,dr
 board=Image.new('RGB',(w,h),'#e7edf2')
 dr=ImageDraw.Draw(board)
 dr.rectangle((0,0,w,100),fill=ink)
 label(24,15,title,32,'white')
 label(25,60,sub,18,'#a8e5d7')
def place(im,x,y,w,h,mask=False):
 dr.rectangle((x,y,x+w-1,y+h-1),fill='white')
 if im.mode=='RGBA':
  alpha=im.getchannel('A').point(lambda p:255 if p>=128 else 0)
  if mask:im=Image.new('RGBA',im.size,ink);im.putalpha(alpha)
  im=im.crop(alpha.getbbox())
 im=ImageOps.contain(im,(w-16,h-16),Image.Resampling.LANCZOS)
 board.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2),im if im.mode=='RGBA' else None)
start(1680,1180,'01    /    CR7     •     Shape and stance','FOOTYTOONS    /    PHASE 3A      +      Internal study only. Supplied footage at left. Each drawing fitted independently.')
for i,(im,t) in enumerate([(ref('R12',18),'R12    /    18 s'),(o,'Organic    /    2018'),(a,'A    /    Recognition'),(b,'B    /    Comedy')]):
 x=16+i*416
 label(x,120,t)
 place(im,x,160,400,665)
for i,(im,t) in enumerate([(ref('R12',9),'R12    /    9 s'),(ref('R14',16),'R14    /    16 s'),(old('cristiano_ronaldo_rf2018'),'RF    /    2018'),(old('ronaldo_race_2026'),'Race    /    2026'),(o,'Organic'),(a,'A'),(b,'B')]):
 x=16+i*236
 label(x,844,t,18)
 place(im,x,878,228,282,i>=4)
board.save(d/'full.png')
start(1580,1710,'02    /    CR7     •     Where the expression lives','INTERNAL    /    R14 at 16 s enlarged from supplied footage. Original orientations retained. Crops aligned by feature, sizes independent.')
boxes=[
 [(239,472,428,675),(293,10,732,410),(315,5,578,280),(430,5,862,354)],
 [(299,528,400,593),(417,80,616,252),(404,69,544,147),(575,52,747,166)],
 [(337,563,401,612),(388,211,483,298),(477,117,551,176),(694,126,823,195)],
 [(281,570,425,676),(355,248,570,410),(388,159,579,282),(558,170,866,358)],
 [(268,630,403,780),(363,328,628,540),(338,227,540,455),(338,277,727,572)],
 [(187,467,614,1040),(200,0,830,826),(156,5,690,858),(74,5,865,914)]]
for j,(im,t) in enumerate(zip([ref('R14',16),o,a,b],['R14   /   supplied','Organic   /   legacy','A   /   recognition','B   /   comedy'])):
 x=160+354*j
 label(x,120,t)
 y=161
 for i,(h,name) in enumerate(zip([320,158,138,205,235,410],['Face','Brow + eye','Nose','Lip + chin','Neck','Chest'])):
  if j==0:label(12,y+h//2-12,name,20)
  place(im.crop(boxes[i][j]),x,y,341,h)
  y+=12+h
board.save(d/'face.png')
mobile=Image.new('RGB',(480,360),'white')
for i,im in enumerate([a,b]):
 r=im.resize((240,360),Image.Resampling.LANCZOS)
 mobile.paste(r,(240*i,0),r)
mobile.save(d/'mobile.png')
data={}
for key,im,marks in [('A',a,[(467,128),(524,126),(539,152),(452,185),(548,186),(559,261),(511,434)]),('B',b,[(665,138),(710,130),(810,164),(664,208),(780,202),(846,313),(518,559)])]:
 alpha=im.getchannel('A')
 data[key]=dict(canvas=im.size,bounds_alpha128=alpha.point(lambda p:255 if p>=128 else 0).getbbox(),opacity=alpha.getextrema(),landmarks=dict(zip(['near pupil','far eye center','nose tip','left mouth corner','right mouth corner','chin front','collar V'],marks)),samples={str(y):[int(x.min()),int(x.max())] for y in [305,365,450,625,735,940,1210] if len(x:=np.where(np.asarray(alpha)[y]>=128)[0])})
(d/'measurements.json').write_text(json.dumps(dict(note='Original pixel coordinates from top left. Hand estimates for landmarks. Bounds exclusive right and bottom. Samples are outermost ink spans including limbs. Descriptive only.',images=data),indent=2))
for f in ['full','face']:
 im=Image.open(d/(f+'.png'));im.thumbnail((760,860));im.save(d/(f+'-proof.jpg'),quality=90)
