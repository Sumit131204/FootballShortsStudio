from pathlib import Path
import sys,cv2,numpy as np,json,subprocess
sys.path.insert(0,'scripts')
import quality as q
D=Path(__file__).resolve().parent
new='checked' in sys.argv
out=D/'qa'/('checked' if new else 'original')
out.mkdir(parents=True,exist_ok=True)
movie=D/'renders/direction'/('hotel-checked.mp4' if new else 'hotel-draft.mp4')
cap=cv2.VideoCapture(str(movie))
hits=[18,30,82,92,142,186,216,336,354,374,420,504,512,537,576,645,669,681,689,718,770,795,885,915,960,977,991,1012,1038,1056,1075,1104]
frames={i+j for i in hits for j in (-1,0,1)}
arr=[];mini=[];prev=None;still=[];start=0
for f in range(1140):
 ok,b=cap.read();assert ok
 a=cv2.resize(b,(90,160),interpolation=cv2.INTER_AREA)
 if f in frames:arr.append(a)
 if f%30==12:mini.append(cv2.resize(b,(126,224),interpolation=cv2.INTER_AREA))
 if prev is not None and np.abs(a.astype(float)-prev).mean()>.38:
  if f-start>18:still.append((start,f))
  start=f
 prev=a
def grid(x,n,p):
 while len(x)%n:x.append(np.zeros_like(x[0]))
 cv2.imwrite(str(out/(p+'.jpg')),np.vstack([np.hstack(x[k:k+n]) for k in range(0,len(x),n)]))
grid(arr[:48],12,'early');grid(arr[48:],12,'late');grid(mini,8,'mute')
print('holds',still,flush=True)
tech=q.inspect(movie,out)
(out/'measure.json').write_text(json.dumps(tech,indent=2))
print(q.WEIGHTS,q.GATES)
print(str(tech)[:650])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(movie),'-ar','16000','-ac','1',str(out/'listen.wav')],check=True)
