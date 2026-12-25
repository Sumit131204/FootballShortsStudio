from pathlib import Path
import json,subprocess as sp,hashlib,numpy as np,wave
B=Path(__file__).parent.relative_to(Path.cwd()); E=B.parent; A=E/'audio'; A.mkdir(exist_ok=True)
def save(p,t):p.write_text(t,encoding='utf8')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf8'))
notes='dry click|bubbling suction|low impact with air|crack and mesh rustle|short running impacts|noisy rustling stride|glissando with preview watermark|sustained choir chord|panting|electronic high ping|hard clunk with second knock|long male exhalation|metal clatter|single motor buzz|dull landing thump|two note chime|pitch skid|soft thud in grass|shout over crowd|sustained crowd roar|cartoon rising twang|air swipes|birds with distant voices|brass phrase'.split('|')
uses='S15|S09|S08|S08|S08|S12|omit|omit|S13|omit|S12|S19|S02|S03|S02|omit|omit|S04|S02|S02|omit|S02|S08|S02'.split('|')
rows=load(B/'inspection.json')[:24]
md=['# Audio rights and incoming inspection','','All 24 originals retained under assets/audio/incoming/ronaldo_pele. Full mono decode, measured at 16 kHz. Listened to up to 1.5 seconds near an early peak per file. No creator or license evidence in tags or adjacent files. All on hold including branded audio and the watermark. Matches indicate possible functions only.','','|File|Seconds|Codec / Hz / channels|Peak / RMS dBFS|Heard|Fit|','|---|---:|---|---|---|---|']
for x,n,u in zip(rows,notes,uses):
 p=Path('assets/audio/incoming/ronaldo_pele')/x['file'];assert digest(p)==x['sha256']
 x.update(path=p.as_posix(),heard=n,fit=u,status='reference_only',author='unknown',license='unverified')
 md.append('|{file}|{duration}|{codec} / {rate} / {channels}|{mono16k_peak_db:.1f} / {rms_db:.1f}|{heard}|{fit}|'.format(**x))
save(Path('assets/audio/incoming/ronaldo_pele_review.json'),json.dumps(rows,indent=2))
F=Path('assets/sound-effects/ronaldo_pele'); mix={Path(x['file']).stem:x for x in load(F/'effects.json')}
for x in mix.values():assert digest(Path(x['file']))==x['sha256']
md+=['','Mixkit Sound Effects Free License. Internal use in edited productions. Retain [per-file author, source, terms and hashes](../../assets/sound-effects/ronaldo_pele/effects.json). Original studio net, ding and daylight from [studio log](../after-you-001/LICENSES.md). Sound outputs by FootballShortsStudio using OpenAI Sound under account terms, fictional stock voices and original fanfare. No impersonation. FFmpeg PCM edits and gain changes. No third-party music needed.']
save(E/'AUDIO_LICENSES.md','\n'.join(md))
files={};clips=[]
def add(k,p,start=0,length=3,speed=1):
 p=Path(p);y=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-af',f'atrim=start={start}:duration={length},asetpts=PTS-STARTPTS,atempo={speed}','-ar','48000','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2).copy()
 y*=.62/abs(y).max();y[:96]*=np.linspace(0,1,96)[:,None];y[-480:]*=np.linspace(1,0,480)[:,None]
 dest=A/(k+'.wav');z=(y*32767).astype('<i2')
 with wave.open(str(dest),'wb') as w:w.setparams((2,2,48000,0,'NONE',''));w.writeframes(z.tobytes())
 files[k]=dict(path=dest.as_posix(),source=p.as_posix(),source_sha256=digest(p),sha256=digest(dest),offset=start,seconds=round(len(y)/48000,4),tempo=speed,license='Mixkit SFX Free' if p.stem in mix else 'Sound output terms' if p.parent==B else 'studio original')
 clips.extend([np.zeros(3200),z[:72000:3,0]])
for k,i,d in [('crowd',3022,2),('kick',2108,.9),('air',1490,.6),('dive',2498,.9),('plant',1922,.65),('steps',1921,2),('pant',2232,3),('sip',3207,1),('wind',2658,8),('click',1131,.7),('cup',3166,1),('drop',534,.64),('cloud',534,1.5)]:add(k,F/f'{i}.wav',0,d)
for k,n in [('net','sfx_net_swish'),('ding','sfx_onside_ding'),('day','ambience_daylight')]:add(k,f'episodes/after-you-001/audio/{n}.wav',1.54 if k=='net' else 0,.55 if k=='net' else 6)
for k,n,t,d,s in [('siuuu','6s-fb8b0af6f612',0,1.78,1.18),('retired','6s-fb8b0af6f612',2.84,2.82,1.16),('counts','6s-165ad2dfc433',.15,1.98,1),('earth','6s-165ad2dfc433',3.25,2.7,1.11),('brass','3s-92bc587aad7a',0,2.55,1)]:add(k,B/f'music-{n}.wav',t,d,s)
add('buzz',F/'1152.wav',.05,.48,1.35)
save(A/'sources.json',json.dumps(files,indent=2))
with wave.open(str(B/'prepared.wav'),'wb') as w:w.setparams((1,2,16000,0,'NONE',''));w.writeframes(np.concatenate(clips).astype('<i2').tobytes())
save(E/'AUDIO_ASSET_MANIFEST.md','# Prepared stems\n\n48 kHz stereo PCM16. Peak target −4.15 dBFS per stem. No mix. [Edit records](audio/sources.json) · [Rights](AUDIO_LICENSES.md)\n\n'+'\n'.join(f"- [{k}]({v['path'].split(E.name+'/')[1]}) · {v['seconds']} s · {v['license']} · {v['source']}" for k,v in files.items()))
save(E/'MISSING_AUDIO.md','# Exceptions\n\nNo missing mandatory cues. Glove drops use a soft impact substitute. Phone uses a shortened Mixkit vibration hit. Brass is original. Unverified MP3s excluded. Silence at 29.5–30 and 36.5–38.8 seconds. Preserve room for timing adjustments.')

