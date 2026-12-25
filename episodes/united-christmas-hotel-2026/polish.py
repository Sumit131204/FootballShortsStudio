from intake import *
from math import sin,cos,pi
import subprocess as sp,functools
from PIL import Image
manifest=read('asset_manifest.json')
assert manifest['receipt']['ready'] and sa.digest(R/'hotel-draft.mp4')==read('renders/direction/draft-source.json')['draft']
for p,h in manifest['verified'].items():assert sa.digest(Path(p))==h,p
files,art=manifest['bindings'],manifest['visuals']
W=720
S=W/540
@functools.lru_cache(120)
def src(k):
 a=Image.open(files[k] if k in files else art[k]['path']).convert('RGBA')
 # Composite the established prop through the wooden window, clipping behind the two hands.
 if k in ('0look-up','0look-down','0hug'):
  from PIL import ImageDraw
  sx={'0look-up':0,'0look-down':-10,'0hug':-1}[k]
  left=195+sx;top=438
  b=src('cabinet').crop((54,148,824,668)).resize((319,161))
  mask=Image.new('L',b.size,255)
  if k=='0hug':
   dr=ImageDraw.Draw(mask)
   dr.polygon([(0,105),(82,134),(145,161),(0,161)],fill=0)
   dr.polygon([(319,93),(284,102),(238,118),(153,161),(319,161)],fill=0)
  a.paste(b,(left,top),mask)
 return a
@functools.lru_cache(80)
def sized(k,w):
 a=src(k)
 return a.resize((w,round(a.height*w/a.width)),Image.Resampling.BICUBIC)
def draw(f):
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
  b=sized(k,max(1,round(w*Z)))
  if mirror:b=b.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  dx=(.5-u)*b.width;dy=(.5-v)*b.height
  if r:
   b=b.rotate(-r,resample=Image.Resampling.BICUBIC,expand=True)
   c=cos(r*pi/180);s=sin(r*pi/180);dx,dy=dx*c-dy*s,dx*s+dy*c
  im.paste(b,(round(X+x*Z+dx-b.width/2),round(Y+y*Z+dy-b.height/2)),b)
 def cellar():
  put('cellar');put('frost_pipe');put('cracks');put('last_guest',414,635,.79);put('calendar',380,294,.88,-5);put('candle',103,747,.97)
 def suite():
  put('suite');put('velvet');put('football_tree',84,394,.73);put('suite_sign',258,149)
 if 930<=f<1050:
  dy=850*t(1012,1038)**2
  if f<977:
   p=ease(930,945)
   cam(1+.1*p,270,440+70*p)
   put('shaft');put('floor_17',0,130)
   put('rope',268,-212)
   put('1worry',314,313,211)
   put('cabinet',270,645,.97)
   if f>=960:put('6alarm',132,307,202+18*hit(960),-8)
  elif f<1012:
   cam(1.08+.14*ease(991,1008),270,477)
   put('shaft');put('floor_17',0,148);put('rope',270,-304)
   put('0look-up' if f<987 else '0look-down' if f<991 else '0hug',270,507+11*hit(991),535)
  elif f<1038:
   put('shaft')
   for i in range(4):put('floor_'+str(17+i),0,145+i*655-1970*t(1012,1038)**1.4)
   put('rope',270,-455-300*t(1012,1020));put('rescue_line',270,231+dy*.57,.69)
   put('1effort',213,333+dy*.57,207,10)
   put('0hug',270,585+dy*.57,360,-21*t(1012,1038))
   if f<1021:put('snap',268,205,1.25+hit(1012)*.6)
  else:
   cam(1.09,270,480+22*sin((f-1038)*2)*(1-t(1038,1048)))
   cellar();put('floor_20',0,215);put('1unease',418,580,206,8);put('0dread',229,480,316,-13);put('cabinet',260,721,.68,6)
 elif f<120:
  h=hit(82,10)
  cam(1.03+.06*ease(0,18)+.32*ease(92,99),270+24*ease(28,44),466-33*ease(23,50)+70*ease(81,94)+h*22)
  put('lift');put('fairy_lights');put('jambs')
  put('counter_'+str(15+int(5*t(40,78))),285,172,1+.08*hit(78))
  put('letter_strip',285,102,.76)
  if f<37:
   put('2sly-focus',266-20*ease(7,18),494,248,0)
  if f<37:put('score_'+str(int(f>=18)),92,534,.81+.11*hit(18))
  y=644+103*ease(30,56)+22*h
  put('0alarm' if f<92 else '0disbelief',367-68*ease(29,43),y,(302+105*ease(29,43)) if f<92 else 536+24*hit(92))
  if f<92:
   put('cake',367-68*ease(29,43),y+57-456*ease(30,61)+243*t(81,92)**2,.88,10*sin(f*.23)*t(30,51))
  
  if 30<=f<49:put('fray',436,230-150*ease(31,49),1)
  if 92<=f<99:put('icing',307,548+65*t(92,99),1.5)
 elif f<270:
  z=ease(185,201);a=ease(211,224)
  cam(1+.2*z+(.95+.12*ease(225,263))*a,270+40*z+53*a,480+35*z-201*a)
  if f<186:
   put('cellar');put('frost_pipe');put('cracks');put('candle',103,747,.97)
  else:cellar()
  if f<186:
   put('floor_shadow',166,792,.94);put('1unease',166,622-22*hit(147),357,6*hit(146));put('blanket',164,662-30*ease(149,168),.88)
   put('rat',-30+665*t(141,174),837-9*hit(147),1)
  else:put('0dread',192,800-18*ease(192,216),391,-4)
  if f<133:
   put('doors',-400*ease(120,133),0)
 elif f<420:
  if f<374:
   cam(1.05+.13*ease(292,325),270,440+80*ease(355,374))
   suite()
   put('2curiosity' if f<336 else '2sly-focus',147+55*ease(327,338),287+45*(1-ease(288,302)),236,0,True)
   if f>=307:
    put('3mischief' if f<354 else '3snicker',479-75*ease(307,324)-28*ease(327,338),296,219)
   if f>=314:
    put('box',418-76*ease(307,324)-28*ease(327,338)-40*ease(354,365),341+113*t(354,374)**1.6,.68,26*t(354,374))
   put('balcony')
   if f<292:put('floor_'+str(20-int(3*t(270,291))),0,20+940*t(270,292))
  else:
   cam(1.09,270,520+32*ease(378,409))
   suite()
   put('2sly-focus',202,287,236,0,True);put('3snicker',376,296,219)
   put('4amusement',123,546+8*sin(f*1.2)*t(378,382),219,6*hit(378),True)
   put('5anticipation' if f<392 else '5laughter',417,548+10*sin(f*.92)*t(387,392),215,-8*hit(387),True)
   put('balcony');put('box',274,454+623*t(374,418)**1.38,.68,26+199*t(374,418))
 elif f<576:
  cam(1+.11*ease(443,464)+.15*ease(534,562),270-15*ease(532,563),480+115*ease(515,550))
  put('cellar');put('frost_pipe');put('cracks')
  hop=hit(476,12)+hit(489,13)
  put('floor_shadow',403,787,1-.21*hop)
  put('1delight' if 476<=f<504 else '1unease',412,633-87*hop,300,12*hop)
  put('0hope' if 449<=f<504 else '0deflation' if f>=537 else '0alarm',151,621-7*ease(444,465)+36*ease(502,510),282)
  if 444<=f<504:
   put('fantasy',8,-128)
   for j in range(3):
    if 445+j*11<=f<455+j*11:put('point',169+j*98,382,1+.28*hit(445+j*11))
  if f<512:put('box',172,747-33*hit(420,13),1,-9*hit(420))
  else:
   put('torn_box',145,791,.89,-7*hit(512))
   put('ladder_folded' if f<537 else 'ladder',300,809-73*hit(512,24),.83,-63*(1-ease(512,537))+12*hit(537))
 elif f<600:
  cam(1.11,270,404);suite()
  put('2laughter',154,304+11*sin(f*1.2),266,-9*hit(577))
  put('3laughter',387,308+11*sin(f*.98),248,9*hit(581))
 elif f<622:
  cellar();put('0resolve',196,735,505);put('phone_sos',388,394-20*hit(602),1.08,-5)
 elif f<750:
  cam(1+.09*ease(645,661),270,480)
  put('dining');put('team_photo',174,175,.92,-3)
  if f<689:put('hairdryer',393,241)
  if f<645:put('phone_table',278,471,1.55)
  else:
   if f<689:put('6shock',223,487+23*hit(650),369)
   else:put('6resolve',250+510*t(696,745)**1.6,416+87*ease(689,699)-17*abs(sin(f*.39)),378,-5)
   put('table')
   if f<681:put('cup',147+37*t(669,681),735+74*t(669,681)**2,1,122*t(669,681))
   else:put('shards',175,837,1+.11*hit(681))
   put('napkin',363+264*t(718,746),732-310*t(718,746),1,395*t(718,746))
 elif f<930:
  if f<795:
   cam(1.02,270,480)
   put('roof');put('shaft_mask');put('snow',0,36*sin(f/18))
   x=-306*(1-ease(745,764))
   put('6urgency',143+x,237,181,-4)
   put('8focus',292+x,232,207,6)
   put('sleigh',226+x,356,.99,-3)
   if f>=770:
    put('rescue_line',327,344,max(.01,t(770,795)));put('loop',327,344+485*t(770,795),1)
  else:
   p=ease(795,822);j=hit(915,10)
   cam(1+.11*ease(886,905),270,480-13*j)
   put('shaft')
   for i,at in enumerate([808,834,860,885]):
    y=148+(f-at)*29 if i!=3 else 148+min(0,(f-at)*29)
    if -60<y<1020:put('floor_'+str(20-i),0,y)
   y=164-164*p+15*j
   put('rope',205,y-80,.85)
   put('rescue_line',205,y+453,.64,-17) if f<890 else put('rescue_line',205,y+453,.148,-74)
   put('1effort',153,353+y,277,-9)
   put('0relief' if f>=890 else '0dread',363,624+y,296)
   put('loop',338,746+y,1.3)
 elif f<1056:
  cellar();put('0desperation',267,696,534);put('call_tile',295,246,1.34+.11*hit(1049,7))
 elif f<1137:
  cam(1+.09*ease(1075,1083)+.025*ease(1056,1073),270,480)
  put('lounge');put('sofa');put('table_screen',343,223,.96+.06*hit(1075))
  k='7pleasure' if f<1078 else '7realization' if f<1104 else '7deadpan'
  put(k,210,747+9*hit(1104),465)
  put('phone_calling' if f<1075 else 'phone_table' if f<1104 else 'phone_plane',394-10*ease(1111,1134),537-19*ease(1111,1134),.8+.09*ease(1104,1130)+.07*hit(1104),6-6*ease(1104,1121))

 return im
def strip(frameids,label):
 a=Image.new('RGB',(180*5,320*((len(frameids)+4)//5)))
 for i,f in enumerate(frameids):a.paste(draw(f).resize((180,320)),(180*(i%5),320*(i//5)))
 a.save(R/(label+'.jpg'),quality=92)
if __name__=='__main__':
 if len(sys.argv)==1:
  strip([18,91,216,336,355,373,374,394,410,419,548,677,691,781,795,896,960,1018,1077,1104],'polish-test')
 else:
  out=R/'hotel-checked.mp4'
  args=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','30','-i','pipe:0','-i',str(D/'audio/master_mix.wav'),'-c:v','libx264','-preset','veryfast','-crf','16','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
  proc=sp.Popen(args,stdin=sp.PIPE)
  try:
   for f in range(1140):
    proc.stdin.write(draw(f).tobytes())
    if f%180==0:print(f,flush=True)
  finally:proc.stdin.close()
  assert proc.wait()==0
  probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out)]))
  v,a=probe['streams']
  assert (v['width'],v['height'],v['nb_frames'],v['r_frame_rate'],a['codec_name'])==(720,1280,'1140','30/1','aac')
  sp.run(['ffmpeg','-v','error','-xerror','-i',str(out),'-f','null','-'],check=True)
  dump('renders/direction/checked-source.json',dict(draft=sa.digest(out),streams=probe['streams'],private=True,final_authorized=False,recipe=args,files={p:sa.digest(D/p) for p in ['polish.py','edit.py','intake.py','asset_manifest.json','cast/emotion-chart.json','asset_plan.json','audio/master_mix.wav','audio_cue_sheet.json']}))
  print('Decoded',out)


