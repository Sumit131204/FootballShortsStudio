from pathlib import Path
import sys,subprocess as sp,json
d=Path(__file__).resolve().parent
root=d.parents[2]
sys.path.insert(0,str(root/'scripts'))
import quality as q
mode=sys.argv[1];final=mode=='final'
src=root/'exports/never_pass_him_the_bill_pilot_v2.mp4' if final else d/mode/'pilot.mp4'
folder=d/mode/'inspection'
tech=q.inspect(src,folder)
print({k:v for k,v in tech.items() if k!='streams'})
for x in tech['streams']:print({k:x[k] for k in ('codec_name','width','height','nb_frames','avg_frame_rate','duration','sample_rate','channels') if k in x})
frames=[2,12,18,31,46,66,85,102,112,136,154,171,180,188,205,218,235,254,267,292]
labels=[]
for i,n in enumerate(frames):
 labels.append(f"drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{n/30:05.2f} s   F{n:03}':fontsize=15:fontcolor=white:x=13:y=416:enable='eq(n,{i})'")
filters="select='"+'+'.join(f'eq(n,{k})' for k in frames)+"',scale=225:400,pad=231:448:3:3:color=0x17212b,"+','.join(labels)+",tile=5x4"
sp.run(['ffmpeg','-v','error','-y','-i',src,'-vf',filters,'-frames:v','1',folder/'timestamps.png'],check=True)

