from private_2k import *
import cv2,hashlib
from fractions import Fraction
def audio_digest(p):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-']).decode().strip()
def verify():
 before=sa.read(folder/'preflight.json')
 assert before['render_script']==sa.digest(D/'private_2k.py')
 assert rec['draft']==sa.digest(draft)
 assert sa.read(folder/'render-source.json')['sha256']==sa.digest(out)
 t=qa.inspect(out.resolve(),(folder/'qa').resolve())
 assert t['decoded'] and t['preview_spec'] and t['duration']==53
 v,a=t['streams']
 print('Technical',v['width'],v['height'],v['nb_frames'],a['codec_name'],a['duration'],t['lufs'],t['peak'],flush=True)
 assert (v['width'],v['height'],v['pix_fmt'],v['nb_frames'],v['codec_name'],Fraction(v['avg_frame_rate']))==(1440,2560,'yuv420p','1590','h264',30)
 assert a['sample_rate']=='48000' and a['codec_name']=='aac' and abs(float(v['duration'])-float(a['duration']))<1/30
 assert abs(float(v['start_time'])-float(a['start_time']))<1/30 and float(t['peak'])<=-1 and -19<float(t['lufs'])<-11
 data=out.read_bytes()
 assert 0<data.index(b'moov')<data.index(b'mdat')
 digest=audio_digest(out)
 assert digest==audio_digest(draft)
 q=qa.form(t)
 q['gates']['file']=['BLOCKED','User-requested private 1440p 53-second copy outside 1080p 20-45s public profile. No native HyperFrames receipt.']
 q['gates']['rights']=['BLOCKED','Private viewing only.']
 q['gates']['technical']=['PASS','Independent user-specified 1440p30 stream, duration and faststart checks']
 q['gates']['audio']=['PASS','AAC stream verified against approved private preview.']
 savefile('release-decision.json',qa.decision(q,t,'fixture'))
 print('Verified audio',digest,flush=True)
 def decode(p):
  cmd=['ffmpeg','-v','error','-xerror','-threads','3','-i',str(p),'-map','0:v:0','-vf','scale=180:320:flags=area','-pix_fmt','rgb24','-f','rawvideo','pipe:1']
  buf=sp.check_output(cmd)
  return np.frombuffer(buf,np.uint8).reshape(N,320,180,3)
 ref=decode(draft);dest=decode(out)
 errors=np.array([cv2.absdiff(x,y).mean() for x,y in zip(dest,ref)])
 print('Mean per-channel difference',errors.mean(),'max',errors.max(),'frame',errors.argmax(),flush=True)
 samples=[30,114,205,290,443,512,622,711,770,870,953,1018,1142,1218,1283,1338,1424,1546,1547,1581]
 grid=np.vstack([np.hstack([dest[z] for z in samples[k:k+5]]) for k in range(0,len(samples),5)])
 cv2.imwrite(str(folder/'decoded.jpg'),grid[:,:,::-1])
 assert errors.max()<6 and errors.mean()<3
 assert dest[-3:].max()<44
 shots=sp.check_output(['ffmpeg','-v','error','-ss','51.533333','-i',str(out),'-frames:v','2','-pix_fmt','rgb24','-f','rawvideo','pipe:1'])
 pair=np.frombuffer(shots,np.uint8).reshape(2,2560,1440,3)
 dif=cv2.absdiff(*pair)
 lip=dif[1244:1378,348:782].mean()
 dif[1216:1410,310:820]=0
 remainder=dif.mean()
 cv2.imwrite(str(folder/'decoded-mouth.png'),np.hstack([p[1150:1450,280:850,::-1] for p in pair]))
 print('Mouth and surroundings',lip,remainder,flush=True)
 assert lip>10 and remainder<1
 savefile('verification.json',dict(file=out.name,sha256=t['sha256'],size=len(data),frames=N,fps=30,seconds=53,width=1440,height=2560,faststart=True,video='H.264 yuv420p',audio='AAC 48 kHz',audio_payload_match=digest,lufs=t['lufs'],true_peak=t['peak'],reference_sha256=rec['draft'],compared_frames=N,mean_abs_rgb_error_at_180x320=float(errors.mean()),worst=float(errors.max()),max_frame=int(errors.argmax()),mouth_change=lip,surroundings_change=remainder,private_checks='PASS',release='BLOCKED',sampled=samples))
if __name__=='__main__':verify()
