"""Time-edit the two original Sound takes, keeping the end hit at 30 seconds."""
from pathlib import Path
import subprocess

def build_mix():
    folder=Path(__file__).parent/'audio'
    out=folder/'mix.wav'
    filters=['[1:a]asplit=4[press][bell][sleigh][wood]']
    for key,start,end,delay,gain in [('press',0,3.9,0,.38),('bell',4,5.95,15000,.65),
                                     ('sleigh',6,8.95,21000,1.6),('wood',9,11.95,9210,.65)]:
        filters.append(f'[{key}]atrim={start}:{end},asetpts=PTS-STARTPTS,volume={gain},afade=t=in:d=0.02,afade=t=out:st={end-start-.15}:d=0.15,adelay={delay}:all=1[{key}fx]')
    filters.append('[0:a][pressfx][bellfx][sleighfx][woodfx]amix=inputs=5:duration=first:normalize=0,alimiter=limit=0.85:latency=1[a]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',next(folder.glob('music-32s*.wav')),
                    '-i',next(folder.glob('music-12s*.wav')),'-filter_complex',';'.join(filters),
                    '-map','[a]','-ar','48000','-ac','2',out],check=True)
    return out

if __name__=='__main__':
    build_mix()
