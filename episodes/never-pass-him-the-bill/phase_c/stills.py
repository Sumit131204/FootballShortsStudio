from pathlib import Path
import json,subprocess as sp
c=Path(__file__).resolve().parent
root=c.parents[2]
def ff(*args): sp.run(['ffmpeg','-loglevel','error','-y',*args],check=True)
dirs=[root/'assets/characters'/(k+'_cafe_2026') for k in ('florian_wirtz','cody_gakpo')]
b=root/'assets/backgrounds/bill_pilot';p=root/'assets/props/bill_pilot'
def join(dst,items):
 args=[];filters=[];last='0:v'
 for k,(src,x,y,width) in enumerate(items):
  args+=['-i',src]
  if k:
   filters.extend([f'[{k}:v]scale={width}:-1:flags=lanczos,format=rgba[i{k}]',f'[{last}][i{k}]overlay={x}:{y}:format=rgb:alpha=straight[o{k}]'])
   last=f'o{k}'
 ff(*args,'-filter_complex',';'.join(filters)+f';[{last}]format=rgba[out]','-map','[out]','-frames:v','1',dst)
def actor(i,key,face):
 d=dirs[i]
 dst=c/(key+'_'+face+'.png')
 x,y=(122,90) if i==0 else ((103 if key=="eat" else 129),93)
 items=[(d/'poses'/(key+'.png'),0,0,0),(d/'aligned-sprites'/(face+'.png'),x,y,344)]
 if key=='eat':
  ff('-i',d/'poses/eat.png','-vf','crop=81:57:178:356',c/'fork_tip.png')
  items.append((c/'fork_tip.png',178,356,81))
 join(dst,items)
 return dst
def scene(t,w,g):
 dst=c/f'M{t}.png'
 wy,gy={45:(476,462),70:(472,462),111:(493,492),254:(477,469),289:(494,493)}[t]
 items=[(b/'M.png',0,0,0),(b/'M_front.png',0,984,837),(actor(0,*w),-27,wy,469),(actor(1,*g),375,gy,480)]
 items+=[(p/'M_salt.png',401,1020,34),(p/'M_salt.png',400,1136,40)]
 if t!=111:items+=[(p/'M_coffee.png',657,1054,107)]
 if t>=254:items+=[(p/'M_bill.png',487,1071,148)]
 if t>=111:items+=[(p/'M_plate.png',66,1094,177)]
 if t==111:items+=[(p/'M_ketchup.png',288,1080,70)]
 if t>=70:items+=[(p/'M_fork.png',669,1160,137)]
 join(dst,items)
scene(45,('steady','hope'),('eat','bite'))
scene(70,('tilt','puzzled'),('offer','chew'))
scene(111,('guard','glare'),('point','smug'))
scene(254,('grip','plot'),('lower','sheepish'))
scene(289,('lift','laugh'),('salute','sheepish'))
for j,face in enumerate(['shock','squeeze','side']):
 join(c/f'G{j}.png',[(b/'G.png',0,0,0),(b/'G_front.png',0,1021,720),(actor(1,'rest',face),-217,80,1160)])

def overhead(t,items):
 plate=c/'table_detail.png'
 ff('-i',b/'T.png','-vf','crop=450:800:243:386',plate)
 join(c/f'T{t}.png',[(plate,0,0,0),(p/'T_salt.png',191,8,68),*[(dirs[j]/'poses'/(n+'.png'),x,y,w) for j,n,x,y,w in items],(p/'T_salt.png',191,621,68)])
overhead(12,[(0,'serve',-66,-27,560)])
overhead(18,[(0,'return',-69,-14,573),(1,'pin',112,-88,392)])
overhead(156,[(0,'pass',-46,-21,450)])
overhead(171,[(1,'trap',-27,-20,565)])
overhead(188,[(1,'pay',-27,-20,565)])

