from pathlib import Path
from functools import lru_cache
import math,json,sys,subprocess
from PIL import Image, ImageDraw
import numpy as np
D=Path(__file__).resolve().parent
R=D/'renders'
V=json.loads((D/'visual-layout.json').read_text())
B=json.loads((D/'cast/private-bindings.json').read_text())
S=2/3
@lru_cache(None)
def art(path,w,h):
 return Image.open(path).convert('RGBA').resize((round(w*S),round(h*S)),Image.Resampling.LANCZOS)
def place(im,img,x,y):
 im.paste(img,(round(x*S),round(y*S)),img)
def prop(im,k,x=None):
 a,b,w,h=V['layout'][k]
 place(im,art(V['assets'][k]['path'],w,h),a if x is None else x,b)
back=Image.new('RGB',(720,1280))
for k in list(V['layout'])[:5]:prop(back,k)
extension=back.crop((440,0,720,1280)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
for j in range(280):
 extension.paste(extension.crop((j,985,j+1,1280)),(j,985+round(j*.32)))
def smooth(f,a,b):
 t=min(1,max(0,(f-a)/(b-a)))
 return t*t*(3-2*t)
@lru_cache(None)
def actor(i,n,h):
 p=list(B['keys'].values())[i][str(n)]['pose']['path']
 w,r=Image.open(p).size
 return art(p,round(w*h/r),h)
def frame(f,wide=False):
 im=back.copy()
 if 420<=f<545:
  im=Image.new('RGB',(1000,1280))
  im.paste(back)
  im.paste(extension,(720,0))
 def u(a,b):return smooth(f,a,b)
 def pulse(t,d=6):return max(0,1-abs(f-t)/d)
 def shadow(x,y,w,h):
  z=Image.new('RGBA',(round(w*S),round(h*S)))
  ImageDraw.Draw(z).ellipse((0,0,z.width-1,z.height-1),fill=(25,19,32,105))
  place(im,z,x-w/2,y-h/2)
 def draw(i,n,x,y,h,ax=.5,ay=1,angle=0):
  a=actor(i,n,h)
  if angle:a=a.rotate(angle,Image.Resampling.BICUBIC,center=(ax*a.width,ay*a.height))
  place(im,a,x-a.width*ax/S,y-a.height*ay/S)
 s,c,r,l=[max((t,n) for t,n in seq if t<=f)[1] for seq in B['timeline']]
 draw(2,r,123,950-9*pulse(708),490,angle=-3*u(45,52)+3*u(166,171))
 if not 420<=f<510:draw(3,l,359,952-10*pulse(747),504,angle=2*pulse(553))
 for k in ('bucket_pair','cushion_edge'):prop(im,k)
 for k in ('stud_contact','match_boots'):prop(im,k,53-57*u(118,146))
 if 515<=f<532:s=3
 if s in (5,10) or 449<=f<462:
  kick=s==5 or 449<=f<462
  if kick:s=5
  h=655 if kick else 700
  a=actor(0,s,h)
  x,y=(24,785) if kick else (45,749)
  kx,ky=(.645,.72) if kick else (.64,.736)
  px,py=round(a.width*kx),round(a.height*ky)
  leg=a.crop((px-8,py-68,a.width,a.height))
  body=a.copy()
  body.paste((0,0,0,0),(px+7,py-68,a.width,a.height))
  place(im,body,x,y)
  pad=Image.new('RGBA',(450,450))
  pad.paste(leg,(217,157))
  angle=52+40*(1-u(453,462))+12*u(462,489) if kick else 66+20*(1-u(11,18))
  place(im,pad.rotate(-angle,Image.Resampling.BICUBIC,center=(225,225)),x+(px-225)/S,y+(py-225)/S)
 elif s==2:draw(0,s,107,1110,679,.04,.73)
 else:draw(0,s,333,1430-12*pulse(745)-9*pulse(754),735,angle=2*pulse(196)+2*pulse(747)-2*pulse(754)-3*pulse(449))
 bx=643+145*(1-u(0,12))+float(np.interp(f,[462,470,482,503],[0,277,686,1145]))
 by=1441-55*u(462,482)
 if f<504:
  shadow(bx,by+64,150,29)
  ball=art(V['assets']['winter_matchball']['path'],136,136).rotate(-(bx-643)*.84,Image.Resampling.BICUBIC)
  place(im,ball,bx-68,by-68)
 cx=795+148*u(404,437)*(1-u(510,545))
 if c in (8,13,9,7):
  delta=100 if c==9 else (246 if c==7 else (264 if c==13 else 258)-150*u(672,699))
  for side in [-1,1]:shadow(cx+side*delta,1572,191,36)
 elif c==1:shadow(797,1530,207,35)
 elif c==12:shadow(932+107*u(405,437),1577,175,39)
 else:shadow(799,1565,260,36)
 if c==1:
  a=actor(1,1,1030);b=a.copy()
  m=round(a.height*.774)
  b.paste((0,0,0,0),(0,m,a.width//2,a.height))
  place(im,b,674-.19*a.width/S,503)
  place(im,a.crop((0,m-11,a.width//2,a.height)),674-.19*a.width/S,503+(m-11)/S-69*(1-u(3,12))+4*pulse(13))
 elif c==10:draw(1,c,140-57*u(118,146),1120,989,.075,.506)
 elif c==11:draw(1,c,145,1233-50*(1-pulse(160,8)-pulse(176,8)),1006,.072,.65)
 elif c==12:draw(1,c,839+107*u(405,437),1580,1030,angle=-3*pulse(423,14))
 elif c in (8,13):
  a=actor(1,c,1000)
  t=u(672,699)
  if t:
   # Rotate each leg around the hip. The feet trace opposing arcs.
   y=round(.626*a.height);m=a.width//2
   place(im,a.crop((0,0,a.width,y)),795-m/S,580)
   for side in [-1,1]:
    limb=a.crop((m+min(side,0)*m,y,m+max(side,0)*m,a.height))
    pad=Image.new('RGBA',(m*2,limb.height+100))
    pad.paste(limb,(m if side>0 else 0,0))
    pad=pad.rotate(-side*22*t,Image.Resampling.BICUBIC,center=(m+side*40,0))
    place(im,pad,795-m/S,575+y/S-32*t)
  else:draw(1,c,795+148*u(404,437)*(1-u(510,545)),1580,1000)
  if 471<=f<504:place(im,ball,bx-68,by-68)
 elif c==9:draw(1,c,795,1580,1000)
 else:draw(1,c,795,1580,1000,angle=2*pulse(549))
 if wide:return im
 # lens width, horizontal centre, vertical centre
 if f<48:cam=(788-40*pulse(13),526,1250)
 elif f<90:cam=(1050,534,910)
 elif f<190:cam=(774,387,981)
 elif f<210:cam=(1010,530,948)
 elif f<266:cam=(550-67*u(222,255),319+41*u(226,246),937)
 elif f<300:cam=(391,333,924)
 elif f<420:cam=(1080-65*u(324,375),540,922)
 elif f<510:cam=(580+158*u(429,458),753+186*u(462,470)+190*u(470,486),1390-240*u(429,458))
 elif f<545:cam=(1080,540+110*(1-u(510,545)),960)
 elif f<571:cam=(834,657,900)
 elif f<630:cam=(957,558,867)
 elif f<666:cam=(1040,548,960)
 elif f<708:cam=(528,796,1407)
 else:cam=(1052-90*u(741,757),540-18*u(741,757),956-25*u(741,757))
 w,x,y=cam;w=round(w*S);h=round(w*16/9)
 x=max(0,min(im.width-w,round(x*S-w/2)));y=max(0,min(1280-h,round(y*S-h/2)))
 return im.crop((x,y,x+w,y+h)).resize((720,1280),Image.Resampling.BICUBIC)
def grid(fs,name,wide=False):
 out=Image.new('RGB',(180*min(5,len(fs)),320*math.ceil(len(fs)/5)))
 for i,f in enumerate(fs):out.paste(frame(f,wide).resize((180,320)),(180*(i%5),320*(i//5)))
 out.save(D/(name+'.jpg'),quality=92)
def encode(path,start,end,mix=False):
 path.parent.mkdir(parents=True,exist_ok=True)
 args=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','30','-i','pipe:0']
 if mix:args+=['-i',str(D/'audio/dugout-polish.wav'),'-c:a','aac','-b:a','192k']
 p=subprocess.Popen(args+['-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
 for f in range(start,end):p.stdin.write(frame(f).tobytes())
 p.stdin.close()
 if p.wait():raise RuntimeError(path)
ranges=[(0,32),(94,182),(216,279),(320,406),(420,505),(515,582),(665,758)]
if __name__=='__main__':
 if sys.argv[1]=='tests':
  for i,(a,b) in enumerate(ranges,1):
   if len(sys.argv)==2 or str(i) in sys.argv[2:]:encode(R/'polish-tests'/f'contact_S{i:02}.mp4',a,b)
 elif sys.argv[1]=='draft':
  sys.path.insert(0,'scripts')
  import story_assets as sa
  sa.verify_handoff(D,'B')
  if not sa.compile_assets(D.name)['ready']:raise RuntimeError('live asset review')
  encode(R/'direction/draft-checked.mp4',0,780,True)
 else:grid([int(x) for x in sys.argv[2:]],'polish-check',sys.argv[1]=='wide')



