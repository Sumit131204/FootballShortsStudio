from scene import *
import wave,quality
out=R/'exports/validation/after_you_animation_test_10s.mp4'
mix=np.zeros((480000,2)); log=[]
def add(k,f,start,dur,gain,pan=0):
 with wave.open(str(path(k))) as w:
  w.setpos(round(start*48000));x=np.frombuffer(w.readframes(round(dur*48000)),dtype='<i2').reshape(-1,2).astype(float)
 x[:80]*=np.linspace(0,1,80)[:,None];x[-480:]*=np.linspace(1,0,480)[:,None]
 mix[f*1600:f*1600+len(x)]+=x*gain*[1-pan,1+pan]
 log.append([k,f,start,dur,gain,pan])
if not out.exists():
 add('ambience_daylight',0,0,10,.29)
 mix[184*1600:207*1600]*=np.interp(np.arange(23*1600),[0,3200,32000,36799],[1,.09,.09,1])[:,None]
 for n,s in enumerate([.18,.66,1.15,1.62,2.08]):
  add('sfx_backsteps',71+n*10,s,.12,.75,-.32)
  add('sfx_backsteps',74+n*10,s,.12,.61,.32)
 add('sfx_backsteps',112,2.65,.15,.65)
 add('sfx_net_swish',129,1.60,.34,.42,-.24)
 add('sfx_backsteps',160,2.65,.15,.42,.28)
 add('sfx_freeze_skid',211,.08,.28,.56)
 add('sfx_net_swish',223,1.60,.42,.85)
 add('sfx_onside_ding',286,0,.46,.42)
 save('cues.json',log)
 with wave.open(str(D/'mix.wav'),'wb') as w:
  w.setparams((2,2,48000,0,'NONE',''));w.writeframes((mix*28000/np.abs(mix).max()).astype('<i2').tobytes())
 subprocess.run(['ffmpeg','-n','-v','error','-i',D/'validation.mp4','-i',D/'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-13:TP=-2:LRA=7,aresample=48000','-c:a','aac','-b:a','192k','-t','10','-movflags','+faststart',out],check=True)
t=quality.inspect(out,D/'qa');q=quality.form(t);verdict=quality.decision(q,t,'fixture')
save('fixture.json',verdict)
print({k:v for k,v in t.items() if k!='streams'})
print([(s['codec_name'],s['duration'],s['nb_frames']) for s in t['streams']])
cap=cv2.VideoCapture(str(out));prev=None; data=[]
while True:
 ok,im=cap.read()
 if not ok:break
 gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
 if prev is not None:
  delta=cv2.absdiff(gray,prev)
  data.append([len(data)+1,*[round(float(x.mean()),3) for x in [delta,delta[265:510],delta[620:750]]]])
 prev=gray
save('frame_changes.json',data)
print(len(data),sorted(data,key=lambda x:-x[1])[:10],min(x[1] for x in data))
assert t['preview_spec'] and len(data)==299 and t['duration']==10
