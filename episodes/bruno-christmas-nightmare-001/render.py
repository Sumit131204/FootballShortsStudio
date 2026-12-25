"""Run with the studio venv. Default builds both sizes, preview first."""
import argparse
import json
import os
import subprocess
from pathlib import Path
from scene import compile_scene, HERE, ROOT
from sound import build_mix

def export(video, audio, final, test=False):
    name = 'bruno_christmas_nightmare_v1' if final else 'bruno_christmas_nightmare_preview'
    if test:
        name = 'bruno_expression_test_v2' if final else 'bruno_expression_test_preview'
    duration = 6 if test else 32
    output = ROOT/'exports'/f'{name}.mp4'
    output.parent.mkdir(exist_ok=True)
    temp = output.with_suffix('.partial.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',video,'-ss',str(26 if test else 0),'-i',audio,'-t',str(duration),
                    '-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-2:LRA=9',
                    '-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',temp],check=True)
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',temp]))
    picture,sound=info['streams']
    expected=(1080,1920) if final else (540,960)
    if ((picture['width'],picture['height'])!=expected or picture['r_frame_rate']!='30/1'
        or picture['codec_name']!='h264' or picture['pix_fmt']!='yuv420p'
        or picture['nb_frames']!=str(duration*30) or sound['codec_name']!='aac'
        or sound['sample_rate']!='48000' or abs(float(sound['duration'])-duration)>.033):
        raise ValueError(f'Unexpected output streams in {temp}')
    temp.replace(output)
    print(output)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--stage',choices=['preview','final','both'],default='both')
    parser.add_argument('--test',action='store_true')
    args=parser.parse_args()
    stage=args.stage
    project=compile_scene(args.test)
    audio=HERE/'audio/mix.wav' if args.test and (HERE/'audio/mix.wav').exists() else build_mix()
    cli=ROOT/'tools/hyperframes/node_modules/.bin/hyperframes.cmd'
    env=os.environ.copy()
    env.update(DO_NOT_TRACK='1',HYPERFRAMES_TELEMETRY_DISABLED='1')
    env.setdefault('HYPERFRAMES_BROWSER_PATH',r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    for final in [False,True]:
        if (stage=='preview' and final) or (stage=='final' and not final):
            continue
        video=HERE/'renders'/(('test_' if args.test else '')+('portrait.mp4' if final else 'preview.mp4'))
        cmd=[cli,'render',project,'-o',video,'--fps','30','-w','1','--quiet','--no-browser-gpu']
        if final:
            cmd.extend(['--resolution','portrait'])
        subprocess.run(cmd,env=env,check=True,cwd=ROOT)
        export(video,audio,final,args.test)

if __name__=='__main__':
    main()
