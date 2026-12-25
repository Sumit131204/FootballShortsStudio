from pathlib import Path
import os,sys,math,json,hashlib,subprocess as sp,base64,shutil
from PIL import Image
import numpy as np
d=Path(__file__).resolve().parent
ep=d.parent;root=ep.parents[1];c=ep/'phase_c';b=ep/'phase_b'
sys.path.insert(0,str(root/'scripts'))
import production,quality,character_library as lib
from sprite_tracks import track
from math import sin,cos,radians
read=lib.read
art=root/'assets';bg=art/'backgrounds/bill_pilot';p=art/'props/bill_pilot'
w,g=[art/'characters'/(n+'_cafe_2026') for n in ['florian_wirtz','cody_gakpo']]
def verify():
 m=read(b/'pilot_assets.json')
 files=m['inventory']+[f for it in read(lib.INDEX)['characters'] if it['id'] in [w.name,g.name] for f in it['files']]
 assert len(files)==90
 for f in files:assert quality.digest(root/f['path'])==f['sha256'],f['path']
 refs={}
 for actor,n in [(w,'wirtz'),(g,'gakpo')]:
  path=ep/'phase_d'/(n+'.png')
  assert np.array_equal(np.asarray(Image.open(path).convert('RGB')),np.asarray(Image.open(c/(n+'.jpg'))))
  assert quality.digest(actor/'master/front.png')==read(c/'pilot_registry.json')[actor.name]['master_sha256']
  refs[n]=quality.digest(path)
 assert [i for s in m['scenes'] for i in range(s['start'],s['stop_exclusive'])]==list(range(300))
 lib.save(d/'live_pilot.json',dict(scope='isolated ten second pilot',frames=300,uploads=refs,verified=files,creative=read(ep/'creative_review.json'),full_episode=False))
verify()
def curve(t,*keys):
 if t<=keys[0][0]:return keys[0][1]
 for (a,x),(z,y) in zip(keys,keys[1:]):
  if t<=z:
   u=(t-a)/(z-a);return x+(y-x)*u*u*(3-2*u)
 return keys[-1][-1]
def val(t,*keys):
 return next(v for k,v in reversed(keys) if k<=t)
def show(path,x,y,width,ang=0,ax=0,ay=0,clip='',slot='',alpha=1):
 global layer
 path=Path(path)
 if path not in sizes:sizes[path]=Image.open(path).size
 rw,rh=sizes[path];s=width/rw
 layer+=1
 uid=(path,clip,slot)
 if uid not in objects:objects[uid]={}
 objects[uid][f]=f'transform:translate({x+ax*s:.3f}px,{y+ay*s:.3f}px) rotate({ang:.3f}deg) scale({s:.6f}) translate({-ax}px,{-ay}px);opacity:{alpha};z-index:{layer}'
def body(actor,key,face,x,y,width,r,hr,dx=0,dy=0,arm=None):
 s=width/600
 def part(path,u,v,ww,angle,px,py,clip='',slot=''):
  X=(u+px-300);Y=(v+py-640)
  j=300+X*cos(radians(r))-Y*sin(radians(r))-px
  k=640+X*sin(radians(r))+Y*cos(radians(r))-py
  show(path,x+s*j,y+s*k,s*ww,angle+r,px,py,clip,slot)
 src=actor/'poses'/(key+'.png')
 if arm:
  a,px,py,front,rear=arm
  part(src,0,0,600,0,300,640,rear)
 else:part(src,0,0,600,0,300,640)
 hx=122 if actor==w else (103 if key=='eat' else 129)
 part(actor/'aligned-sprites'/(face+'.png'),hx+dx,90+dy,344,hr,300-hx,275)
 if arm:part(src,0,0,600,a,px,py,front,'arm')
 if key=='eat' and not arm:part(c/'fork_tip.png',178,356,81,0,0,0)
def scene(t):
 C=lambda *k:curve(t,*k)
 V=lambda *k:val(t,*k)
 if t<45 or 141<=t<198:
  show(c/'table_detail.png',0,0,450)
  show(p/'T_salt.png',191,8,68)
  if t<45:
   x=C((0,-227),(5,-254),(15,-60),(18,-68),(31,-68),(42,-275),(44,-263))
   y=C((0,-28),(14,-16),(31,-16),(42,-41))
   show(w/'poses/return.png',x,y,573)
   if t<18:show(p/'T_stack.png',x+235,y+195,207)
   # One closed grip and impaled stack stay together until out of shot.
   u=C((0,241),(6,257),(18,119),(21,119),(37,317))
   v=C((0,-240),(7,-250),(15,-166),(18,-85),(21,-79),(39,-610))
   sc=C((21,392),(37,460))
   show(g/'poses/pin.png',u,v,sc,C((21,0),(34,18)),144,357,'inset(0 0 39% 0)' if t<18 else '')
   if t<18:show(p/'T_fork.png',u+111,v+394,70,180,50,7,'inset(0 0 57% 0)')
  else:
   if t<158:
    x=C((141,-155),(147,-102),(151,-168),(156,-126),(166,-37))
    show(w/'poses/pass.png',x,-23,407,C((141,-4),(147,1),(151,-3),(160,0)),280,270)
   elif t<166:
    show(p/'T_bill.png',C((158,-7),(166,80)),C((158,89),(166,108)),312)
   else:
    k=V((166,'trap'),(180,'tap'),(188,'pay'))
    if t<180:
     # The card, thumb and wrist travel as one unit. Back edge hidden by card.
     x=C((166,-2),(173,-28),(179,-27))
     show(p/'T_bill.png',x+74,100,310,clip='inset(35% 0 16% 90%)',slot='reader edge')
     show(g/'poses/trap.png',x,-20,565,clip='polygon(0 0,70% 0,70% 57%,65% 57%,65% 78%,70% 78%,70% 100%,0 100%)')
     show(g/'poses/tap.png',x+C((166,98),(172,96),(180,0)),C((172,-63),(180,-20)),565,clip='polygon(72% 0,100% 0,100% 100%,68% 100%,68% 89%,47.6% 89%,47.6% 68%,68% 68%,72% 56%)',slot='payment')
    else:show(g/'poses'/(k+'.png'),C((166,-5),(171,-14),(175,-27),(180,-27),(182,-25),(186,-27)),C((166,-19),(171,-18),(176,-22),(181,-16),(185,-20)),565)
  show(p/'T_salt.png',191,621,68)
  return (450,1.06,0,-24) if t>=141 else (450,1,0,0)
 if 198<=t<243:
  show(bg/'G.png',0,0,720)
  show(bg/'G_front.png',0,1021,720)
  body(g,'rest',G,-217,80,1160,0,C((198,-5),(206,-7),(215,0),(225,0),(235,-5)),C((225,0),(235,-7)),C((198,1),(206,6),(215,-5),(225,-5),(235,0)))
  return 720,C((198,1.01),(211,1.075),(242,1.075)),0,0
 show(bg/'M.png',0,0,837)
 show(bg/'M_front.png',0,984,837)
 if t<96:
  tilt=t>=56
  body(w,'tilt' if tilt else 'steady',W,-27,472 if tilt else 476,469,0,C((45,-3),(63,10),(74,10),(85,-4)),0,C((45,0),(63,7),(74,7),(85,-3)))
  feed=(C((45,-7),(52,1),(55,0)),78,610,'polygon(0 0,44% 0,44% 53%,26% 59%,21% 72%,21% 84%,0 84%)','polygon(44% 0,100% 0,100% 100%,0 100%,0 82%,16% 81%,20% 72%,26% 59%,44% 53%)') if t<56 else None
  body(g,'eat' if feed else 'offer',G,375,462,480,0,C((45,-5),(53,3),(61,0),(66,2),(73,0)),0,C((45,-4),(52,16),(60,-2),(65,4),(71,0)),feed)
  show(p/'M_coffee.png',657,1054,109)
  if t>=56:show(p/'M_fork.png',669,1160,137)
  if t<56:return 837,2.22,-245,-40
  if t<78:return 837,2.15,264,-44
 elif t<141:
  body(w,'reach' if t<111 else 'guard',W,-27,476 if t<111 else 493,469,0,C((96,0),(106,8),(119,8),(134,-5)),0,C((96,0),(106,6),(119,6),(134,-3)))
  pocket=(C((109,4),(119,4),(124,-7),(128,-4),(136,-9)),526,554,'polygon(60% 0,100% 0,100% 83%,82% 83%,80% 68%,61% 64%)','polygon(0 0,63% 0,62% 63%,80% 68%,86% 78%,100% 78%,100% 100%,0 100%)') if t>=109 else None
  body(g,'rest' if t<109 else 'point',G,375,466 if t<109 else 492,480,0,C((96,0),(111,-6),(124,-6),(136,0)),0,C((96,0),(111,6),(124,6),(136,0)),pocket)
  if t<109:show(p/'M_coffee.png',597,980,153)
  if t<111:
   x=C((96,-214),(102,214),(105,206),(110,158))
   show(p/'M_bill.png',x,C((96,1114),(102,1056),(110,1025)),182)
   show(p/'M_cuff.png',x-294-C((102,0),(110,350)),1062,340)
  show(p/'M_plate.png',46,1144,169)
  show(p/'M_ketchup.png',458,1000,73)
  show(p/'M_fork.png',670,1158,136)
 else:
  # Grip stays in the same hand. Small wrist pressure on the sound cue.
  a=C((258,0),(267,5),(274,2))
  wa=(a,99,560,'polygon(0 0,36% 0,31% 46%,23% 58%,20% 68%,26% 77%,16% 81%,0 81%)','polygon(36% 0,100% 0,100% 100%,0 100%,0 78%,14% 78%,20% 68%,23% 58%,31% 46%)')
  body(w,'lift',W,-27,494,469,0,C((243,1),(255,-5),(264,-5),(274,-3)),0,C((243,3),(255,-3),(264,-3),(274,0)),wa)
  body(g,'lower',G,375,469,480,0,-5,-7,0)
  for k,x,y,z in [('coffee',653,1062,116),('bill',487,1071,148),('plate',66,1094,177),('fork',669,1160,137)]:show(p/('M_'+k+'.png'),x,y,z)
 show(p/'M_salt.png',401,1020,34);show(p/'M_salt.png',400,1136,40)
 if t>=243 and t<274:return 837,2.21,301,-46
 return 837,(1.01 if t>=274 else 1.12),0,-42
mode=sys.argv[1];final=mode=='final';first,last=(198,300) if mode=='test' else (0,300)
n=last-first
folder=d/mode;folder.mkdir(exist_ok=True);project=folder/'composition';project.mkdir(exist_ok=True)
from direction import audit_acting
plan=read(d/'acting.json')
lib.save(folder/'acting_checks.json',audit_acting(plan))
def expression(actor,initial):
 return [(0,initial)]+[(b['trigger_frame']+b['delay'],b['drawing']) for b in plan['acting_beats'] if b['character']==actor]
wt=expression('Wirtz','hope')
gt=expression('Gakpo','bite')
objects={};sizes={};camera={}
for f in range(first,last):
 W=val(f,*wt)
 G=val(f,*gt)
 layer=0;wid,zoom,x,y=scene(f)
 s=540/wid*zoom
 camera[f]=f'transform:translate({270*(1-zoom)+x}px,{480*(1-zoom)+y}px) scale({s:.8f})'
rules=[]
def css(events):
 name='p'+str(len(rules));keys=[];pr=None
 for i in range(first,last):
  v=events.get(i,'opacity:0')
  if v!=pr:keys.append(f'{max(0,i-first-.001)*100/n:.7f}%{{{v}}}');pr=v
 rules.append('@keyframes '+name+'{'+''.join(keys)+'100%{'+pr+'}}')
 return f'animation:{name} {n/30}s steps(1,end) both'
els=['<div style="'+css(camera)+'">']
for (file,clip,slot),events in objects.items():
 src=quality.digest(file)[:14]+'.png'
 shutil.copyfile(file,project/src)
 els.append(f'<img style="clip-path:{clip or "none"};{css(events)}" src="{src}">')
els+=['</div>']
for line,a0,a1,top,size,color in [('FICTIONAL PARODY',0,78,51,14,'#fff'),('WIRTZ ASSISTS.',6,78,770,38,'#fff9dd'),('GAKPO FINISHES.',24,78,822,38,'#ffdb4b')]:
 if a0>=last or a1<=first:continue
 ev={i:f'opacity:1;transform:translateY({curve(i,(a0,9),(a0+3,-2),(a0+6,0))}px)' for i in range(a0,a1)}
 els.append(f'<section style="top:{top}px;color:{color};font-size:{size}px;{css(ev)}"><b>{line}</b></section>')
html='<!doctype html><html><head><meta charset="utf-8"><style>body,main{margin:0;overflow:hidden;width:540px;height:960px;background:#271817}div,img,section{position:absolute;top:0;left:0;transform-origin:0 0}section{width:540px;text-align:center;font-family:Arial,sans-serif;letter-spacing:1px;font-weight:900}b{display:inline-block;padding:4px 14px;transform:rotate(-2deg);background:#231f21;border-radius:8px;box-shadow:3px 4px 0 #a02c2b}'+''.join(rules)+'</style></head><body>'+f'<main data-composition-id="production" data-start="0" data-width="540" data-height="960" data-duration="{n/30}">'+''.join(els)+'</main></body></html>'
(project/'index.html').write_text(html,encoding='utf8')
silent=folder/'picture.mp4'
dst_check=root/'exports/never_pass_him_the_bill_pilot_v2.mp4'
if final and dst_check.exists():raise FileExistsError(dst_check)
production.render(project,silent,final)
dst=root/'exports/never_pass_him_the_bill_pilot_v2.mp4' if final else folder/'pilot.mp4'
sp.run(['ffmpeg','-y','-loglevel','error','-i',silent,'-ss',str(first/30),'-i',b/'pilot_mix.wav','-map','0:v:0','-map','1:a:0','-t',str(n/30),'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
print(dst)



