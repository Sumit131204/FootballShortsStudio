"""Local read-only media indexing. No audio or moving imagery exported."""
import hashlib,json,subprocess,itertools
from pathlib import Path
import numpy as np,cv2 as cv
R=Path(__file__).resolve().parents[1]
D=R/'research/reference-intelligence'
V=D/'videos'
EXCLUDE='screen recording 2026-05-28 214612.mp4'
def save(p,x):
    p.parent.mkdir(exist_ok=True,parents=True)
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf8')
    tmp.replace(p)
def load(p,default=None):
    return json.loads(p.read_text(encoding='utf8')) if p.exists() else default
def runs(mask,rate,minimum):
    return [[round(a/rate,3),round(b/rate,3)] for a,b in np.flatnonzero(np.diff(np.r_[0,mask,0])).reshape(-1,2) if b-a>=minimum*rate]
def peaks(arr,gap,count):
    out=[]
    for i in np.argsort(arr)[::-1]:
        if arr[i]>0 and all(abs(i-j)>=gap for j in out):out.append(int(i))
        if len(out)==count:break
    return sorted(out)
def audio(p,d):
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','-'])
    a=np.frombuffer(raw,'<f4')
    x=a[:len(a)//800*800].reshape(-1,800)
    db=20*np.log10(np.sqrt((x*x).mean(1))+1e-9)
    spec=abs(np.fft.rfft(x*np.hanning(800)))
    flux=np.maximum(np.diff(spec,axis=0,prepend=0),0).sum(1)
    ac=np.correlate(flux-flux.mean(),flux-flux.mean(),'full')[len(x)-1:]
    lag=int(np.argmax(ac[7:21]))+7
    np.savetxt(d/'sound.csv',np.c_[np.arange(len(x))/20,db,flux,spec.argmax(1)*20],delimiter=',',fmt='%.3f',header='s,rms_dbfs,flux,strongest_hz')
    return dict(rms_dbfs=round(float(10*np.log10((a*a).mean()+1e-16)),2),p10_p95_dbfs=np.percentile(db,[10,95]).round(2).tolist(),quiet=runs(db<-50,20,.1),onsets=[i/20 for i in peaks(flux,7,18)],pulse_candidate=[round(1200/lag),round(float(ac[lag]/max(ac[0],1e-8)),3)])
def sheet(path,frames,indices,fps,cols,w):
    tiles=[]
    for i in indices:
        t=cv.resize(frames[i],(w,round(w*16/9)))
        cv.rectangle(t,(0,0),(58,14),(0,0,0),-1)
        cv.putText(t,'%.2f'%(i/fps),(1,11),0,.36,(255,255,255),1,cv.LINE_AA)
        tiles.append(t)
    while len(tiles)%cols:tiles.append(np.zeros_like(tiles[0]))
    cv.imwrite(str(path),np.vstack([np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]))
def scan(p,d):
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,avg_frame_rate,start_time,duration,sample_rate:format=duration','-of','json',str(p)]))
    au=audio(p,d) if any('sample_rate' in s for s in meta['streams']) else {}
    cap=cv.VideoCapture(str(p)); fps=cap.get(5)
    frames=[]; changes=[]; hashes=[]; prev=None
    while True:
        ok,im=cap.read()
        if not ok:break
        t=cv.resize(im,(144,256))
        g=cv.cvtColor(t,cv.COLOR_BGR2GRAY)[10:240,6:136]
        delta=cv.absdiff(g,prev if prev is not None else g)
        local=cv.resize(delta,(13,23),interpolation=cv.INTER_AREA)
        changes.append([float(delta.mean()),float((delta>20).mean()),float(local.max())])
        if len(frames)%round(fps/4)==0:
            h=cv.resize(g,(9,8),interpolation=cv.INTER_AREA)
            hashes.append(int.from_bytes(np.packbits(h[:,1:]>h[:,:-1]).tobytes(),'big'))
        frames.append(t);prev=g
    cap.release()
    diff,area,local=np.array(changes).T
    seconds=len(frames)/fps
    np.savetxt(d/'motion.csv',np.c_[np.arange(len(frames))/fps,diff,area,local],delimiter=',',fmt='%.4f',header='s,MAD,fraction20,max_block')
    cuts=peaks(diff*(area>.42)*(diff>23),fps*.24,50)
    focus=local*(area<.38)+diff*.25
    for s in au.get('onsets',[]):
        focus[int(s*fps):int(s*fps)+4]*=1.35
    keys=peaks(focus,fps*1.7,6) or [0]
    sheet(d/'overview.jpg',frames,sorted(set(list(range(1,len(frames),round(fps*1.35)))+cuts+[len(frames)-2])),fps,8,108)
    sheet(d/'detail.jpg',frames,[min(len(frames)-1,max(0,k+j)) for k in keys for j in [-6,-2,-1,0,1,2,5,10]],fps,8,104)
    active=np.where(np.max([cv.cvtColor(t,cv.COLOR_BGR2GRAY) for t in frames[::15]],axis=0)>32)
    if not active[0].size: raise ValueError('No active picture '+str(p))
    return dict(probe=meta,seconds=round(seconds,3),fps=fps,active_bbox_144x256=[int(a) for a in [active[1].min(),active[0].min(),active[1].max()+1,active[0].max()+1]],cuts=[round(i/fps,3) for i in cuts],holds=runs(area<.002,fps,.35),updates_per_s=round(float((area>.01).sum()/seconds),2),details=[round(i/fps,3) for i in keys],sound=au,hashes=hashes,step=round(fps/4)/fps)
def overlap(a,b,same=False):
    x,y=a['hashes'],b['hashes']
    hits=[]
    for shift in range(8 if same else 8-len(y),len(x)-7):
        i=max(0,shift);j=max(0,-shift)
        pairs=list(zip(x[i:],y[j:]))
        for start,end in runs([(u^v).bit_count()<=9 for u,v in pairs],1,8):
            if len(set(x[i+int(start):i+int(end)]))>=4:
                hits.append([round((i+start)*a['step'],2),round((j+start)*b['step'],2),round((end-start)*a['step'],2)])
    return sorted(hits,key=lambda z:-z[2])[:4]
def main():
    V.mkdir(parents=True,exist_ok=True)
    files=sorted(p for p in (R/'references/creative-v3').rglob('*') if p.is_file() and not p.is_symlink() and p.suffix.lower() in {'.mp4','.mov','.webm','.mkv'} and p.name.casefold()!=EXCLUDE)
    previous=load(D/'registry.json',{})
    old=previous.get('sources',{})
    ids={v['sha256']:v['id'] for v in old.values()}
    for m in V.glob('*/metrics.json'):ids[load(m)['sha256']]=m.parent.name
    sources={};data={}
    for p in files:
        with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
        k=ids.setdefault(h,'R%02d'%(1+max([int(s[1:]) for s in ids.values()] or [0])))
        d=V/k;d.mkdir(exist_ok=True)
        m=d/'metrics.json'
        if not m.exists() or not all((d/n).exists() for n in ['motion.csv','overview.jpg','detail.jpg']+(['sound.csv'] if load(m).get('sound') else [])):
            save(D/'PROGRESS.json',dict(next='scan '+p.name,completed=list(data)))
            save(m,dict(scan(p,d),sha256=h,original=p.name))
        data[k]=load(m)
        sources[p.relative_to(R).as_posix()]=dict(id=k,sha256=h)
        print(k,flush=True)
    hits={}
    for i,j in itertools.combinations_with_replacement(data,2):
        pair=i+' '+j
        matches=(previous.get('overlap_candidates',{}).get(pair,[]) if pair in previous.get('checked_pairs',[]) else overlap(data[i],data[j],i==j))
        if matches:hits[i+' '+j]=matches
    save(D/'registry.json',dict(sources=sources,overlap_candidates=hits,checked_pairs=[i+' '+j for i,j in itertools.combinations_with_replacement(data,2)]))
    pending=[i for i in data if not (V/i/'review.md').exists()]
    if (D/'studies.json').exists():
        from reference_publish import publish
        publish()
    else:save(D/'PROGRESS.json',dict(discovered=len(files),measured=list(data),pending=pending))
if __name__=='__main__':main()
