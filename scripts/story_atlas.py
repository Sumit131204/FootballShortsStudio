"""Internal source studies. Captures include cast, overlays and props. Never export as artwork."""
import json,hashlib,math,sys
from pathlib import Path
from reference_guide import D,ROOT,get

OUT=D/'storytelling'
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def capture():
    import cv2
    from PIL import Image,ImageDraw,ImageFont
    dest=OUT/'backgrounds'
    dest.mkdir(exist_ok=True)
    registry={v['id']:(ROOT/p,v['sha256']) for p,v in get('registry')['sources'].items()}
    sheets=[]
    manifest={'scope':'Internal study only. User-supplied recordings. Original authors and reuse rights unverified. No clip, audio, frame, logo or character may enter production from this folder. Frames include occlusions. No background reconstruction.',
              'tools':'OpenCV Apache 2.0, Pillow HPND, Arial Bold Microsoft Windows local font. FootyToons layout.','sources':{}}
    for k,a in get('storytelling/lessons').items():
        path,h=registry[k]
        assert path.name!='Screen Recording 2026-05-28 214612.mp4' and digest(path)==h==get('videos/'+k+'/metrics')['sha256'],k
        cap=cv2.VideoCapture(str(path))
        fps=cap.get(cv2.CAP_PROP_FPS)
        refs=a['scene']['frames']
        cols=min(4,len(refs))
        sheet=Image.new('RGB',(cols*292+16,92+math.ceil(len(refs)/cols)*550),'#112137')
        pen=ImageDraw.Draw(sheet)
        def label(x,y,txt,size=16,c='#f1f5ff'):
            pen.text((x,y),txt,font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',size),fill=c)
        label(16,12,k+'    /    '+a['title'],26)
        label(16,52,'FOOTYTOONS    /    INTERNAL STUDY ONLY     •     Recorded scene context     /     seconds',16,'#9ae4cd')
        records=[]
        cursor=0
        for i,r in enumerate(refs):
            frame=round(r['second']*fps)
            if frame<cursor:raise ValueError('Frames must be in order')
            while cursor<frame:
                if not cap.grab():raise ValueError((k,cursor))
                cursor+=1
            ok,bgr=cap.read()
            cursor+=1
            if not ok or abs(cap.get(cv2.CAP_PROP_POS_FRAMES)-1-frame)>1:raise ValueError((k,frame))
            if bgr.std()<4:raise ValueError(('blank frame',k,frame))
            im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
            im.thumbnail((280,498),Image.Resampling.LANCZOS)
            x=16+i%cols*292;y=84+i//cols*550
            sheet.paste(im,(x+(280-im.width)//2,y))
            label(x,y+504,str(r['second'])+' s    '+r['label'])
            records.append(dict(**r,frame=frame))
            if i in (0,len(refs)//2,len(refs)-1):sheets.append((k,r,im))
        cap.release()
        target=dest/(k+'.jpg')
        sheet.save(target,quality=92)
        manifest['sources'][k]=dict(path=path.relative_to(ROOT).as_posix(),sha256=h,fps=fps,frames=records,sheet_sha256=digest(target))
    board=Image.new('RGB',(6*212,7*405),'#112137')
    for i,(k,r,im) in enumerate(sheets):
        im.thumbnail((200,356),Image.Resampling.LANCZOS)
        x=i%6*212+6;y=i//6*405+8
        board.paste(im,(x,y))
        ImageDraw.Draw(board).text((x,y+360),k+'   /   '+str(r['second'])+' s',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',17),fill='#9ae4cd')
    board.save(dest/'index.jpg',quality=90)
    (dest/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf8')

def render():
    a=get('storytelling/lessons')
    timings=get('comedy-timing/profiles')
    out=['# FootyToons | Story and scene notebook','',
         'Internal analysis of fictional cartoons. The events described here are story actions. Verify real football separately. [Source register](../registry.json) · [Background contact sheets](backgrounds/index.jpg) · [Capture log and rights](backgrounds/manifest.json)','',
         'Use the [editorial workflow](../../../templates/stories/editorial.md) first. Start with a verified incident. Read across references for technique only after the cause and outcome are clear. Keep the story understandable with the sound off.','',
         '| Study | Story | Technique | Setting study |','|---|---|---|---|']
    for k,v in a.items():
        out.append(f"| [{k}](#{k.lower()}) | {v['title']} | {timings[k]['mechanism']} | [Frames](backgrounds/{k}.jpg) |")
    for k,v in a.items():
        sc=v['scene']
        out+=['','## '+k,'','### '+v['title'],'',v['setup']+' '+v['turn']+' '+v['payoff'],'',
              '**Writing lesson**  '+v['lesson'],'','**Avoid repeating this chain**  '+' → '.join(v['signature'])+'.','',
              '**Scene design**  '+sc['palette']+' '+sc['blocking'],'','**Original staging exercise**  '+sc['transfer'],'',
              f"[Full sheet](backgrounds/{k}.jpg) · [Cast](../characters/CAST.md#{k.lower()}) · [Timing and sound](../videos/{k}/review.md)",'',
              '| Start in seconds | Visible action |','|---:|---|']
        for b in timings[k]['beats']:out.append(f"| {b['start']:g} | {b['intent']} |")
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    if '--capture' in sys.argv:capture()
    (OUT/'STORIES.md').write_text(render(),encoding='utf8')
