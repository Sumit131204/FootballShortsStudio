import json,subprocess as sp,hashlib,numpy as np,wave
from pathlib import Path
B=Path(__file__).parent
def wav(p,y,sr=16000):
 with wave.open(str(p),'wb') as w:
  w.setparams((1,2,sr,0,'NONE',''));w.writeframes(y.astype('<i2').tobytes())
out=[]; clips=[]
for p in sorted(Path('assets/audio/incoming/ronaldo_pele').rglob('*.mp3'))+sorted(B.glob('music-6s-*.wav')):
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
 a=info['streams'][0];sr=int(a['sample_rate'])
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-']),'<i2')
 y=x[:16000*15].astype(float);i=max(0,np.argmax(abs(y))-6000) if len(out)<24 else 0
 clips.extend([np.zeros(4000),y[i:i+(24000 if len(out)<24 else 96000)]*23000/max(abs(y))])
 out.append(dict(file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),duration=round(len(x)/16000,3),rate=sr,codec=a['codec_name'],channels=a['channels'],tags=info['format'].get('tags'),sample_start=i/16000,mono16k_peak_db=round(20*np.log10(max(abs(int(x.min())),int(x.max()))/32768),2),rms_db=round(10*np.log10(np.mean(x.astype('f')**2)/32768**2),2)))
 if len(out) in [8,16,24,26]:wav(B/f'listen{len(out)}.wav',np.concatenate(clips));clips=[]
(B/'inspection.json').write_text(json.dumps(out,indent=2,default=float))


