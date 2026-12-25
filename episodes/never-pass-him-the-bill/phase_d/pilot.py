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
  path=d/(n+'.png')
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
   if t<18:show(p/'T_stack.png',x+232,y+213,213)
   if t<24:
    u=C((0,241),(6,257),(12,192),(18,112),(21,113),(24,103))
    v=C((0,-240),(7,-250),(15,-161),(18,-85),(20,-80),(24,-112))
    show(g/'poses/pin.png',u,v,392,C((0,0),(18,0),(20,3),(24,32)),144,357,'inset(0 0 39% 0)' if t<18 else '')
    if t<18:show(p/'T_fork.png',u+111,v+394,70,180,50,7,'inset(0 0 57% 0)')
   else:
    sc=C((24,611),(32,660),(44,820))
    show(g/'poses/carry.png',C((24,99),(32,152),(44,365)),C((24,-197),(33,-345),(44,-690)),sc,C((24,-16),(34,4),(44,12)),150,337)
  else:
   if t<158:
    x=C((141,-155),(147,-102),(151,-168),(156,-126),(166,-37))
    show(w/'poses/pass.png',x,-23,407,C((141,-4),(147,1),(151,-3),(160,0)),280,270)
   elif t<166:
    show(p/'T_bill.png',C((158,-7),(166,80)),C((158,89),(166,108)),312)
   else:
    k=V((166,'trap'),(180,'tap'),(188,'pay'))
    show(g/'poses'/(k+'.png'),C((166,-5),(171,-14),(175,-27),(180,-27),(182,-25),(186,-27)),C((166,-19),(171,-18),(176,-22),(181,-16),(185,-20)),565)
  show(p/'T_salt.png',191,621,68)
  return 450,1,0,0
 if 198<=t<243:
  show(bg/'G.png',0,0,720)
  show(bg/'G_front.png',0,1021,720)
  face=V((198,'chew'),(205,'shock'),(216,'heavy'),(218,'squeeze'),(221,'heavy'),(228,'side'))
  body(g,'rest',face,-217,80,1160,C((198,0),(205,1),(209,0),(234,0),(242,-2)),C((198,-5),(204,-9),(207,3),(211,0),(217,0),(220,-4),(226,-1),(234,-1),(239,-8),(242,-6)),C((198,0),(227,0),(235,-4),(242,-12)),C((198,0),(202,5),(207,-12),(211,-6),(216,-6),(219,9),(224,1),(235,1),(242,-3)))
  return 720,C((198,1.01),(211,1.075),(242,1.075)),0,0
 show(bg/'M.png',0,0,837)
 show(bg/'M_front.png',0,984,837)
 if t<96:
  tilt=t>=55
  body(w,'tilt' if tilt else 'steady',V((45,'hope'),(53,'puzzled'),(72,'narrow'),(75,'blink'),(77,'narrow'),(79,'glare')),-27,472 if tilt else 476,469,C((45,0),(53,3),(60,6),(70,2),(82,-2),(91,1)),C((45,-3),(51,2),(57,14),(69,8),(75,4),(81,-8),(86,-4),(95,-3)),C((45,0),(59,9),(76,3),(81,12),(95,4)),C((45,0),(52,7),(57,14),(67,2),(79,-6),(87,0)))
  feed=(C((45,-4),(48,7),(50,-3)),78,610,'polygon(0 0,44% 0,44% 53%,26% 59%,21% 72%,21% 84%,0 84%)','polygon(44% 0,100% 0,100% 100%,0 100%,0 82%,16% 81%,20% 72%,26% 59%,44% 53%)') if t<49 else None
  body(g,'eat' if t<49 else 'offer',V((45,'bite'),(49,'chew'),(57,'polite'),(64,'chew'),(74,'polite'),(82,'smug')),375,462,480,C((45,-2),(51,2),(62,-3),(75,0),(90,1)),C((45,-7),(50,4),(58,-2),(65,4),(73,-1),(85,3),(95,0)),0,C((45,-6),(48,8),(52,-2),(57,6),(63,-4),(67,5),(73,0),(80,5),(92,0)),feed)
  show(p/'M_coffee.png',657,1054,109)
  if t>=49:show(p/'M_fork.png',C((51,608),(59,674),(64,669)),C((51,1141),(60,1160)),137,C((51,-6),(60,0)),178,38)
 elif t<141:
  body(w,'reach' if t<111 else 'guard',V((96,'notice'),(104,'puzzled'),(111,'glare'),(124,'notice'),(129,'spark'),(135,'plot')),-27,476 if t<111 else 493,469,C((96,-1),(104,5),(112,1),(118,0),(126,-2),(137,4)),C((96,0),(103,11),(115,4),(122,6),(126,-6),(130,9),(138,-6)),C((96,0),(107,9),(124,0),(134,7)),C((96,-4),(105,6),(112,0),(124,-7),(133,2),(140,-3)))
  pocket=(C((109,4),(119,4),(124,-7),(128,-4),(136,-9)),526,554,'polygon(60% 0,100% 0,100% 83%,82% 83%,80% 68%,61% 64%)','polygon(0 0,63% 0,62% 63%,80% 68%,86% 78%,100% 78%,100% 100%,0 100%)') if t>=109 else None
  body(g,'rest' if t<109 else 'point',V((96,'polite'),(109,'smug'),(120,'heavy'),(123,'polite'),(131,'smug')),375,466 if t<109 else 492,480,C((96,1),(107,0),(112,-2),(124,0),(138,1)),C((96,0),(104,-5),(111,-9),(119,-3),(127,2),(138,0)),0,C((96,0),(111,8),(119,2),(126,-4),(137,2)),pocket)
  if t<109:show(p/'M_coffee.png',597,980,153)
  if t<111:
   x=C((96,-214),(102,214),(105,206),(110,158))
   show(p/'M_bill.png',x,C((96,1114),(102,1056),(110,1025)),182)
   show(p/'M_cuff.png',x-294-C((102,0),(110,350)),1062,340)
  show(p/'M_plate.png',46,1144,169)
  show(p/'M_ketchup.png',458,1000,73)
  show(p/'M_fork.png',670,1158,136)
 else:
  lift=t>=259;sal=t>=283
  A=C((259,16),(264,-6),(267,2),(271,-3),(278,1),(290,-1),(299,0))
  B=C((283,-22),(287,3),(292,-2),(298,0))
  wa=(A,99,560,'polygon(0 0,36% 0,31% 46%,23% 58%,20% 68%,26% 77%,16% 81%,0 81%)','polygon(36% 0,100% 0,100% 100%,0 100%,0 78%,14% 78%,20% 68%,23% 58%,31% 46%)') if lift else None
  ga=(B,529,565,'polygon(68% 0,100% 0,100% 83%,80% 83%,81% 66%,78% 54%)','polygon(0 0,68% 0,78% 54%,81% 66%,82% 77%,100% 78%,100% 100%,0 100%)') if sal else None if t<277 else (C((243,0),(274,0),(277,-3),(280,11),(282,29)),519,571,'polygon(61% 78%,70% 77%,72% 71%,79% 71%,84% 68%,100% 70%,100% 100%,61% 100%)','polygon(0 0,100% 0,100% 71%,84% 71%,79% 73%,72% 72%,71% 78%,61% 78%,61% 100%,0 100%)')
  body(w,'lift' if lift else 'grip',V((243,'plot'),(254,'spark'),(259,'plot'),(264,'laugh')),-27,494 if lift else 477,469,C((243,0),(252,3),(258,-4),(265,2),(272,0),(288,1)),C((243,-4),(254,4),(264,-10),(267,-5),(271,-8),(278,-4),(296,-5)),0,C((243,0),(254,7),(263,-8),(267,0),(273,-5),(284,0)),wa)
  body(g,'salute' if sal else 'lower',V((243,'side'),(254,'sheepish'),(274,'heavy'),(278,'squeeze'),(282,'sheepish')),375,493 if sal else 469,480,C((243,-2),(258,0),(278,-3),(286,1),(294,0)),C((243,-5),(255,3),(270,0),(278,-9),(286,4),(295,2)),0,C((243,0),(258,-3),(271,0),(278,13),(286,-4),(294,0)),ga)
  for k,x,y,z in [('coffee',653,1062,116),('bill',487,1071,148),('plate',66,1094,177),('fork',669,1160,137)]:show(p/('M_'+k+'.png'),x,y,z)
 show(p/'M_salt.png',401,1020,34);show(p/'M_salt.png',400,1136,40)
 return 837,(C((96,1.065),(119,1.065),(140,1.125)) if 96<=t<141 else (C((45,1.025),(60,1.045),(95,1.045)) if t<96 else 1.006)),0,(0 if 96<=t<141 else 0)
mode=sys.argv[1];final=mode=='final';first,last=(168,244) if mode=='test' else (0,300)
n=last-first
folder=d/mode;folder.mkdir(exist_ok=True);project=folder/'composition';project.mkdir(exist_ok=True)
objects={};sizes={};camera={}
for f in range(first,last):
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
for line,a0,a1,top,size,color in [('FICTIONAL PARODY',0,84,51,14,'#fff'),('WIRTZ ASSISTS.',6,84,729,38,'#fff9dd'),('GAKPO FINISHES.',24,84,782,38,'#ffdb4b')]:
 if a0>=last or a1<=first:continue
 ev={i:f'opacity:1;transform:translateY({curve(i,(a0,9),(a0+3,-2),(a0+6,0))}px)' for i in range(a0,a1)}
 els.append(f'<section style="top:{top}px;color:{color};font-size:{size}px;{css(ev)}"><b>{line}</b></section>')
html='<!doctype html><html><head><meta charset="utf-8"><style>body,main{margin:0;overflow:hidden;width:540px;height:960px;background:#271817}div,img,section{position:absolute;top:0;left:0;transform-origin:0 0}section{width:540px;text-align:center;font-family:Arial,sans-serif;letter-spacing:1px;font-weight:900}b{display:inline-block;padding:4px 14px;transform:rotate(-2deg);background:#231f21;border-radius:8px;box-shadow:3px 4px 0 #a02c2b}'+''.join(rules)+'</style></head><body>'+f'<main data-composition-id="production" data-start="0" data-width="540" data-height="960" data-duration="{n/30}">'+''.join(els)+'</main></body></html>'
(project/'index.html').write_text(html,encoding='utf8')
silent=folder/'picture.mp4'
production.render(project,silent,final)
dst=root/'exports/never_pass_him_the_bill_pilot_v1.mp4' if final else folder/'pilot.mp4'
sp.run(['ffmpeg','-y','-loglevel','error','-i',silent,'-ss',str(first/30),'-i',b/'pilot_mix.wav','-map','0:v:0','-map','1:a:0','-t',str(n/30),'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
print(dst)

