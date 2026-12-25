from pathlib import Path
import json,sys,subprocess as sp,numpy as np
d=Path(__file__).resolve().parent
root=d.parents[2];sys.path.insert(0,str(root/'scripts'))
import quality as q
mode=sys.argv[1]
folder=d/mode/'inspection'
tech=q.read(folder/'technical.json')
src=root/'exports/never_pass_him_the_bill_pilot_v2.mp4' if mode=='final' else d/mode/'pilot.mp4'
def pcm(file):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',file,'-ac','1','-ar','48000','-f','f32le','-']),np.float32)[:480000]
x=pcm(src);y=pcm(d.parent/'phase_b/pilot_mix.wav')
samples=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',src,'-vf','scale=90:160','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,160,90)
assert len(samples)==300 and len(x)==480000
delta=np.mean(np.abs(np.diff(samples.astype(float),axis=0)),axis=(1,2))
lag=np.fft.irfft(np.fft.rfft(x)*np.conj(np.fft.rfft(y))).argmax()
print('lag',lag,'correlation',np.corrcoef(x,y)[0,1], 'large changes',sorted(range(1,300),key=lambda i:-delta[i-1])[:20])
q.write(folder/'motion.json',dict(audio_lag_samples=int(lag),correlation=float(np.corrcoef(x,y)[0,1]),frame_differences=delta.round(3).tolist()))

