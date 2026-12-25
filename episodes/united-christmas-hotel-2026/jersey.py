from intake import *
from math import sin,cos,pi
import subprocess as sp,functools
from PIL import Image
manifest=read('asset_manifest.json')
assert manifest['receipt']['ready'] and sa.digest(R/'hotel-draft.mp4')==read('renders/direction/draft-source.json')['draft']
for p,h in manifest['verified'].items():assert sa.digest(Path(p))==h,p
files,art=manifest['bindings'],manifest['visuals']
import numpy as np
Q=D/'kit'
files=dict(files)
for k,v in read('reframe/inputs.json').items():
 assert sa.digest(Path(v['vault']))==sa.digest(Path(v['path']))==v['sha256']
 files[k]=v['vault']
W=720
# Map original blocking to a longer cut without stretching attack sounds.
old=[0,18,30,82,92,120,142,186,216,270,294,314,336,354,374,420,444,504,512,537,576,600,622,645,669,681,689,718,750,770,795,885,915,930,960,977,991,1012,1038,1050,1056,1075,1104,1140]
new=[0,30,47,104,114,154,186,242,285,345,378,405,436,465,489,545,576,648,662,694,753,790,818,851,883,895,912,948,985,1013,1041,1131,1165,1184,1227,1252,1276,1306,1332,1365,1386,1419,1458,1500]
N=1590
def at(f):return int(round(np.interp(f,old,new)))
def soundtrack():
 for spec in read('kit/user-files.json').values():assert sa.digest(Path(spec['path']))==spec['sha256']
 x=np.zeros(N*1600);seq=[]
 for c in read('audio_cue_sheet.json')['cues']:
  with wave.open(c['path']) as w:
   a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
  u=at(c['start_frame']);v=u*1600
  x[v:v+len(a)]+=a
  seq.append(dict(id=c['id'],frame=u,end=u+len(a)//1600,source=c['path']))
 def effect(name,start,left,right,level,speed=1):
  path=Q/(name+'.wav')
  with wave.open(str(path)) as w:
   assert w.getframerate()==48000 and w.getnchannels()==1
   a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)[round(left*48000):round(right*48000)]
  a-=np.mean(a)
  a=np.interp(np.arange(0,len(a),speed),np.arange(len(a)),a)
  a*=level/np.max(abs(a))
  a[:320]*=np.linspace(0,1,320);a[-1600:]*=np.linspace(1,0,1600)
  v=start*1600;x[v:v+len(a)]+=a
  seq.append(dict(id=name,frame=start,end=start+len(a)/1600,source=path.as_posix(),sha256=sa.digest(path),trim=[left,right],speed=speed,gain=level))
 effect('eyes',141,1.27,1.57,.25)
 effect('gulp',256,.05,.93,.50,1.11)
 effect('huh',713,3.39,3.84,.42,1.09)
 effect('crowd',1196,4.26,5.19,.23)
 effect('gulp',1425,.05,.94,.41,1.18)
 effect('hehe',1466,3.45,7.48,.60)
 with wave.open(str(Q/'mix.wav'),'wb') as w:
  w.setparams((1,2,48000,0,'NONE',''));w.writeframes(np.rint(.72*np.tanh(x*2.34)*32767).astype('<i2').tobytes())
 dump('kit/timing.json',dict(frames=N,fps=30,clock=list(zip(old,new)),cues=seq,scenes=[at(i) for i in [0,120,270,420,600,750,930,1050]]+[N]))
S=W/540
@functools.lru_cache(120)
def src(k):
 a=Image.open(files[k] if k in files else art[k]['path']).convert('RGBA')
 if k=='cabinet':
  from PIL import ImageDraw
  dr=ImageDraw.Draw(a)
  for i in range(4):
   top=157+i*126
   dr.rectangle((64,top,811,top+105),fill='#382133')
   cup=src('plred').resize((103,105),Image.Resampling.LANCZOS)
   for j in range(5):a.alpha_composite(cup,(96+j*145,top))
 if k in ['0look-up','0look-down','0hug']:
  x={'0look-up':99,'0look-down':84,'0hug':78}[k]
  a.paste(src('cabinet').crop((61,154,814,642)).resize((149,72)),(x,261))
 return a
# Locally attached badges, centres in native cel pixels. Keep lettering upright when a cel faces left.
badges={
 '0alarm':(186,322,36),'0disbelief':(184,326,36),'0dread':(171,331,35),
 '0hope':(189,309,41),'0deflation':(188,301,34),'0resolve':(224,259,24),
 '0desperation':(158,346,32),'0relief':(165,316,40),'0pull':(116,337,29),'0crash':(138,394,28),
 '3mischief':(210,242,26),'3snicker':(186,245,24),'3laughter':(207,217,23),
 '5anticipation':(166,268,38),'5laughter':(185,316,32),
 '7pleasure':(223,279,35),'7realization':(213,280,35),'7deadpan':(204,261,29),'7pucker':(602,776,80),
 '2sly-focus':(263,249,36),'2curiosity':(244,246,29),'4amusement':(176,265,36),
 '1delight':(219,227,37),'1unease':(202,254,26)}
teams={'0':'united','1':'united','2':'arsenal','3':'arsenal','4':'city','5':'city','7':'nassr'}
for name in ['7pucker','nassr']:files[name]=(D/'kit'/(name+'.png')).as_posix()
@functools.lru_cache(120)
def badge(k,mirror):
 a=src(k).copy()
 if mirror:a=a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 if k in badges:
  x,y,w=badges[k]
  if mirror:x=a.width-x
  b=src(teams[k[0]])
  b=b.crop(b.getchannel('A').point(lambda z:255 if z>120 else 0).getbbox())
  a.alpha_composite(b.resize((w,w),Image.Resampling.LANCZOS),(x-w//2,y-w//2))
 return a

@functools.lru_cache(80)
def sized(k,w,mirror=False):
 a=badge(k,mirror) if k in badges or mirror else src(k)
 return a.resize((w,round(a.height*w/a.width)),Image.Resampling.BICUBIC)
def draw(f,clock=0):
 im=Image.new('RGB',(W,1280),'#140e1d')
 def t(a,b):return max(0,min(1,(f-a)/(b-a)))
 def ease(a,b):return .5-.5*cos(pi*t(a,b))
 def hit(a,n=9):return sin(pi*t(a,a+n))
 def cam(z=1,x=270,y=480):
  nonlocal Z,X,Y
  Z=z*S;X=360-x*Z;Y=640-y*Z
 Z=X=Y=0
 cam()
 def put(k,x=0,y=0,q=1,r=0,mirror=False):
  a=src(k)
  w=q if k in files else a.width*q/2
  u,v=(.5,.5) if k in files else (art[k]['origin'][0]/a.width,art[k]['origin'][1]/a.height)
  b=sized(k,max(1,round(w*Z)),mirror)
  dx=(.5-u)*b.width;dy=(.5-v)*b.height
  if r:
   b=b.rotate(-r,resample=Image.Resampling.BICUBIC,expand=True)
   c=cos(r*pi/180);s=sin(r*pi/180);dx,dy=dx*c-dy*s,dx*s+dy*c
  im.paste(b,(round(X+x*Z+dx-b.width/2),round(Y+y*Z+dy-b.height/2)),b)

 def actor(k,x,ground,h,rot=0,mirror=False,shadow=True):
  a=src(k);w=h*a.width/a.height
  top=a.getchannel('A').point(lambda z:255 if z>90 else 0).getbbox()[3]
  if shadow:put('floor_shadow',x,ground,w*.0036)
  put(k,x,ground-h*(top/a.height-.5),w,rot,mirror)
 def cellar():
  put('cellar');put('frost_pipe');put('cracks')
 def suite():
  put('suite');put('velvet');put('football_tree',57,381,.50);put('suite_sign',270,87,.82);put('arsenal',126,90,58)
 def crest(x,y,w):put('united',x,y,w)
 if f<120:
  p=ease(30,59);j=hit(82,10)
  cam(1+.018*ease(0,18)+.04*ease(92,110),270,480+12*j)
  put('lift');put('fairy_lights');put('jambs')
  put('letter_strip',283,99,.83);put('lion',126,102,66)
  put('counter_'+str(15+int(5*t(40,78))),285,178,1+.07*hit(78))
  put('arsenal',60,376,61);crest(60,610,63)
  put('score_'+str(int(f>=18)),80,492,.74+.06*hit(18))
  actor('2sly-focus',265-31*ease(5,18)+12*ease(26,40),795,563,0)
  g=843+7*j
  actor('0alarm' if f<92 else '0disbelief',392,g,465+14*hit(92))
  if f<92:put('cake',392,605-312*p+137*t(81,92)**2,.86,7*sin(.22*f)*p)
  if 30<=f<49:put('fray',436,220-130*ease(30,49),1)
 elif f<270:
  z=ease(183,211)
  cam(1+.048*ease(120,176)+.025*ease(215,265),270,480)
  cellar();put('candle',63,758,.75)
  if f<186:
   actor('1cold',211,795-26*hit(146,13),507,-5*hit(146,13))
   actor('0dread',405,790,412)
   put('rat',-38+650*t(134,183),865-13*hit(150,20),1.09)
  else:
   actor('0dread',146,796,492)
   put('last_guest',388,639,.78);put('calendar',365,284,.88+.17*ease(209,225),-4)
   crest(386,502,35)
 elif f<420:
  cam(1+.038*ease(290,341),270,480)
  suite()
  actor('2curiosity' if f<336 else '2sly-focus',159+43*ease(310,336),397,279,0,True)
  if f>=270:actor('3mischief' if f<354 else '3snicker',420-72*ease(294,330),397,280)
  if 270<=f<354:put('box',376-72*ease(294,330),262,.48)
  if f>=354:
   put('box',304-31*ease(354,380),262+722*t(354,420)**1.55,.48+.09*ease(354,364),166*t(354,420))
  if f>=270:
   actor('4amusement',94,655,235,4*hit(378),True)
   actor('5anticipation' if f<392 else '5laughter',447,655,239,-5*hit(392),True)
  put('balcony');put('city',453,846,88);put('plblue',95,853,95)
 elif f<600:
  if f>=576:
   cam(1.07,270,454);suite()
   actor('4amusement',123,655,235,0,True);actor('5laughter',417,655,239,0,True)
   actor('2laughter',146,398,244,-9*hit(577));actor('3laughter',391,398,226,7*hit(581));put('balcony');put('city',453,846,88);put('plblue',95,853,95)
  else:
   cam(1+.05*ease(443,464)+.03*ease(537,559),270,480+30*ease(525,548))
   cellar()
   hop=hit(476,12)+hit(489,13)
   actor('1delight' if 476<=f<504 else '1unease',410,799-69*hop,340,8*hop)
   actor('0hope' if 449<=f<504 else '0deflation' if f>=537 else '0alarm',139,793,398)
   if 444<=f<504:
    put('fantasy',8,-201)
    for j in range(3):
     if 445+j*11<=f<455+j*11:put('point',169+j*98,309,1+.28*hit(445+j*11))
   if f<512:put('box',260,769-33*hit(420,13),.81,-9*hit(420))
   else:
    put('torn_box',220,846,.63,-7*hit(512))
    put('ladder_folded' if f<537 else 'ladder',287,809-73*hit(512,24),.80,-58*(1-ease(512,537))+12*hit(537))
 elif f<622:
  cellar();actor('0resolve',137,805,514);put('phone_sos',386,484-10*hit(602),.94,-4);crest(383,196,95)
 elif f<750:
  cam(1+.05*ease(645,666),270,480)
  put('dining');crest(133,153,124);put('fa',231,268,113);put('euro',317,265,116)
  if f<689:put('hairdryer',435,259,.86)
  put('table',0,66)
  if f<645:put('phone_table',268,461,1.3);crest(267,132,90)
  else:
   actor('6shock' if f<689 else '6resolve',168 if f<689 else 311+456*t(703,747)**1.7,671-18*abs(sin(f*.35))*(f>=689),356)
   if f<681:put('cup',147+37*t(669,681),799+52*t(669,681)**2,1,122*t(669,681))
   else:put('shards',175,873,1+.11*hit(681))
   put('napkin',363+264*t(718,746),797-310*t(718,746),1,395*t(718,746))
 elif f<795:
  put('roof');put('shaft_mask');put('snow',0,34*sin(f/18))
  x=-77*(1-ease(750,764))
  put('6urgency',175+x,215,173,-4);put('8focus',322+x,210,194,6)
  put('sleigh',248+x,357,1.09,-3)
  if f>=770:
   put('rescue_line',337,344,max(.01,t(770,795)));put('loop',337,344+485*t(770,795))
 elif f<930:
  put('shaft')
  for i,at0 in enumerate([808,834,860,885]):
   y=128+(f-at0)*27 if i!=3 else 128+min(0,(f-at0)*27)
   if -60<y<1020:put('floor_'+str(20-i),0,y)
  y=43*(1-ease(795,829))+13*hit(915,10)
  put('rope',235,y-60,.91)
  put('1worry',235,339+y,196)
  if f<890:put('0pull',229,663+y,242)
  else:put('0relief',297,659+y,242)
  put('loop',252,732+y,1)
 elif f<977:
  put('shaft');put('floor_17',0,108);put('rope',268,-212)
  put('1worry',268,295,183)
  put('cabinet',270,653,.96+.03*ease(944,959))
  if f>=960:put('6alarm',115,290,170+12*hit(960),-6)
 elif f<1012:
  cam(1+.065*ease(991,1008),270,480)
  put('shaft');put('floor_17',0,132);put('rope',270,-305)
  put('0look-up' if f<987 else '0look-down' if f<991 else '0hug',270,520+9*hit(991),422)
 elif f<1038:
  y=85*t(1012,1038)**2
  put('shaft')
  for i in range(4):put('floor_'+str(17+i),0,145+i*655-1970*t(1012,1038)**1.4)
  put('rope',270,-463-270*t(1012,1020));put('rescue_line',270,212+y,.68)
  put('1worry',270,347+y,163);put('0hug',270,646+y,240,-12*t(1012,1038))
  if f<1021:put('snap',268,171,1.05+hit(1012)*.32)
 elif f<1050:
  cam(1.03,270,480+12*sin((f-1038)*2)*(1-t(1038,1048)))
  cellar();put('floor_20',0,218);actor('0crash',128,785,379);actor('1unease',383,610,245);put('cabinet',377,737,.60,8)
 elif f<1056:
  cellar();actor('0desperation',260,831,585);put('call_tile',271,184,1.35)
 elif f<1137:
  zoom=.18*(.5-.5*cos(pi*max(0,min(1,(clock-1462)/66))))
  cam(1+.024*ease(1075,1083)+zoom,270-75*zoom,480+145*zoom)
  put('lounge');put('sofa');put('table_screen',339,186,1+.04*hit(1075));put('lion',136,181,90)
  k='7pleasure' if f<1078 else '7realization' if f<1104 else '7deadpan'
  if 1547<=clock<1581:k='7pucker'
  actor(k,139 if k!='7pucker' else 135,834,499 if k!='7pucker' else 507,0,True)
  put('phone_calling' if f<1075 else 'phone_table' if f<1104 else 'phone_plane',396,558,.84+.06*ease(1104,1130)+.05*hit(1104),3-3*ease(1104,1121))
 return im
def strip(frameids,label):
 a=Image.new('RGB',(180*5,320*((len(frameids)+4)//5)))
 for i,f in enumerate(frameids):a.paste(draw(f).resize((180,320)),(180*(i%5),320*(i//5)))
 a.save(R/(label+'.jpg'),quality=92)
if __name__=='__main__':
 if len(sys.argv)==1:
  soundtrack()
  strip([18,72,96,159,227,344,381,472,546,590,610,652,703,777,808,904,964,994,1016,1044,1053,1066,1081,1119,115],'kit-test')
 else:
  soundtrack()
  out=R/'hotel-jerseys.mp4'
  args=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','30','-i','pipe:0','-i',str(D/'kit/mix.wav'),'-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
  proc=sp.Popen(args,stdin=sp.PIPE)
  try:
   for f in range(N):
    u=float(np.interp(f,new,old)) if f<1458 else min(1134,1104+(f-1458)*.68) if f<1587 else 1139;pic=draw(u,f)
    if f==1546:hold=pic.copy()
    if 1547<=f<1581:
     # Freeze the rest of the shot, including the phone grip, at the last pre-call frame.
     locked=hold.copy()
     for box in [(294,622,391,689),(266,627,294,689),(247,634,266,689),(174,643,247,689)]:
      locked.paste(pic.crop(box),box)
     pic=locked
    for cut in [120,186,270,420,576,600,622,750,795,930,977,1050,1056]:
     delta=at(cut)-f
     if 0<delta<=7:
      # Short eased optical dissolve between locations, retain hard impact cuts.
      pic=Image.blend(pic,draw(cut),.5+.5*cos(pi*delta/8))
    proc.stdin.write(pic.tobytes())
    if f%180==0:print(f,flush=True)
  finally:proc.stdin.close()
  assert proc.wait()==0
  probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out)]))
  v,a=probe['streams']
  assert (v['width'],v['height'],v['nb_frames'],v['r_frame_rate'],a['codec_name'])==(720,1280,str(N),'30/1','aac')
  sp.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
  dump('renders/direction/jersey-source.json',dict(draft=sa.digest(out),streams=probe['streams'],private=True,final_authorized=False,recipe=args,files={p:sa.digest(D/p) for p in ['jersey.py','kit/user-files.json','kit/7pucker.png','kit/nassr.png','wide.py','reframe/inputs.json','kit/timing.json','edit.py','intake.py','asset_manifest.json','cast/emotion-chart.json','asset_plan.json','kit/mix.wav','audio_cue_sheet.json']}))
  print('Decoded',out)




