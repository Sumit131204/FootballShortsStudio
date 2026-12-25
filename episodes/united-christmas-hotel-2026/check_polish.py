from intake import *
import cv2,numpy as np,subprocess as sp
out=R/'hotel-checked.mp4'
info=read('renders/direction/checked-source.json')
assert sa.digest(out)==info['draft']
cap=cv2.VideoCapture(str(out))
frames=[18,37,91,92,98,161,216,336,354,387,445,467,512,537,581,645,681,718,795,885,949,977,991,1012,1038,1056,1078,1103,1104,1136]
sheet=[]
for i in range(1140):
 ok,im=cap.read()
 assert ok
 if i in frames:sheet.append(cv2.resize(im,(144,256),interpolation=cv2.INTER_AREA))
 if i>=1137:assert im.max()<50
assert not cap.read()[0]
cv2.imwrite(str(R/'checked-frames.jpg'),np.vstack([np.hstack(sheet[k:k+6]) for k in range(0,30,6)]))
def audio(p):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar','48000','-f','f32le','-']),np.float32)
a=audio(D/'audio/master_mix.wav');b=audio(out)
assert len(b)>=len(a)==1824000
result={}
for f in [18,92,143,216,336,387,420,537,681,770,885,991,1012,1038,1104]:
 l=f*1600
 x=a[l-1000:l+6000];y=b[l-2600:l+7600]
 corr=cv2.matchTemplate(y[:,None],x[:,None],cv2.TM_CCORR_NORMED)
 result[f]=[int(corr.argmax())-1600,round(float(corr.max()),4)]
assert all(abs(v[0])<80 and v[1]>.85 for v in result.values()),result
dump('renders/direction/checked-sync.json',dict(frames=1140,rate=48000,decoded=frames,sha256=info['draft'],sample_lag_and_correlation=result))
print(result)

