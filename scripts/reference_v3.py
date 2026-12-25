"""Read-only video analysis. Only still sheets, metrics and probes persist."""
from pathlib import Path
import cv2 as c, numpy as n, subprocess as sp, json, csv
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'references/images/v3'
D.mkdir(exist_ok=True,parents=True)
paths=[ROOT/'references/creative-v3'/f'Screen Recording 2026-12-25 {stamp}.mp4' for stamp in ('101603','102033','102248')]+[ROOT/'exports'/p for p in ['ronaldo_pele_preview_v4.mp4','final/ronaldo_pele_never_ending_race_FINAL.mp4','bruno_expression_test_v2.mp4','animation_test_v1.mp4','bruno_direction_v3/bruno_direction_v3.mp4','validation/after_you_animation_test_10s.mp4']]
def tile(im,label,w=132,h=235):
    im=c.resize(im,(w,h),interpolation=c.INTER_AREA)
    c.rectangle(im,(0,0),(96,16),(0,0,0),-1)
    return c.putText(im,label,(2,13),0,.41,(255,255,255),1,c.LINE_AA)
def sheet(name,ims,cols):
    while len(ims)%cols: ims.append(n.zeros_like(ims[0]))
    c.imwrite(str(D/(name+'.jpg')),n.vstack([n.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,94])
def scan(key,p):
    v=c.VideoCapture(str(p))
    fps=v.get(5)
    prev=None
    frames=[]
    rows=[]
    while True:
        ok,im=v.read()
        if not ok: break
        i=len(rows)
        if i%round(fps)==0: frames.append(tile(im,f'{key} {i/fps:.1f}',108,192))
        g=c.cvtColor(c.resize(im,(180,320),interpolation=c.INTER_AREA),c.COLOR_BGR2GRAY)[12:-16,6:-10]
        diff=c.absdiff(g,prev if prev is not None else g)
        rows.append([i,round(i/fps,4),round(float(diff.mean()),3),round(float((diff>16).mean()),4)])
        prev=g
    sheet(key,frames,min(len(frames),10))
    with (D/(key+'.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['frame','s','mad','fraction16']);w.writerows(rows)
    print(key,p.name,len(rows),fps,flush=True)
def sound(key,p):
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration,bit_rate:stream=codec_name,width,height,r_frame_rate,sample_rate,start_time,duration','-of','json',str(p)]))
    meta['file']=p.name
    (D/(key+'.json')).write_text(json.dumps(meta,indent=2))
    if not any('sample_rate' in x for x in meta['streams']): return
    a=n.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','-']),'<f4')
    x=a[:len(a)//800*800].reshape(-1,800)
    mag=abs(n.fft.rfft(x*n.hanning(800)))
    flux=n.maximum(n.diff(mag,axis=0,prepend=0),0).sum(1)
    db=20*n.log10(n.sqrt((x*x).mean(1))+1e-9)
    ac=n.correlate(flux-flux.mean(),flux-flux.mean(),'full')[len(x)-1:]
    l=max(range(7,21),key=lambda i:ac[i])
    print(key,round(db.min()),round(db.max()),'lag',l,round(ac[l]/ac[0],3),'quiet',len(db[db<-50]),'peaks',sorted(n.argsort(flux)[-10:]/20))
    n.savetxt(D/(key+'-audio.csv'),n.c_[n.arange(len(x))/20,db,flux,mag.argmax(1)*20],fmt='%.3f',delimiter=',',header='s,rms_dbfs,flux,peak_hz')
if __name__=='__main__':
    import sys
    for k,p in zip('ABCVFEDXT',paths):
        (sound if 'audio' in sys.argv else scan)(k,p)
