import subprocess as sp,pathlib,json,hashlib
P=pathlib.Path(__file__).parent
files={}
for key,match in [('gulp','GULP*'),('eyes','Blinking*'),('huh','Huh*'),('crowd','Iconic*'),('chomp','Cartoon Chomp*'),('siu','SIUUU*')]:
 f=next(pathlib.Path('assets/audio/incoming/ronaldo_pele').glob(match))
 files[key]=dict(path=f.as_posix(),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='Creator supplied for private episode, no publication clearance')
 sp.run(['ffmpeg','-v','error','-y','-i',str(f),'-ar','48000','-ac','1','-t','8',str(P/(key+'.wav'))],check=True)
 sp.run(['ffmpeg','-v','error','-y','-i',str(f),'-ar','16000','-ac','1','-t','5',str(P/(key+'-check.wav'))],check=True)
(P/'user-files.json').write_text(json.dumps(files,indent=2))
