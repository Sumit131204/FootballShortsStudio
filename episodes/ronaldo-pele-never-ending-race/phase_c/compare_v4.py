"""Compare equal frame numbers from the delivered V3 and V4 movies."""
from pathlib import Path
import subprocess as sp
C=Path(__file__).resolve().parent
root=C.parents[2]
videos=[root/'exports'/f'ronaldo_pele_preview_v{x}.mp4' for x in (3,4)]
times=[17,54,124,299,516,644,743,980]
filters=[]
for i in range(2):
    select='+'.join('eq(n,%d)'%f for f in times)
    filters.append(fr"[{i}:v]select='{select}',scale=189:336,setpts=N/FRAME_RATE/TB,pad=193:368:2:30:color=0x11202e,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='V{i+3}':x=10:y=6:fontsize=17:fontcolor=white[x{i}]")
filters.append('[x0][x1]hstack,tile=4x2:padding=8:color=0x273e51[grid]')
for j,f in enumerate(times):
    filters.append(fr"[{'grid' if not j else 'z'+str(j-1)}]drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='{f/30:.2f} s':x={j%4*394+108}:y={j//4*376+6}:fontsize=16:fontcolor=0xffda83[z{j}]")
sp.check_call(['ffmpeg','-y','-v','error','-i',videos[0],'-i',videos[1],'-filter_complex',';'.join(filters),'-map','[z7]','-frames:v','1','-q:v','2',C/'v4/comparison.jpg'])

