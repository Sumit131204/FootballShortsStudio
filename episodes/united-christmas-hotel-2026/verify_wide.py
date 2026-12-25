from intake import *
import quality,subprocess as sp,cv2,numpy as np
out=D/'qa/reframe';out.mkdir(exist_ok=True,parents=True)
p=R/'hotel-reframed.mp4'
rec=read('renders/direction/wide-source.json')
assert rec['draft']==sa.digest(p)
for path,h in rec['files'].items():assert sa.digest(D/path)==h
t=quality.inspect(p.resolve(),out.resolve())
print(t['duration'],t['lufs'],t['peak'],t['decoded'])
clock=read('reframe/timing.json')
cap=cv2.VideoCapture(str(p))
points=[30,47,114,186,242,436,465,545,662,694,895,1013,1041,1252,1276,1306,1332,1458]
samples=[u+j for u in points for j in (-1,0,1)]
images=[]
for f in range(1500):
 ok,a=cap.read();assert ok
 if f in samples:images.append(cv2.resize(a,(102,181),interpolation=cv2.INTER_AREA))
assert not cap.read()[0]
cv2.imwrite(str(out/'contacts.jpg'),np.vstack([np.hstack(images[i:i+9]) for i in range(0,len(images),9)]))
def audio(path):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar','48000','-f','f32le','-']),np.float32)
a=audio(D/'reframe/mix.wav');b=audio(p)
assert len(b)>=len(a)==2400000
lag=[]
for c in clock['cues']:
 v=c['frame']*1600
 if v==0:continue
 corr=cv2.matchTemplate(b[v-1600:v+8700,None],a[v:v+7100,None],cv2.TM_CCORR_NORMED)
 lag.append([v//1600,int(corr.argmax())-1600,round(float(corr.max()),4)])
print(max(abs(i[1]) for i in lag),min(i[2] for i in lag))
dump('qa/reframe/result.json',dict(tech=t,cues=len(clock['cues']),sync=lag,frames=samples,release=False))
sp.run(['ffmpeg','-v','error','-y','-i',str(p),'-ar','16000','-ac','1',str(out/'listen.wav')],check=True)
