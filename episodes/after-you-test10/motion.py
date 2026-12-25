from scene import *
from math import sin,pi,cos
from functools import lru_cache
def ease(t):
 t=min(1,max(0,t));return t*t*(3-2*t)
def curve(f,*keys):
 x,y=keys[0]
 for u,v in keys[1:]:
  if f<=u:return y+(v-y)*ease((f-x)/(u-x))
  x,y=u,v
 return y
def state(t,*keys):return next(v for k,v in reversed(keys) if t>=k)
@lru_cache(None)
def src(i,j):return cv2.imread(str(D/f'b{i}{j}.png'),-1)
# hips in scene coordinates. Offset each foot from the planted stance only on its swing phase.
S=1.18; floor=716
Y,X=np.mgrid[0:402,0:400].astype('float32')
def player(i,f):
 t=f-3*i;d=1-2*i
 j=state(t,(-5,0),(53,1),(62,2),(72,3),(82,2),(92,3),(102,2),(112,1),(121,0),(129,4 if not i else 0),(157,1 if i else 4),(184,1 if i else 0),(208,1),(222,2),(232,1),(250,0))
 h=state(t,(-5,'alert'),(29 if i else 23,'confused'),(44 if i else 39,'nervous'),(62,'shocked'),(77,'nervous'),(119,'confused'),(128,'nervous' if i else 'awkward'),(186,'nervous' if i else 'confused'),(211,'shocked'),(266 if not i else 272,'confused'),(283,'nervous'))
 nx,ny,hip,l,r,split,_=geo[i][j]
 # each backstep starts with the outward foot then the trailing boot
 def leg(k):
  move=lift=0
  for n in range(5):
   a=62+10*n;u=max(0,min(1,(t-a)/10))
   if k==n%2:
    move+=[21,31,28,21,3][n]*ease(u)
    lift+=sin(pi*u)*[15,19,15,14,8][n]
  return move,lift
 outer,lo=leg(0);inner,li=leg(1)
 shift=(outer+inner)/2
 cx=270-d*(107+shift*.44+curve(t,(113,0),(130,19),(180,19),(205,0)))
 # hip shift and shoulder recoil
 sway=curve(t,(0,0),(25,4),(46,-2),(60,9),(70,-4),(80,4),(90,-4),(100,4),(112,-3),(123,0),(140,7),(152,4),(164,-8 if i else 3),(179,0),(205,0),(217,-9),(226,-2),(239,6),(262,0),(280,6),(295,2))
 bob=curve(t,(0,0),(21,4),(32,-2),(50,7),(59,16),(65,-2),(109,2),(115,14),(124,0),(128,5),(142,18 if not i else 0),(152,14 if not i else 4),(164,14 if i else 12),(172,5),(181,10),(193,1),(207,9),(211,15),(218,-7),(227,3),(236,12),(249,2),(263,0),(271,7),(279,-1),(292,2))
 if 62<=t<=112:bob+=6*cos((t-62)*pi/5)
 # neutralize varying torso heights and centre the action poses
 off=({0:0,1:-5,2:-17,3:-9,4:0}[j])*d
 if i and j in (2,3):off=11
 if j in (2,3):off=d*(19 if j==2 else 15)
 if j in (2,3) and i:off-=5
 if j==4:off=-16
 if j==1 and i:off=7
 # planted pose, individual leg offsets blended through upper thighs
 w=np.clip((Y-210)/120,0,1);w=w*w*(3-2*w)
 mid=np.interp(Y,[250,300,334,364],[[[150,150,149,150],[161,169,149,151],[207,204,180,177],[187,180,160,154],[84,84,84,84]],[[162,162,167,168],[158,150,158,169],[121,116,133,152],[119,120,135,150]]][i][j]).astype("float32")
 side=np.clip((X-200+hip-mid+19)/38,0,1)
 L,H=((li,lo) if i else (lo,li))
 if j==2 and 220<=t<=233:
  if i:L=10
  else:H=10
 # ground narrower than the source stride in passing poses
 wide=curve(t,(0,32),(50,32),(61,46),(70,54),(104,59),(115,43),(124,30),(135,23 if not i else 30),(180,23 if not i else 40),(192,32 if not i else 40),(208,44),(223,61),(236,43),(253,32))
 a,b=(-wide-((outer-shift)*.44),wide-((inner-shift)*.44)) if not i else (-wide+((inner-shift)*.44),wide+((outer-shift)*.44))
 dl,dr=a/S-(l-hip),b/S-(r-hip)
 dx=(off+sway*d)*(1-w)+w*(dl*(1-side)+dr*side)
 # normalize exact sole heights incl. lifted source boots
 soles=[[(384,382),(384,382),(385,364),(384,378),(384,378)],[(382,386),(386,386),(374,386),(386,386)]][i][j]
 dy=bob*(1-w)+w*((386-soles[0]-L)*(1-side)+(386-soles[1]-H)*side)
 # bow hinges from the hips, arm leads into the hold
 bend=curve(t,(128,-.19),(140,.06),(146,.025),(169,.035),(183,-.14)) if j==4 else 0
 grid=np.arange(400,dtype=np.float32)
 inv=np.asarray([np.interp(grid,grid+row,grid) for row in dx],dtype=np.float32)
 xx=inv-200+hip; yy=Y-cv2.remap(dy,inv,Y,cv2.INTER_LINEAR)
 if j==4:xx+=np.maximum(xx-176,0)*.39
 hinge=np.clip((260-Y)/40,0,1)*bend
 sx=xx+(yy-228)*hinge;sy=yy-(xx-hip)*hinge
 body=cv2.remap(src(i,j),sx*2,sy*2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
 hx=nx-hip+off+sway*d-(ny-228)*bend
 hy=ny+bob+(nx-hip)*bend
 tilt=curve(t,(0,0),(18,8),(28,11),(40,-4),(54,3),(65,-12),(75,-6),(86,-12),(95,-6),(108,-10),(117,4),(124,-4),(140,13 if not i else -8),(150,8 if not i else -5),(163,-9 if i else 8),(177,6),(189,-3),(206,12),(216,-8),(225,-13),(239,11),(258,0),(270,-7),(283,6),(295,3))*d
 size=curve(t,(0,142),(56,142),(64,148),(74,142),(207,142),(215,154),(224,144),(240,142))
 return body,cx,(cx+S*hx,floor+(hy-386+8)*S,tilt,size,h)
def ball(f):
 # perspective roll in from near touchline, into depth past the strikers
 y=curve(f,(-10,981),(60,810),(120,775),(184,753),(208,728),(266,465),(310,424))
 x=curve(f,(-10,89),(60,225),(120,249),(184,261),(208,269),(266,349),(310,376))
 r=13+(y-400)*.082
 return x,y,r
def camera(f):
 return curve(f,(0,1),(48,1.055),(70,1),(116,1),(137,1.06),(192,1.06),(214,1),(261,1),(277,1.20),(299,1.20)),curve(f,(0,0),(122,0),(143,22),(172,22),(200,0),(265,0),(278,65))
def make(start,end,name):
 project=D/name;project.mkdir(exist_ok=True)
 rules=[];nodes=[];N=end-start
 def anim(vals):
  k='a'+str(len(rules))
  rules.append('@keyframes '+k+'{'+''.join(f'{max(0,n-.001)*100/N:.7f}%{{{v}}}' for n,v in enumerate(vals) if not n or vals[n-1]!=v)+'100%{'+vals[-1]+'}}')
  return f'animation:{k} {N/30}s steps(1,end) both'
 def layer(style,v,content=''):
  nodes.append(f'<div style="{style};{anim(v)}">{content}</div>')
 frames=range(start,end)
 for k in ['training_pitch_day','prop_football']:
  (project/(k+'.png')).write_bytes(path(k).read_bytes())
 for i in range(2):
  heads=[];events=[];sh=[]
  for n,f in enumerate(frames):
   b,c,(x,y,ang,size,h)=player(i,f)
   if n%30==0:atlas=np.zeros((402*5,400*6,4),np.uint8);vals=[]
   u,v=n%6*400,n%30//6*402
   atlas[v:v+402,u:u+400]=b
   vals.append(f'transform:translate({c-200*S:.2f}px,{floor-386*S}px) scale({S});background-position:-{u}px -{v}px;opacity:1')
   if n%30==29 or n==N-1:
    fn=f'p{i}_{n//30}.png';cv2.imwrite(str(project/fn),atlas,[cv2.IMWRITE_PNG_COMPRESSION,2])
    layer(f'z-index:4;width:400px;height:402px;background-image:url({fn})',['opacity:0']*(n+1-len(vals))+vals+['opacity:0']*(N-n-1))
   sh.append(f'transform:translate({c-91}px,{floor-10}px)')
   heads.append(f'transform:translate({x:.2f}px,{y:.2f}px) rotate({ang:.2f}deg) scale({size/300:.6f})')
   if not events or events[-1][1]!=h:events.append((n,h))
  layer('width:182px;height:19px;background:#002e2980;border-radius:50%;filter:blur(3px);z-index:2',sh)
  layer('z-index:5',heads,sprite_tracks.track(events,{h:D/f'{i}{h}.png' for h in faces},N,30,rules,'left:-150px;top:-300px;width:300px;height:300px'))
 rolls=[];shade=[];cam=[];rot=0
 for f in range(end):
  x,y,r=ball(f);a,b,_=ball(f-1);rot+=math.hypot(x-a,y-b)/r
  if f<start:continue
  rolls.append(f'transform:translate({x}px,{y-r}px) rotate({rot}rad) scale({r/104});z-index:{6 if y>716 else 3}')
  shade.append(f'transform:translate({x-r}px,{y-r*.17}px) scale({r/50})')
  z,pan=camera(f);cam.append(f'transform:translate({270*(1-z)}px,{510*(1-z)+pan}px) scale({z})')
 layer('z-index:2;width:100px;height:14px;background:#00242199;border-radius:50%;filter:blur(3px)',shade)
 layer('',rolls,'<img src="prop_football.png" style="position:absolute;left:-130px;top:-130px">')
 ca=anim(cam)
 (project/'index.html').write_text('<!doctype html><html><head><style>body{margin:0}main,section{width:540px;height:960px;overflow:hidden}section{background:url(training_pitch_day.png) center/cover}section,div{position:absolute;left:0;top:0;transform-origin:0 0}'+''.join(rules)+f'</style></head><body><main data-composition-id="validation" data-width="540" data-height="960" data-start="0" data-duration="{N/30}"><section style="{ca}">'+''.join(nodes)+'</section></main></body></html>')
 out=D/(name+'.mp4');assert not out.exists()
 production.render(project,out,False)
if __name__=='__main__':
 verify()
 make(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])



