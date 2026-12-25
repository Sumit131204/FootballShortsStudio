"""V4 private mix. Run from studio root. V2's archived cues are immutable inputs."""
from pathlib import Path
import sys,json,subprocess as sp,numpy as np,wave,hashlib
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
A=E/'audio'
V=C/'v4'
sys.path.insert(0,str(R/'scripts'))
from audio_rights import allowed
rate=48000
F=1600
N=1200*F
def read(p):return json.loads(p.read_text(encoding='utf8'))
def write(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def decode(p,limit=41):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',p,'-t',str(limit),'-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2)
def meter(p):
    log=sp.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-'],capture_output=True).stderr.decode()
    return {k:float(v) for k,v in json.loads(log[log.rindex('{'):log.rindex('}')+1]).items() if k in ['input_i','input_tp','input_lra']}
def save(p,x):
    assert np.max(abs(x))<1
    with wave.open(str(p),'wb') as w:
        w.setparams((2,2,rate,0,'NONE','NONE'))
        w.writeframes(np.rint(x*32767).astype('<i2').tobytes())
old=read(C/'v2/audio/audio_plan.json')
base=read(C/'v2/mix_sources.json')
rights=read(A/'user_rights.json')
incoming=R/'assets/audio/incoming/ronaldo_pele'
assert set(p.name for p in incoming.glob('*.mp3'))=={i['file'] for i in rights}
for i in rights:assert allowed(i,E.name,incoming/i['file'])
shots=read(E/'storyboard.json')['scenes']
sources={}
clips={}
events=[]
buses={k:np.zeros((N,2),np.float32) for k in ['music','sfx','vocals','ambience']}
def put(k,a,b,g,off,bus='sfx',fade=30,i=None,duck=False,attack=False):
    if i is not None:
        item=rights[i]
        path=incoming/item['file']
        info=dict(path=path.relative_to(R).as_posix(),sha256=item['sha256'],license=item['status'],authorization=item)
    else:
        info=base[k]
        path=R/info['path']
    if k not in sources:
        assert digest(path)==info['sha256']
        sources[k]=info
        clips[k]=decode(path,18)
    assert sources[k]==info
    y=clips[k][round(off*rate):round(off*rate)+(b-a)*F].copy()
    n=len(y)
    assert n>0 and abs(y).max()>.001
    y*=10**(g/20)/abs(y).max()
    y[:48]*=np.linspace(0,1,48)[:,None]
    tail=min(n,fade*48)
    y[-tail:]*=np.linspace(1,0,tail)[:,None]
    if duck:
        y*=np.interp(a+np.arange(n)/F,[0,46,53,90],[1,1,.185,.185])[:,None]
    entry=dict(id=k,path=info['path'],scene_id=next(s['scene_id'] for s in shots if s['start_frame']<=a<s['end_frame_exclusive']),start_frame=a,end_frame_exclusive=a+(n+F-1)//F,start_sec=a/30,end_sec=a/30+n/rate,samples=n,offset=off,bus=bus,reference_peak_db=g,fade_out_ms=fade,duck=duck)
    if attack:
        onset=np.flatnonzero(abs(y).max(axis=1)>.18*abs(y).max())[0]
        entry['attack_ms']=round(float(onset)/48,2)
        assert onset<F,entry
    events.append(entry)
    buses[bus][a*F:a*F+n]+=y
for c in old['cues']:
    k,a,b=c['id'],c['start_frame'],c['end_frame_exclusive']
    if k in ('counts','retired','earth','montage','harp','wind','day','drop','cloud') or (k=='pant' and a in (27,1049)) or (k=='steps' and a==453):
        put(k,a,b,{'harp':-18,'wind':-30,'montage':-16,'day':-26}.get(k,c['reference_peak_db']),c['offset'],c['bus'],c['fade_out_ms'])
    if k=='kick':put(k,a,a+7,-7 if a in (516,618,1025) else -12,2.665,i=2,attack=True)
    if k=='net':put(k,a,a+9,-15,.881,i=3,attack=True)
    if k=='click':put(k,a,a+7,-9,2.395,i=0,attack=True)
    if k=='buzz':
        put('buzz',a,a+8,-18,.853,i=13,fade=45,attack=True)
        put('ding',a+4,a+19,-12,1.098,i=9,fade=110,attack=True)
    if k=='dive':put(k,a,a+11,-10,1.806,i=17,attack=True)
    if k=='plant':put(k,a,a+8,-5 if a==61 else -12,5.61,i=14,attack=True)
    if k=='sip':put(k,a,a+19,-15,1.32,i=1,fade=60)
for a,b,g,offset in [(18,27,-15,4.55),(64,76,-19,4.85),(115,126,-15,4.55)]:
    put('cup',a,b,g,offset,i=12,attack=True)
put('brass',4,90,-15,2.295,'music',4,23,True)
put('crowd',0,90,-16,12,'ambience',4,19,True)
put('air',44,53,-16,.177,i=21)
put('siuuu',54,90,-5.5,2.85,'vocals',4,18)
put('choir',180,239,-20,.15,'ambience',340,7)
put('grass_steps',480,515,-11,1.91,i=4)
put('grass_steps',1186,1200,-12,3.37,i=4)
put('walk',780,805,-21,2.02,i=5)
put('panting',633,660,-11,.09,'vocals',70,8)
put('panting',1164,1185,-14,.09,'vocals',70,8)
put('sigh',727,750,-12,4.68,'vocals',120,11)
events.sort(key=lambda i:i['start_frame'])
mix=sum(buses.values())
peaks=abs(mix).reshape(-1,96).max(1)
env=np.zeros_like(peaks)
for i in range(len(peaks)):
    env[i]=max(peaks[i:i+6].max(),env[i-1]*.991)
gain=np.minimum(1,.23/np.maximum(env,.00001))
curve=np.interp(np.arange(N),np.arange(len(gain))*48,gain).astype('f')[:,None]
save(V/'premaster.wav',mix*curve)
raw=meter(V/'premaster.wav')
boost=min(-14-raw['input_i'], -1.65-raw['input_tp'])
curve*=10**(boost/20)
for k,x in buses.items():save(A/(k+'.wav'),x*curve)
save(A/'final_mix.wav',mix*curve)
sp.check_call(['ffmpeg','-y','-v','error','-i',A/'final_mix.wav','-c:a','aac','-b:a','192k','-movflags','+faststart',A/'final_mix.m4a'])
report={}
for p in [A/'final_mix.wav',A/'final_mix.m4a']:
    data=decode(p)
    stats=meter(p)
    stats['silence_peak']=[float(abs(data[a*F:b*F]).max()) for a,b in old['silence']]
    stats['sha256']=digest(p)
    report[p.name]=stats
print(report)
write(C/'validation.json',report)
write(C/'mix_sources.json',sources)
write(A/'audio_plan.json',dict(status='V4. V3 sources, refined picture',fps=30,rate=rate,master_gain_db=boost,silence=old['silence'],cues=events))
board=read(C/'board_cues.json')
board.update(status='V4. Use actual_cues for mix. Original editorial windows under cues.',actual_mix='audio/audio_plan.json',actual_cues=events)
write(E/'audio_cue_sheet.json',board)


