from pathlib import Path
import wave,numpy as np,hashlib,json
D=Path(__file__).resolve().parent
def read(p):
 with wave.open(str(p),'rb') as w:
  assert w.getframerate()==48000
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels()).mean(1)/32768
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
paths=sorted(D.glob('music-*.wav'))
files={int(p.name.split('-')[1][:-1]):p for p in paths}
base=D.parent/'dugout-comedy.wav'
m=read(base)*1.15
log=[]
def cue(name,f,k,a,b,speed,peak):
 z=read(files[k])[round(a*48000):round(b*48000)]
 off=max(0,np.flatnonzero(abs(z)>max(abs(z))*.018)[0]-140)
 z=z[off:]
 x=np.interp(np.arange(0,len(z),speed),np.arange(len(z)),z)
 j=f*1600;x=x[:len(m)-j];n=len(x)
 x*=np.minimum(1,np.arange(n)/75)*np.minimum(1,np.arange(n)[::-1]/1450)
 x*=peak/max(abs(x))
 m[j:j+n]+=x
 log.append(dict(action=name,frame=f,file=files[k].name,source_start=a+off/48000,source_limit=b,speed=speed,peak=peak,onset=int(np.flatnonzero(abs(x)>.003)[0]),end_sample=j+n))
for a,b,g in [(252,278,.28),(470,505,.24),(553,566,.06),(744,780,.06)]:m[a*1600:b*1600]*=g
cue('boot slam',12,8,0,.64,.93,.69)
cue('startled squeak',19,10,.12,.61,1.14,.63)
cue('spring recoil',48,8,1.96,3.1,1.24,.37)
cue('tiptoe',30,18,0,6.88,1.03,.39)
cue('hand whip',109,8,4.37,5.25,1.5,.41)
cue('double tap low',160,8,0,.15,1.65,.41)
cue('double tap high',176,8,0,.17,1.92,.49)
cue('coach smug chuckle',183,10,3.61,4.48,1.17,.45)
cue('scheming giggle',266,10,1.65,2.91,1.19,.57)
cue('chase',300,18,6.95,14.53,1.32,.38)
cue('point snap',317,8,4.45,5.2,1.78,.48)
cue('turn',367,8,4.37,5.26,1.49,.46)
cue('shoe plant',437,8,0,.6,1.23,.58)
cue('pass zip',469,8,5.98,7.59,1.33,.47)
cue('caught',545,10,.11,.7,.82,.6)
cue('snort',553,5,.1,.37,.95,.45)
cue('stifled laugh',558,10,5.84,6.6,1.37,.32)
cue('stance discovery',642,18,14.85,16.89,.97,.48)
cue('rice',707,10,5.84,7.31,1.22,.52)
cue('bench eruption',735,10,7.61,9.81,1.37,.62)
cue('saka',741,5,2.04,3.32,1.06,.41)
m=.88*np.tanh(m*1.92)
out=D.parent/'dugout-cartoon.wav'
with wave.open(str(out),'wb') as w:
 w.setparams((1,2,48000,0,'NONE',''));w.writeframes(np.rint(m*32768).astype('<i2').tobytes())
print('rms',20*np.log10(np.mean(m*m)**.5),'peak',max(abs(m)))
record=dict(source='OpenAI Sound original reactions, effects and instrumental. Studio 29 cue mix under AUDIO_LICENSES.md. Private draft only. No reference samples.',author='FootballShortsStudio via Sound',license='Private review. Recheck terms before publishing.',files={p.name:sha(p) for p in [*paths,*[q.with_suffix('.dat') for q in paths],base,out]},cues=log,notes='R03 and R08 fast plucks, R06/R09 pitched giggle, R13 weight, R14 paired whip and hit. Score drops for the stare. Overrides prior silence and music decisions in this private comparison.')
(D/'cartoon-manifest.json').write_text(json.dumps(record,indent=2))

