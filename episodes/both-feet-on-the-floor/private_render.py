from pathlib import Path
import os,sys,json,subprocess as sp,hashlib
sys.path.insert(0,'scripts')
import quality as q,story_assets as sa,direction
D=Path(__file__).resolve().parent
P=D/'renders/private-v1'
P.mkdir(exist_ok=True)
Q=D/'qa/draft-checked'
W=int(sys.argv[1])
os.environ['DUGOUT_WIDTH']=str(W)
import portrait as scene
from story_assets import read,save,digest,require
draft=D/'renders/direction/draft-checked.mp4'
mix=D/'audio/dugout-polish.wav'
assert W in (720,1080)
sa.verify_handoff(D,'B')
assert sa.compile_assets(D.name)['ready']
assert not direction.audit_acting(read(D/'animation_plan.json'))
assert read(Q/'review.json')['sha256']==digest(draft)
paths=[D/x for x in ['portrait.py','private_render.py','animation_plan.json','visual-layout.json','cast/private-bindings.json','cast/draft-approval.md','audio/polish-cues.json','audio/dugout-polish.wav','asset_plan.json','qa/draft-checked/review.json']]
paths.extend(Path(x['path']) for x in scene.V['assets'].values())
paths.extend(Path(o['pose']['path']) for keys in scene.B['keys'].values() for o in keys.values() if 'pose' in o)
def stamp():return {str(p.resolve().relative_to(q.ROOT).as_posix()):digest(p) for p in paths}
sources=stamp()
if W==1080:
 r=read(P/'720.json')
 assert r['sources']==sources and r['sha256']==digest(P/'proof.mp4')==digest(draft)
 review=read(P/'proof-qa/package.json')
 assert review['status']=='PASS' and review['sha256']==r['sha256'] and review['scope']=='private screening only'
out=P/('proof.mp4' if W==720 else 'Both-Feet-on-the-Floor-1080p.mp4')
args=['ffmpeg','-n','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{scene.H}','-framerate','30','-i','pipe:0','-i',str(mix),'-c:a','aac','-b:a','192k','-c:v','libx264','-crf','16','-preset','veryfast' if W==720 else 'slow','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
if not out.exists():
 with sp.Popen(args,stdin=sp.PIPE) as proc:
  for f in range(780):
   proc.stdin.write(scene.frame(f).tobytes())
   if f%150==0:print('Frame',f,flush=True)
  proc.stdin.close()
  assert proc.wait()==0
else:
 assert read(P/f'{W}.json')['sources']==sources and read(P/f'{W}.json')['sha256']==digest(out)
assert sources==stamp()
tech=q.inspect(out,P/('proof-qa' if W==720 else 'hd-qa'))
assert tech['decoded'] and tech['preview_spec' if W==720 else 'final_spec']
save(P/f'{W}.json',dict(engine='Pillow + FFmpeg',scope='private screening only',sources=sources,file=str(out.relative_to(q.ROOT)),sha256=digest(out),frames=780))
print(digest(out),digest(draft),tech['lufs'],tech['peak'])

