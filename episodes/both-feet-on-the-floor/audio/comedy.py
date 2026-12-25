import wave,numpy as np
def readwav(f):
 with wave.open(str(f),'rb') as w:
  n=w.getsampwidth()
  raw=w.readframes(w.getnframes())
  if n==3:
   v=np.frombuffer(raw,'u1').reshape(-1,3).astype('int32')
   y=((v[:,2]<<24)+(v[:,1]<<16)+(v[:,0]<<8))/2**31
  else:y=np.frombuffer(raw,'<i'+str(n)).astype(float)/2**(8*n-1)
  y=y.reshape(-1,w.getnchannels()).mean(axis=1)
  return np.interp(np.arange(0,len(y)-1,w.getframerate()/48000),np.arange(len(y)),y)
def wavefile(file,y,sr=48000):
 with wave.open(file,'wb') as w:
  w.setparams((1,2,sr,0,'NONE','NONE'));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
from pathlib import Path
import sys,json,hashlib
D=Path(__file__).resolve().parent
root=D.parents[2]
sys.path.insert(0,str(root/'scripts'))
import sound_finder as sf
def read(k):return json.loads((D/(k+'.json')).read_text(encoding='utf-8-sig'))
def save(k,data):(D/(k+'.json')).write_text(json.dumps(data,indent=2),encoding='utf8')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if not (D/'physical.json').exists():save('physical',read('sound-log'))
physical=read('physical')
rng=np.random.default_rng(480)
details=[
('brake',1,18,25,.22,'rubber brake chirp','Saka','Sock stops short','contact'),
('look',1,48,57,.24,'bubble pop','Rice','Eyes dart up to the coach','interruption'),
('pluck',2,96,107,.225,'elastic pluck','Arteta','Finger catches boot loop','contest'),
('zip',2,120,140,.22,'cartoon zip','Rice','Boots whisked away','chase'),
('idea',3,252,278,.245,'spring twang','Rice','Rice spots the lane before the grin','underdog'),
('point',4,324,334,.26,'quick swish','Saliba','Index finger shoots out','contest'),
('turn',4,379,394,.245,'record scratch','Saliba','Saliba falls for it too','misfire'),
('pulse',5,424,436,.22,'heartbeat','Saka','Sole lifts, the lane opens','contest'),
('slip',5,470,490,.235,'slide whistle','Rice','Ball slips through and escapes','contact'),
('gulp',6,553,566,.25,'comic gulp','Saliba','Hand stifles the reaction','reveal'),
('blink',6,598,604,.115,'tiny pop','Arteta','Saka blinks once','reveal'),
('squeak',7,699,704,.31,'rubber squeak','Rice','Shoes finally touch','contact'),
('wobble',7,744,772,.235,'spring recoil','audience','Shoulder bounce after held silence','alliance')]
quiet=[(3,210,252),(3,278,300),(6,566,598),(6,604,630),(7,630,672),(7,704,744),(7,772,780)]
def cue(k,i,a,b,level,title,who,cause,intent):
 return dict(id='comic_'+k,scene='S0'+str(i),frame=a,end_frame=b,peak=level,sound=title,listener=who,cause=cause,intent=intent,role='support' if k in ['brake','zip','turn','slip','squeak'] else 'lead',tail='Decay by frame '+str(b))
more=[cue(*row) for row in details]
sil=[dict(scene='S0'+str(i),frame=a,end_frame=b,intent='reveal',role='quiet',sound='quiet',listener='audience',cause='Hold the expression',tail='No reverb') for i,a,b in quiet]
scout=dict(episode=D.parent.name,fps=30,beats=[{k:x[k] for k in ['scene','frame','end_frame','sound','role','intent','listener','cause','tail']} for x in physical+more+sil])
save('scout',scout)
save('search',sf.plan(scout,root))
catalog=next(x for x in sf.inventory(root,D.parent.name) if x['path'].endswith('1013.wav') and x['rights']=='reusable effect')
def make(k,n):
 t=np.arange(n)/48000;u=t/t[-1];pi=np.pi
 def tone(f):
  phase=2*pi*np.cumsum(f+0*t)/48000
  return np.sin(phase)+.23*np.sin(phase*2)+.06*np.sin(phase*3)
 def airy(f):
  x=rng.normal(size=n)
  return np.fft.irfft(np.fft.rfft(x)*np.exp(-(np.fft.rfftfreq(n,1/48000)/f)**2),n)*2
 if k=='brake':return (tone(1240+460*np.sin(7*u)+72*np.sin(91*u))+.44*airy(4500))*np.sin(pi*u)**1.2*(.67+.33*np.sin(34*u))
 if k in ('look','blink'):return tone((350 if k=='look' else 635)+930*np.exp(-37*t))*np.exp(-26*t)
 if k=='pluck':return tone(245+460*np.exp(-17*t)+45*np.sin(58*t))*np.exp(-11*t)
 if k=='zip':return (tone(1160-940*u)+airy(3200)*.7)*np.sin(pi*u)**1.6
 if k=='idea':return tone(214+172*np.exp(-4*t)*np.sin(58*t)+190*np.exp(-16*t))*np.exp(-4*t)
 if k=='point':return (airy(4300)+tone(340+1480*u)*.29)*np.sin(pi*u)**3
 if k=='turn':return (np.tanh(2.5*tone(190+260*abs(np.cos(7*u))**2+35*np.sin(86*u)))+.6*airy(3600))*np.sin(pi*u)**1.3*(.3+.7*abs(np.cos(7*u)))
 if k=='pulse':return (tone(87+64*np.exp(-30*t))+.19*airy(600))*(np.exp(-25*t)+.58*np.exp(-((t-.153)/.047)**2))
 if k=='slip':return (tone(580+820*np.sin(pi*u**.78)-390*u)+.1*airy(2500))*np.sin(pi*u)**1.1
 if k=='gulp':return (tone(465-280*np.sin(4*u)+60*np.sin(23*u))+.18*airy(850))*(np.exp(-((u-.19)/.14)**2)+.68*np.exp(-((u-.6)/.18)**2))
 if k=='squeak':return readwav(root/catalog['path'])[55920:55920+n]
 if k=='wobble':return (tone(176+245*(1-u)**2+95*np.sin(32*t)*np.exp(-2*t))+.13*airy(1100))*(.53+.47*np.cos(t*26))*np.exp(-2.1*t)
mix=np.zeros(780*1600)
for x in physical+more:
 a=x['frame']*1600;n=(x['end_frame']-x['frame'])*1600
 if x['id'] in ['fx_stud','fx_close','fx_pivot']: x['peak']={'fx_stud':.079,'fx_close':.19,'fx_pivot':.065}[x['id']]
 if x in more:
  k=x['id'][6:]
  raw=make(k,n)
  if k=='squeak':
   x.update({key:catalog[key] for key in ['path','sha256','author','title','source','license','terms']},offset=55920/48000,attribution='Mixkit - Rubber fast squeak')
  else:
   raw*=np.minimum(1,np.arange(n)/108)*np.minimum(1,np.arange(n)[::-1]/1050)
   raw=raw*x['peak']/abs(raw).max()
   path=D/(x['id']+'.wav')
   wavefile(str(path),raw)
   x.update(path=path.relative_to(root).as_posix(),sha256=digest(path),source=Path(__file__).resolve().relative_to(root).as_posix(),author='FootballShortsStudio / Codex',license='Original procedural sound effect for studio use',attribution='No external credit',offset=0,title=x['sound'])
 path=root/x['path']
 assert digest(path)==x['sha256']
 off=round(x['offset']*48000)
 y=readwav(path)[off:off+n]
 y=np.pad(y,(0,n-len(y)))
 y*=np.minimum(1,np.arange(n)/48)*np.minimum(1,np.arange(n)[::-1]/530)
 y=x['peak']*y/max(abs(y))
 x['onset_samples']=int(np.flatnonzero(abs(y)>.001)[0])
 mix[a:a+n]+=y
assert np.max(abs(mix))<.95
for i,a,b in quiet:assert not np.any(mix[a*1600:b*1600])
wavefile(str(D/'dugout-comedy.wav'),mix)
save('sound-log',sorted(physical+more,key=lambda x:x['frame']))
print(len(mix),max(abs(mix)),[(x['id'],x['onset_samples']//1600) for x in more])
