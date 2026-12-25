from pathlib import Path
import sys,json,hashlib,wave
import numpy as np
A=Path(__file__).resolve().parent
D=A.parent
root=D.parents[1]
def rel(p):return p.relative_to(root).as_posix()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.write_text(json.dumps(x,indent=2),encoding='utf8')
def wav(p,x):
 p.parent.mkdir(exist_ok=True,parents=True)
 assert np.max(np.abs(x))<1
 with wave.open(str(p),'wb') as w:
  w.setparams((1,2,48000,0,'NONE',''));w.writeframes(np.rint(x*32767).astype('<i2').tobytes())
def load(p):
 with wave.open(str(p),'rb') as w:
  assert w.getsampwidth()==2
  a=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels()).mean(1)/32768
  return np.interp(np.arange(0,len(a),w.getframerate()/48000),np.arange(len(a)),a)
L=root/'episodes/both-feet-on-the-floor/audio/laughter'
R=read(root/'assets/sound-effects/cartoon-reactions/effects.json')
O={int(p.name.split('-')[1][:-1]):p for p in (A/'originals').glob('*.wav')}
for t in (5,10):
 p=next(L.glob('music-'+str(t)+'s-*.wav'))
 assert sha(p)==read(L/'cartoon-manifest.json')['files'][p.name]
 O[t]=p
for p in O.values():assert p.with_suffix('.dat').stat().st_size

dur=1140*1600
tracks={x:np.zeros(dur) for x in ['effects','music','ambience','reactions']}
cues=[];log=[]
cut=[0,120,270,420,600,750,930,1050,1140]
rand=np.random.default_rng(251226)
def tone(f):return np.sin(2*np.pi*np.cumsum(f)/48000)
def time(s):return np.arange(round(48000*s))/48000
def noise(t,n=6):
 return np.convolve(rand.normal(size=len(t)),np.ones(n)/np.sqrt(n),'same')
def add(f,end,label,source,gain,speed=1,start=0,limit=None,bus='effects',fade=.028):
 i=next(j for j in range(8) if cut[j]<=f<cut[j+1])
 assert end<=cut[i+1] and f<end,(label,end)
 sid='S%02d'%(i+1);uid='hotel_'+label
 n=(end-f)*1600
 if isinstance(source,np.ndarray):
  p=Path(__file__).resolve();z=source;origin='Studio procedural Foley'
 else:
  if isinstance(source,str):
   row=R[int(source)];p=root/row['path'];assert sha(p)==row['sha256'];origin=row['author']+' / '+row['license']
  else:
   p=O[source];origin='Mixkit SFX Free License' if source==1016 else 'Original OpenAI Sound generation for studio use'
  z=load(p)
 z=z[round(start*48000):None if limit is None else round(limit*48000)]
 offset=max(0,int(np.flatnonzero(abs(z)>.035*np.max(abs(z)))[0])-100)
 z=z[offset:];a=np.arange(n)*speed
 x=np.interp(a,np.arange(len(z)),z,right=0)
 x*=np.minimum(1,np.arange(n)/80)*np.minimum(1,np.arange(n)[::-1]/(fade*48000))
 x*=gain/np.max(abs(x))
 path=A/'clips'/(uid+'.wav');wav(path,x)
 tracks[bus][f*1600:end*1600]+=x
 onset=int(np.flatnonzero(abs(x)>.002)[0])
 cues.append(dict(scene_id=sid,scene=sid,id=uid,start_frame=f,end_frame_exclusive=end,start_sec=f/30,end_sec=end/30,offset=0,bus=bus,path=rel(path),missing=False,peak=gain,onset_samples=onset,cue=label.replace('_',' ')))
 log.append(dict(id=uid,sha256=sha(path),source=rel(p),origin=origin,source_hash=sha(p),source_start=start+offset/48000,source_limit=limit,speed=speed,scope='Private episode review',author='FootballShortsStudio' if source!=1016 and source!='31' else 'Mixkit') if not isinstance(source,np.ndarray) else dict(id=uid,sha256=sha(path),source=rel(p),source_hash=sha(p),origin=origin,author='FootballShortsStudio',scope='Private episode review'))
def fx(f,b,n,k,g,*args,**kw):add(f,b,n,str(k),g,*args,**kw)
def react(f,b,n,k,a,z,g,s):add(f,b,n,k,g,s,a,z,'reactions')
def score(f,b,n,a,z,g,s=1):add(f,b,n,20,g,s,a,z,'music',.08)
def click(f,b,n,h,g):
 t=time((b-f)/30)
 add(f,b,n,(tone(h+700*np.exp(-170*t))+.45*noise(t,2))*np.exp(-90*t),g,fade=.005)
# Lobby bell and falling cake
fx(0,18,'lobby_pluck',7,.29,1.1,bus='music')
click(18,21,'button',430,.45)
t=time(.4)
add(18,30,'lift_alarm',tone(990+320*(t>.18))*(.5+.5*np.cos(31*t)),.37)
fx(30,37,'cable',26,.51,1.15)
fx(31,82,'fall_whistle',29,.34,.78)
react(44,56,'bruno_gasp',10,.15,.53,.36,1.2)
fx(82,102,'lift_thud',27,.72,.85)
add(92,120,'cake_splat',18,.69,1.61,0,1.78)
fx(92,99,'cream_hit',26,.36,.7)
fx(92,103,'cream_bounce',28,.39,.91)
# Cold basement
t=time(3.2)
add(120,216,'cold_draft',(noise(t,140)+.7*tone(290+26*np.sin(4*t)))*(.58+.34*np.sin(5*t)),.27,bus='ambience',fade=.33)
add(143,160,'rat',18,.33,1.47,2.62,3.3)
fx(186,204,'skeleton',1,.35,.81)
fx(216,264,'history_boom',37,.47,.86)
fx(216,261,'horror_sting',18,.38,.77,bus='music')
# Party and balcony
fx(270,294,'shaft_rise',42,.38,.62)
score(292,407,'party',0,4.85,.34,1.15)
add(292,353,'party_chatter',9,.20,1.08,.46,2.68,'ambience',.25)
fx(336,344,'bow_pop',40,.32)
fx(354,383,'parcel_flyby',41,.44,1.09)
react(379,407,'pep_laugh',10,3.65,4.77,.49,1.13)
react(387,420,'haaland_laugh',5,.97,1.95,.42,.91)
fx(409,420,'parcel_down',16,.29,2.6)
# The imagined points
fx(420,439,'parcel_thump',27,.56,1.26)
score(444,504,'heavenly_swell',5,8.96,.48,1.22)
for j in range(3):fx(445+j*11,454+j*11,'point_'+str(j+1),40,.19,1.12+j*.23)
add(512,533,'paper_rip',9,.37,1.15,3.02,4.04)
t=time(.54)
add(537,555,'hinge',tone(740+700*t+94*np.sin(t*36)+18*np.sin(321*t))*(.55+.45*np.sin(53*t))*np.exp(-2*t)+noise(t)*.07,.36,fade=.12)
click(537,539,'ladder_lock',920,.37)
react(576,600,'arteta_laugh',10,7.67,9.7,.49,1.32)
react(581,600,'saka_laugh',5,2.04,3.34,.34,1.27)
# Emergency call
t=time(.7)
add(602,623,'phone_buzz',np.tanh(2*tone(142+5*np.sin(83*t)))*(.6+.4*np.cos(2*np.pi*4*t))+.25*noise(t,30),.36)
fx(645,668,'bad_news',5,.44,.78,bus='music')
react(651,666,'ferguson_gasp',10,.14,.52,.44,.86)
fx(681,692,'ceramic_attack',26,.49,1.4)
add(681,718,'china_break',18,.56,1.29,5.9,7.93)
score(689,750,'rescue_dash',10,14.87,.35)
t=time(1.08);ramp=1-np.exp(-t*26)
add(718,750,'dryer_blast',ramp*(noise(t,7)+.46*tone(200+1020*ramp)+.19*tone(430+2040*ramp)),.36,fade=.14)
# Rescue
add(750,813,'sleigh_bells',18,.44,1.13,9.9,12.36)
score(750,915,'sleigh_ride',15,20,.43,.895)
fx(770,786,'rope_drop',8,.42,.37)
fx(795,808,'catch',28,.46,.78)
for j,f in enumerate([808,834,860,885]):fx(f,f+13,'floor_'+str(20-j),4,.20,.58+j*.1)
t=time(1.1)
cheer=sum(tone((260+rand.uniform(-120,190))*(1+.43*np.sin(t*3.6))+rand.uniform(3,19)*np.sin(t*rand.uniform(10,45))) for _ in range(46))
add(885,915,'cheer',cheer*.12+noise(t,16)*.72,.36,bus='ambience',fade=.24)
t=time(.5)
add(915,930,'strain',(.65*tone(196+160*t+22*np.sin(41*t))+noise(t,48)*.32)*(.75+.22*np.sin(115*t)),.41,fade=.08)
# Weight reveal
fx(949,982,'weight',39,.43,.96)
fx(991,1002,'tighten',10,.22,1.94)
fx(1012,1017,'rope_snap',26,.73,1.2)
fx(1014,1038,'plunge',16,.34,1.27)
add(1038,1050,'metal_crash',18,.74,1.13,14.62,15.79)
fx(1038,1050,'falling_cups',30,.46,2.15,.56,1.6)
# One ring, one tap
t=time(.85)
add(1056,1082,'one_ring',(tone(440+t*0)+tone(480+t*0)+.33*tone(960+t*0))*(1-.4*t),.41,fade=.11)
click(1104,1105,'plane_tap',520,.60)
quiet=[[504,512],[555,576],[930,949],[1002,1012],[1050,1056],[1082,1104],[1105,1140]]
x=sum(tracks.values())
for a,b in quiet:assert not np.any(x[a*1600:b*1600])
for k,v in tracks.items():wav(A/'stems'/(k+'.wav'),v/max(1,np.max(abs(v))*1.05))
mix=.72*np.tanh(x*2.34)
save(A/"stem-gains.json",{k:float(max(1,np.max(abs(v))*1.05)) for k,v in tracks.items()})
wav(A/'master_mix.wav',mix)
save(A/'audio_plan.json',dict(fps=30,duration_sec=38,silence=quiet,cues=cues))
save(A/'sources.json',log)
print(len(log),max(c['onset_samples'] for c in cues),[(c['id'],c['onset_samples']) for c in cues if c['onset_samples']>1599])

