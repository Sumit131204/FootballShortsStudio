from pathlib import Path
import numpy as np, subprocess as sp, json
d=Path(__file__).resolve().parent
out=d/'final/inspection'
src=d.parents[2]/'exports/never_pass_him_the_bill_pilot_v2.mp4'
def frames(path):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',path,'-vf','scale=180:320','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(300,320,180,3)
def audio(path):
 return sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:a','-c','copy','-f','adts','-'])
draft=d/'locked/pilot.mp4'
diff=np.abs(frames(src).astype(float)-frames(draft)).mean(axis=(1,2,3))
file=src.read_bytes()
summary=dict(faststart=0<file.find(b'moov')<file.find(b'mdat'),same_aac=audio(src)==audio(draft),
 worst_frame=int(diff.argmax()),max_mean_rgb_error=float(diff.max()),mean_rgb_errors=diff.round(3).tolist())
(out/'comparison.json').write_text(json.dumps(summary,indent=2))
print({k:x for k,x in summary.items() if k!='mean_rgb_errors'})
