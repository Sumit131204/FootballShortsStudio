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
import json,hashlib,sys
D=Path(__file__).resolve().parent
root=D.parents[2]
sys.path.insert(0,str(root/'scripts'))
import sound_finder as finder
pool={Path(a['path']).stem:a for a in finder.inventory(root,D.parent.name) if a['rights']=='reusable effect'}
rng=np.random.default_rng(1404)
def noise(n,f,low=110):
 x=rng.normal(size=n)
 freq=np.fft.rfftfreq(n,1/48000)
 z=np.fft.irfft(np.fft.rfft(x)*np.exp(-(freq/f)**2)*(1-np.exp(-(freq/low)**2)),n)
 return z/(z.std()+1e-8)
def effect(k,n):
 t=np.arange(n)/48000
 u=t/t[-1]
 if k in ('1922','2108'):
  off={'1922':4750,'2108':6500}[k]
  x=readwav(root/pool[k]['path'])[off:off+n]
  return x*np.minimum(1,(1-u)*4)
 if k.startswith('stand'):
  return (noise(n,1140,310)+.42*noise(n,2100,800))*(.75+.18*np.sin(3*t)+.08*np.sin(15*t))*np.minimum(1,60*t)*np.minimum(1,12*(1-u))
 if k in ('roll','away'):
  return (noise(n,600,90)+.15*noise(n,3400))*((.52+.23*np.sin(68*t-8*t*t))+.2*np.sin(128*t))*(u**.4 if k=='roll' else (1-u)**1.5)
 if k in ('stop','tap1','tap2'):
  f={'stop':116,'tap1':215,'tap2':188}[k]
  return (np.sin(6.283*t*(f+46*np.exp(-54*t)))*np.exp(-20*t)+.55*noise(n,1350)*np.exp(-52*t)+.2*noise(n,4300)*np.exp(-120*t))
 if k=='stud':
  return sum(np.exp(-((u-c)/w)**2)*noise(n,h) for c,w,h in [(.05,.037,1080),(.25,.18,1830),(.56,.19,1300),(.82,.029,800)])
 if k=='close':
  return noise(n,1750,220)*(.05+np.sin(np.pi*u)**1.8)*(.7+.2*np.sin(36*t)+.07*np.sin(131*t))+noise(n,550,90)*np.exp(-((u-.91)/.035)**2)
 return (noise(n,3600,480)+.4*noise(n,850))*(.04+np.exp(-((u-.26)/.17)**2)+.65*np.exp(-((u-.66)/.18)**2))
data=json.loads((D/'scout.json').read_text(encoding='utf-8-sig'))
mix=np.zeros(780*1600)
settings=iter(zip(['stand','roll','stop','stud','tap1','tap2','pivot','1922','2108','away','sleeve','close','stand2','stand3','stand4','stand5'],[.048,.094,.62,.119,.34,.27,.124,.34,.51,.116,.108,.30,.042,.033,.028,.024]))
log=[]
for b in data['beats']:
 if b['role']=='quiet':continue
 k,level=next(settings)
 a=b['frame']*1600
 n=(b['end_frame']-b['frame'])*1600
 y=effect(k,n)*np.minimum(1,np.arange(n)/48)*np.minimum(1,np.arange(n)[::-1]/550)
 y=level*y/np.max(abs(y))
 mix[a:a+n]+=y
 start=int(np.flatnonzero(abs(y)>.001)[0])
 assert start<1600 and len(y)==n
 f='fx_'+k
 if k in pool:
  x=pool[k]
  row={key:x[key] for key in ('path','sha256','license','terms','author','source','title')}
  row.update(offset={'1922':4750,'2108':6500}[k]/48000,attribution='Mixkit - '+x['title'])
 else:
  target=D/(f+'.wav')
  wavefile(str(target),y)
  row=dict(path=target.relative_to(root).as_posix(),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),source=Path(__file__).resolve().relative_to(root).as_posix(),author='FootballShortsStudio / Codex',license='Original procedural effect for studio use',attribution='No external credit',offset=0,title=b['sound'])
 assert hashlib.sha256((root/row['path']).read_bytes()).hexdigest()==row['sha256']
 log.append(dict(**row,**b,id=f,onset_samples=start,peak=level))
for b in data['beats']:
 if b['role']=='quiet':assert not np.any(mix[b['frame']*1600:b['end_frame']*1600])
assert np.max(abs(mix))<.99
wavefile(str(D/'dugout-preview.wav'),mix)
(D/'sound-log.json').write_text(json.dumps(log,indent=2),encoding='utf8')
print(len(log),len(mix),max(abs(mix)),[(x['id'],x['onset_samples']) for x in log])

