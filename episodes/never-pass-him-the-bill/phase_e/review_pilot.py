"""Review the isolated cut without granting release eligibility."""
from pathlib import Path
import sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parents[2]/'scripts'))
import quality as q
from direction import audit_acting
mode=sys.argv[1]
folder=d/mode/'inspection'
t=q.read(folder/'technical.json')
m=q.read(folder/'motion.json')
video=d.parents[2]/'exports/never_pass_him_the_bill_pilot_v2.mp4' if mode=='final' else d/mode/'pilot.mp4'
assert q.digest(video)==t['sha256']
v,a=t['streams']
assert t['preview_spec'] and t['decoded'] and t['duration']==10 and int(v['nb_frames'])==300
assert v['width']==(1080 if mode=='final' else 540) and m['audio_lag_samples']==0
z=q.form(t)
z['feasibility']=[4,'Matched uploads, verified local assets, decoded frames. Closed bite drawing still absent.']
z['coverage'].update(motion='Frame deltas and sampled sequences, no real-time synchronized playback',muted='Sampled cuts without audio',mobile='Small portrait sheets only',listening='Approved mix auditioned separately on locked preview. Measured lag against source.',retention_plan='Plate intercept, payment echo, silent stare')
for k,n in dict(assets='90 hashes checked by pilot.py',technical='10 seconds at 30 fps with AAC',parody='Fictional parody tag in opening',audio='Zero sample lag and silence around the stare',captions='Role labels below action').items():
 z['gates'][k]=['PASS',n]
z['gates']['contacts']=['NEEDS_CORRECTION','Cut before full jaw closure. Additional drawing needed for continuous swallow.']
z['acting_review']='F225 stare, F243 held grin, F274 paired hold. Cheek and jaw volume change at F207.'
z['issues']=[dict(kind='pose',second=1.8,shot=2,fix='For continuous eating add a closed-mouth extraction drawing before the reverse cut.')]
z['acting_notes']=audit_acting(q.read(d/'acting.json'))
q.write(folder/'review.json',z)
result=q.decision(z,t,'fixture')
q.write(folder/'decision.json',result)
print(result)
