from pathlib import Path
import numpy as np,wave,json,hashlib
D=Path(__file__).resolve().parent
P=Path('assets/sound-effects/cartoon-reactions')
def read(p):
 with wave.open(str(p)) as w:
  assert w.getframerate()==48000 and w.getnchannels()==1
  return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
m=read(D/'dugout-cartoon.wav')
rows=json.loads((P/'effects.json').read_text())
events=[]
def add(tag,f,seconds,level):
 row=next(r for r in rows if r['tags'][0]==tag)
 p=Path(row['path'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
 x=read(p)[:int(seconds*48000)]
 x*=np.minimum(1,np.arange(len(x))[::-1]/2000)
 x*=level/max(abs(x))
 a=f*1600;m[a:a+len(x)]+=x
 events.append(dict(source=row,frame=f,peak=level,onset=int(np.flatnonzero(abs(x)>.002)[0]),end_sample=a+len(x)))
# Make room for the idea and for the actual sock contact
m*=np.interp(np.arange(len(m))/1600,[0,251,252,265,266,457,461,465,469,707,732,736,779],[1,1,.18,.18,.94,1,.60,.6,1,.91,.91,.94,.94])
add('Cartoon realization ding',252,.46,.38)
add('rubber impact',462,.16,.34)
add('Cricket chirping',608,.39,.072)
out=D/'dugout-polish.wav'
with wave.open(str(out),'wb') as w:
 w.setparams((1,2,48000,0,'NONE',''));w.writeframes(np.rint(m*32768).astype('<i2').tobytes())
assert max(abs(m))<.9
(D/'polish-cues.json').write_text(json.dumps(dict(base='dugout-cartoon.wav',previous='laughter/cartoon-manifest.json',scope='Private review only. One cricket during the awkward hold, then silence until brass.',changes=events),indent=2))

