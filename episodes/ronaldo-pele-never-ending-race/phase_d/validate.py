from master import *
import numpy as np,hashlib
t=q.inspect(F,D/'final')
v,a=t['streams']
print(v['width'],v['height'],v['bit_rate'],a['sample_rate'],t['lufs'],t['peak'],flush=True)
assert t['final_spec'] and a['sample_rate']=='48000' and a['channels']==2 and float(t['peak'])<=-1 and abs(float(t['lufs'])+14)<1
assert all(float(s['duration'])==40 and float(s['start_time'])==0 for s in (v,a))
def ff(file,*args):return sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,*args])
def pcm(f):return hashlib.sha256(ff(f,'-vn','-f','s16le','-')).hexdigest()
assert pcm(F)==pcm(A)==pcm(E/'audio/final_mix.m4a')
def small(f):return np.frombuffer(ff(f,'-an','-vf','scale=135:240:flags=area','-pix_fmt','gray','-f','rawvideo','-'),np.uint8).reshape(1200,240,135)
x,y=small(F),small(A)
err=np.abs(x.astype('int16')-y).mean(axis=(1,2))
d=dict(file=str(F),sha256=t['sha256'],frames=len(x),min_frame_luma_sd=float(x.std(axis=(1,2)).min()),blank=np.where(x.std(axis=(1,2))<12)[0].tolist(),mean_absolute_luma_error=float(err.mean()),max_error=float(err.max()),worst_frame=int(err.argmax()),pcm_sha256=pcm(F),faststart=t['final_spec'],lock=digest(D/'lock.json'))
print(d,flush=True)
write(D/'render.json',d)
assert not d['blank'] and err.max()<8
for n,name in [(68,'siuuu'),(568,'sip'),(1125,'deadpan')]:
 ff(F,'-y','-vf',f'select=eq(n\\,{n})','-frames:v','1',P/(name+'.png'))
ff(F,'-y','-vf','fps=2,scale=90:160,tile=10x8','-frames:v','1','-q:v','2',D/'overview.jpg')
ff(F,'-y','-vf',r'select=eq(n\,17)+eq(n\,60)+eq(n\,265)+eq(n\,840)+eq(n\,936),scale=270:480,tile=5x1','-frames:v','1',D/'text.png')
