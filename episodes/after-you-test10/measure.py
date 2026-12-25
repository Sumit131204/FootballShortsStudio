from scene import *
from motion import ball,camera
v=R/'exports/validation/after_you_animation_test_10s.mp4'
cap=cv2.VideoCapture(str(v))
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','48000','-f','f32le','-']),dtype=np.float32)[:480000].reshape(300,1600)
rms=20*np.log10(1e-9+np.mean(a**2,axis=1)**.5)
records=[]
for f in range(300):
 ok,b=cap.read();assert ok
 g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
 x,y,r=ball(f);zoom,pan=camera(f);x=int(270+(x-270)*zoom);y=int(510+(y-r-510)*zoom+pan);r=int(zoom*r)
 roi=g[y-r:y+r,x-r:x+r]
 yy,xx=np.indices(roi.shape)
 light=np.mean(roi[(xx-r)**2+(yy-r)**2<(.88*r)**2]>206)
 if f:
  flow=cv2.calcOpticalFlowFarneback(old,g,None,.5,3,17,3,5,1.2,0)
  def speed(l,t,w,h):
   section=flow[t:t+h,l:l+w]
   return round(float(np.percentile(np.linalg.norm(section,axis=2),90)),2)
  records.append([f,speed(0,275,270,235),speed(270,275,270,235),speed(0,652,540,88),speed(x-r,y-r,2*r,2*r),round(float(light),3),round(float(rms[f]),1)])
 old=g
save('motion_audio.json',dict(columns=['frame','left upper p90 px','right upper p90 px','boot strip p90 px','projected ball region p90 px','white fraction in projected disc','audio dBFS'],data=records))
m=np.array(records)
for l,r in [(1,60),(60,120),(120,185),(185,207),(207,240),(240,270),(270,300)]:
 b=m[l-1:r-1];print(l,r,np.round(np.median(b[:,1:5],axis=0),2),b[:,6].max(),b[b[:,6].argmax(),0])
print('occluded',m[(m[:,0]>209)&(m[:,5]<.1),0])
for f in [71,81,91,101,111,129,160,211,223,286]:print(f,np.round(rms[f-1:f+3],1))

