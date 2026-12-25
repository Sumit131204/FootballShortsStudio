from pathlib import Path
import wave,numpy as np,hashlib,json
D=Path(__file__).resolve().parent
def read(p):
 with wave.open(str(p),'rb') as w:
  assert w.getframerate()==48000
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels()).mean(1)/32768
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
raw=D/'music-5s-be617a8fb3b2.wav'
base=D.parent/'dugout-comedy.wav'
src=read(raw)
mix=read(base)
mix[553*1600:566*1600]*=.08
log=[]
for name,f,start,end,speed,level,duck in [('Saliba snort',553,.12,.39,.92,.38,.8),('Rice giggle',707,.99,1.94,1.02,.32,1),('Saka laugh',741,2.04,3.32,1,.53,.12)]:
 z=src[round(start*48000):round(end*48000)]
 z=z[max(0,np.flatnonzero(abs(z)>.01)[0]-180):]
 x=np.interp(np.arange(0,len(z),speed),np.arange(len(z)),z)
 n=len(x);a=f*1600;b=a+n
 x*=np.minimum(1,np.arange(n)/160)*np.minimum(1,np.arange(n)[::-1]/2000)
 x*=level/max(abs(x))
 mix[a:b]*=np.interp(np.arange(n),[0,120,n-1600,n-1],[1,duck,duck,1])
 mix[a:b]+=x
 log.append(dict(cue=name,frame=f,end_sample=b,onset_samples=int(np.flatnonzero(abs(x)>.001)[0]),offset=start,limit=end,speed=speed,peak=level,bed_gain=duck))
assert len(mix)==1248000 and max(abs(mix))<.8
out=D.parent/'dugout-laughter.wav'
with wave.open(str(out),'wb') as w:
 w.setparams((1,2,48000,0,'NONE',''))
 w.writeframes(np.rint(mix*32768).astype('<i2').tobytes())
record=dict(source='OpenAI Sound, generated nonverbal cartoon effects for private parody. No voice references.',author='FootballShortsStudio via Sound',license='Private draft only. Review terms before publishing. Original mix restrictions in AUDIO_LICENSES.md apply.',files={p.name:sha(p) for p in (raw,raw.with_suffix('.dat'),base,out)},cues=log,quiet_override='S07 giggle and laugh replace silence during their spans. Gulp scaled to 8 percent from frames 553 to 565. Existing gulp and wobble ducked.')
(D/'manifest.json').write_text(json.dumps(record,indent=2))
print(log)

