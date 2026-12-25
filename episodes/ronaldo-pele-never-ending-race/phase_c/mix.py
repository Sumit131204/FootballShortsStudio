"""Run with the studio venv from the workspace root. Editorial audio only."""
from pathlib import Path
import json, hashlib, subprocess as sp, wave, re
import numpy as np
C=Path(__file__).resolve().parent
E=C.parent
A=E/'audio'
R=E.parents[1]
rate=48000
F=1600
N=1200*F
def read(p):return json.loads(p.read_text(encoding='utf8'))
def write(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def decode(p):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2)
def meter(p):
    log=sp.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-'],capture_output=True).stderr.decode()
    return {k:float(v) for k,v in json.loads(log[log.rindex('{'):log.rindex('}')+1]).items() if k in ['input_i','input_tp','input_lra']}
def save(p,x):
    assert np.max(abs(x))<1
    with wave.open(str(p),'wb') as w:
        w.setparams((2,2,rate,0,'NONE','NONE'))
        w.writeframes(np.rint(x*32767).astype('<i2').tobytes())
sources=read(A/'sources.json')
for i in sources.values():
    assert digest(R/i['source'])==i['source_sha256'] and digest(R/i['path'])==i['sha256']
incoming=R/'assets/audio/incoming'
assert {p.name:digest(p) for p in (incoming/'ronaldo_pele').iterdir() if p.is_file()}=={i['file']:i['sha256'] for i in read(incoming/'ronaldo_pele_review.json')}
for k,name in [('montage','music-11s-138f1fd94e36.wav'),('harp','music-6s-3fa5a5f28e9e.wav')]:
    p=C/name
    sources[k]=dict(path=p.relative_to(R).as_posix(),sha256=digest(p),author='FootballShortsStudio via OpenAI Sound',license='Sound output terms')
write(C/'mix_sources.json',sources)
clips={k:decode(R/i['path']) for k,i in sources.items()}
board=read(C/'board_cues.json')
shots=read(E/'storyboard.json')['scenes']
buses={k:np.zeros((N,2),np.float32) for k in ['music','sfx','vocals','ambience']}
events=[]
def put(k,a,b,g,off=0,bus='sfx',fade=15):
    x=clips[k]
    j=round(off*rate)
    n=min((b-a)*F,len(x)-j)
    assert n>0
    y=x[j:j+n].copy()
    y*=10**(g/20)/np.max(abs(x))
    assert np.max(abs(x))>.0005, 'Near-silent source '+k
    if k=='siuuu':
        y[:3700]*=np.interp(np.arange(3700),[0,3200,3700],[16,16,1])[:,None]
        y*=np.interp(np.arange(n),[0,21500,25900,33000,42000],[1,1,.48,.48,1])[:,None]
    y[:48]*=np.linspace(0,1,48)[:,None]
    tail=min(n,fade*48)
    y[-tail:]*=np.linspace(1,0,tail)[:,None]
    buses[bus][a*F:a*F+n]+=y
    events.append(dict(id=k,scene_id=next(s['scene_id'] for s in shots if s['start_frame']<=a<s['end_frame_exclusive']),start_frame=a,end_frame_exclusive=a+(n+F-1)//F,start_sec=a/30,end_sec=(a*F+n)/rate,samples=n,offset=off,bus=bus,reference_peak_db=g,fade_out_ms=fade,path=sources[k]['path']))
gains=dict(cup=-11,brass=-15,crowd=-17,air=-19,siuuu=-8,plant=-4,buzz=-10,wind=-28,kick=-6,dive=-12,net=-13,click=-8,counts=-4,cloud=-18,steps=-9,day=-22,sip=-14,ding=-14,pant=-12,drop=-12,retired=-6,earth=-4)
trim=dict(siuuu=.10,kick=.128,net=.033,plant=.155,cup=.106,click=.087,steps=.106,dive=.122,sip=.22,crowd=.28,wind=.7,earth=.24)
for c in board['cues']:
    k,a,b=c['id'],c['start_frame'],c['end_frame_exclusive']
    if k=='ding':continue
    if k=='dive':a,b=(214,235) if a==204 else (581,599)
    if k=='air':a,b=34,48
    if k=='siuuu':a=46
    if k=='steps' and a==480:b=516
    if k=='cup' and a==16:a=18
    if k=='pant' and a==1164:b=1185
    put(k,a,b,gains[k]+({562:-4,680:-5,984:-4,763:-2,317:-4}.get(a,0)),trim.get(k,0),{'voice':'vocals','sfx':'ambience' if k=='crowd' else 'sfx'}.get(c['bus'],c['bus']),4 if b==90 else 30)
for a in (90,330,586,705,1065):
    if a in (586,705):put('buzz',a,a+11,-14)
    put('ding',a+4,a+15,-14)
for a in (579,698):put('net',a,a+12,-15,.033)
for a,b in [(27,43),(1049,1065)]:put('pant',a,b,-13,.06,'vocals')
put('pant',728,750,-16,1.07,'vocals',85)
put('steps',780,803,-13,.41)
put('harp',178,240,-14,0,'music',440)
put('montage',480,779,-14,0,'music',540)
for hit in events:
    if hit['id'] in ('kick','click','net','plant','cup','dive','buzz','ding'):
        start=hit['start_frame']*F
        v=clips[hit['id']][round(rate*hit['offset']):]
        onset=np.flatnonzero(abs(v).max(axis=1)>.1)[0]
        hit['attack_ms']=round(float(onset)/48,2)
        assert onset<F,hit
events.sort(key=lambda i:i['start_frame'])
# Linked peak control shared across stems, with lookahead and release.
mix=sum(buses.values())
peaks=abs(mix).reshape(-1,96).max(1)
env=np.zeros_like(peaks)
for i in range(len(peaks)):
    env[i]=max(peaks[i:i+6].max(),env[i-1]*.991)
gain=np.minimum(1,.22/np.maximum(env,.00001))
curve=np.interp(np.arange(N),np.arange(len(gain))*48,gain).astype('f')[:,None]
save(C/'listen.wav',mix*curve)
raw=meter(C/'listen.wav')
boost=min(-14-raw['input_i'], -1.5-raw['input_tp'])
curve*=10**(boost/20)
for k,x in buses.items():save(A/(k+'.wav'),x*curve)
save(A/'final_mix.wav',mix*curve)
sp.check_call(['ffmpeg','-y','-v','error','-i',A/'final_mix.wav','-c:a','aac','-b:a','192k','-movflags','+faststart',A/'final_mix.m4a'])
report={}
for p in [A/'final_mix.wav',A/'final_mix.m4a']:
    data=decode(p)
    stats=meter(p)
    stats['stream']=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=sample_rate,channels,duration,codec_name','-of','json',p]))['streams'][0]
    stats['silence_peak']=[float(abs(data[a*F:b*F]).max()) for a,b in board['silence']]
    stats['sha256']=digest(p)
    report[p.name]=stats
print(report)
write(C/'validation.json',report)
write(A/'audio_plan.json',dict(status='Board sync only. No picture verification.',fps=30,rate=rate,master_gain_db=boost,silence=board['silence'],cues=events))
board.update(status='Phase C V2. Original board windows retained under cues. Use actual_cues for mix, including music across cuts.',actual_mix='audio/audio_plan.json',actual_cues=events)
write(E/'audio_cue_sheet.json',board)



