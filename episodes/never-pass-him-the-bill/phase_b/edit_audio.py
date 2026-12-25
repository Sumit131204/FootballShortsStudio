import numpy as np,subprocess as sp,json,wave
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parents[2]
a=root/'assets/sound-effects/bill_pilot'
music=root/'assets/music/its_mouse_business_supplied.mp3'
rate=48000
stems={k:np.zeros((rate*10,2)) for k in ['music','foley','room']}
cues=[]
def cue(uid,frame,offset,length,peak,bus='object',fade=.018,attack=.003,pan=0):
 path=music if uid=='score' else a/f'{uid}.wav'
 x=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-ss',str(offset),'-i',path,'-t',str(length),'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).astype(float)
 t=np.arange(len(x))/rate
 gain=peak-20*np.log10(np.abs(x).max())
 x*=10**(gain/20)
 x*=np.minimum(np.clip(t/attack,0,1),np.clip((length-t)/fade,0,1))[:,None]
 x*=np.array([min(1,1-pan),min(1,1+pan)])
 if uid=='score':
  x*=np.interp(t,[0,.95,1.45,1.55,1.74,2.05,2.60,3.10,3.36],[.68,.77,1,.49,.58,.95,1,.52,.2])[:,None]
 start=frame*1600
 key='music' if uid=='score' else 'room' if uid==444 else 'foley'
 stems[key][start:start+len(x)]+=x
 cues.append(dict(id=str(uid),frame=frame,start=frame/30,end=(start+len(x))/rate,offset=offset,db=round(gain,3),bus=bus,fade=fade,attack=attack,pan=pan))
cue(444,0,42,6.6,-26,'ambience',.12,.03)
cue(444,243,27.1,1.9,-25,'ambience',.09,.045)
cue(1527,6,.037,.395,-11,fade=.077,pan=.09)
cue(133,18,.455,.24,-12,fade=.05,pan=.17)
cue(1527,32,.196,.365,-14,fade=.08,pan=-.13)
cue(2933,42,0,.175,-15,attack=.001)
cue(131,45,.77,.51,-8,'comedy',.058,pan=.1)
cue(2244,64,.077,.34,-14,'comedy',.043,pan=.14)
cue(133,78,.42,.34,-16)
cue(1016,88,.06,.3,-21,'movement',.06)
cue('score',55,0,101/30,-9,'music',.058,.012)
cue(1530,98,.195,.27,-15)
cue(2933,102,.016,.23,-14)
cue(2935,111,.195,.265,-14,pan=.15)
cue(1530,121,.23,.228,-18)
cue(1530,156,0,.52,-11,fade=.052)
cue(2933,171,.02,.19,-16)
cue(2933,180,.042,.127,-19)
cue(1073,188,.793,.238,-16,'object',.036,.006)
cue(1013,267,1.184,.204,-14,'comedy',.044,.012)
cue(1530,285,.264,.204,-20)
cues.append(dict(id='silence',frame=198,start=6.6,end=8.1))
mix=sum(stems.values())
assert np.max(abs(mix[316800:388800]))==0
# Shared gain reduction across stems. Preserve the reaction pause.
mult=4.65
peak=np.max(abs(mix*mult),axis=1)
env=np.maximum.reduce([np.roll(peak,j) for j in range(-84,145,6)])
# Look ahead through every transient and relax across 45 ms
from collections import deque
q=deque()
for i,v in enumerate(peak):
 while q and q[0]<=i-192:q.popleft()
 while q and peak[q[-1]]<=v:q.pop()
 q.append(i)
 env[max(0,i-96)]=max(env[max(0,i-96)],peak[q[0]])
ctrl=np.minimum(1,.73/np.maximum(env,.001))
for i in range(1,len(ctrl)):ctrl[i]=min(ctrl[i],ctrl[i-1]+.00065)
for i in range(len(ctrl)-2,-1,-1):ctrl[i]=min(ctrl[i],ctrl[i+1]+.008)
for x in stems.values():x*=ctrl[:,None]
mix=sum(stems.values())
for k,x in dict(stems,pilot_mix=mix).items():
 with wave.open(str(out/(k+'.wav')),'wb') as w:
  w.setparams((2,2,rate,0,'NONE','NONE'));w.writeframes(np.rint(x*mult*32767).astype('<i2').tobytes())
(out/'cues.json').write_text(json.dumps(dict(trim_db=20*np.log10(mult),cues=sorted(cues,key=lambda c:c['frame'])),indent=2))

