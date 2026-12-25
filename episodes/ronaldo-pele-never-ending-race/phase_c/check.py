from pathlib import Path
import json,sys,hashlib,subprocess as sp,cv2,numpy as np
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
v=sys.argv[1]
p=R/'exports'/('ronaldo_pele_preview_'+v+'.mp4')
def probe(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,pix_fmt,r_frame_rate,duration,nb_frames,sample_rate,channels,start_time','-of','json',file]))['streams']
def pcm(file):
    return sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-vn','-ar','48000','-ac','2','-f','s16le','-'])
streams=probe(p)
print(streams)
audio=pcm(p)
assert audio==pcm(E/'audio/final_mix.m4a')
stems={k:probe(E/'audio'/(k+'.wav')) for k in ('music','ambience','vocals','sfx')}
raw=sp.Popen(['ffmpeg','-v','error','-xerror','-i',p,'-an','-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE)
diff=[]
blank=[]
prev=None
while True:
    buf=raw.stdout.read(540*960)
    if not buf:break
    im=np.frombuffer(buf,np.uint8).reshape(960,540)
    if im.std()<12:blank.append(len(diff))
    thumb=cv2.resize(im,(135,240),interpolation=cv2.INTER_AREA)
    diff.append(round(float(cv2.absdiff(prev,thumb).mean()),3) if prev is not None else 0)
    prev=thumb
assert raw.wait()==0
data=p.read_bytes()
result=dict(path=p.name,sha256=hashlib.sha256(data).hexdigest(),faststart=data.find(b'moov')<data.find(b'mdat'),streams=streams,stems=stems,frames=len(diff),low_variance_frames=blank,audio_pcm_match=True,audio=json.loads((C/'validation.json').read_text()),deadpan_mean_delta=float(np.mean(diff[1119:1164])),cuts=[i for i,x in enumerate(diff) if x>18],frame_change=diff)
(C/v/'technical.json').write_text(json.dumps(result,indent=2))
print(len(diff),blank[:8],result['deadpan_mean_delta'],result['cuts'][:70])
assert not blank and len(diff)==1200 and streams[0]['width']==540 and streams[0]['height']==960 and streams[0]['codec_name']=='h264' and streams[0]['r_frame_rate']=='30/1' and streams[1]['codec_name']=='aac'
