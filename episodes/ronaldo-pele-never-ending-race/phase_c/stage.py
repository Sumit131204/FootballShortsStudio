"""Independent stage layout. No character layers or live collector receipt."""
from pathlib import Path
import sys,json
from PIL import Image
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
sys.path.insert(0,str(R/'scripts'))
from production import compose,save,read
from direction import solve
shots=read(E/'storyboard.json')['scenes']
plan=dict(fps=30,frames=1200,camera=[],tracks=[],contacts=[],audio=[],effects=[],performance=[],captions=[])
assets={}
def layer(k,a,b,x,y,w,z,keys=None,depth=1):
    path='assets/'+('backgrounds/' if k in ('room','seat','heaven','training') else 'props/')+('' if k in ('practice_goal','football') else 'race_')+k+'.png'
    assets[k]=path
    with Image.open(R/path) as im:
        h=w*im.height/im.width
        opaque=im.mode!='RGBA'
    track=dict(id=k+str(a),keys=keys or [[a,x,y,1,0]],offset=[-w/2,-h/2],size=[w,h],start=a,end=b,z=z,depth=depth,opaque=opaque,frame_events=[[0,k]])
    plan['tracks'].append(track)
    return track
sizes='medium wide reaction wide two extreme medium wide wide wide wide medium close medium wide wide extreme close medium'.split()
for i,s in enumerate(shots):
    a,b=s['start_frame'],s['end_frame_exclusive']
    k=s['background_id']
    scale={2:1.12,5:1.14,6:1.06,11:1.08,12:1.16,13:1.08,16:1.12,17:1.18}.get(i,1)
    keys=[[a,270,480,scale,0]]
    if i==6:keys.extend([[422,270,480,scale,0],[451,270,480,1,0]])
    plan['camera'].append(dict(start=a,end=b,shot=sizes[i],cut='sound' if i in (2,5,16) else 'match' if i in (8,9,10) else 'hard',why=s['direction']['composition'],continuity=dict(place=k),bridge=s['direction']['purpose'],keys=keys))
    layer(k,a,b,270,480,550,0,depth=.5)
layer('board',0,90,267,121,332,2)
layer('bench',90,180,278,735,429,3)
for k,a,b in [('counter',180,225),('two',225,330),('four',586,600),('five',705,810),('last',1009,1020)]:
    layer(k,a,b,254,200,253,6,[[a,254,200,.87 if a!=180 else 1,0],[a+5,254,200,1,0,'overshoot']])
for a,b in [(480,540),(600,660),(1020,1065),(1164,1200)]:
    layer('cones',a,b,429,719,117,4)
for a,b in [(180,240),(240,330),(480,540),(540,600),(600,660),(660,720),(720,810),(975,1020),(1020,1065)]:
    goal=layer('practice_goal',a,b,377,448,316,2)
    if a in (720,240):
        if a==240:layer('football',295,330,0,0,67,5,[[295,-36,628,1,0],[317,241,628,1,438,'out'],[329,584,622,.91,980,'linear',16]])
        continue
    kick,hit,y,arc={180:(189,210,518,3),480:(516,525,395,38),540:(562,579,500,8),600:(618,627,423,24),660:(680,698,516,5),975:(984,1001,501,35),1020:(1025,1033,410,30)}[a]
    sy=372 if a==975 else 647
    keys=[[kick,245,sy,1,0],[hit,448,y,.78,420,'linear',arc],[hit+3,459,y+3,.74,464,'out'],[b-1,422,min(519,y+67),.78,488,'in']]
    if a in (540,660):keys[:0]=[[a,-33,sy,1,-410]]
    layer('football',a,b,0,0,66,5,keys)
    goal['keys']+=[[hit,377,448,1,0],[hit+2,380,447,1.015,0,'out'],[hit+7,377,448,1,0,'settle']]
    plan['contacts'].append(dict(id='net'+str(a),start=hit,end=hit+1,a=['football'+str(a),'center'],b=['practice_goal'+str(a),'target'],tolerance=.1))
    goal['anchors']={'target':[71,y-448]}
    plan['tracks'][-1]['anchors']={'center':[0,0]}
# Divide along the diagonal negative space between the two painted gloves.
seam=[[69,0],[69,28],[54,48],[39,56],[37,65],[37,95]]
for a,x,y,poly in [(743,301,527,[[0,0],*seam,[0,95]]),(756,330,516,[*seam,[95,95],[95,0]])]:
    layer('gloves',a,810,0,0,95,5,[[a,x-19,400,1,-28],[a+7,x,y,1,5,'in'],[a+11,x+5,y,1,0,'out',6]])['mask']=poly
def stamp(f):
    ms=round(f*1000/30)
    return f'00:00:{ms//1000:02},{ms%1000:03}'
srt=[]
for a,b,txt in [(0,33,'PARODY'),(47,80,'SIUUU!'),(254,295,'That counts too, right?'),(814,882,'Pelé! You’re supposed|to be retired!'),(908,969,'Retired from Earth,|my friend.')]:
    lines=txt.split('|')
    srt.extend([str(len(srt)//4+1),stamp(a)+' --> '+stamp(b),'\n'.join(lines),''])
    for i,line in enumerate(lines):plan['captions'].append(dict(start=a,end=b,text=line,y=96+44*i))
(C/'captions.srt').write_text('\n'.join(srt),encoding='utf8')
save(C/'stage.json',plan)
frames,report=solve(plan)
for f in range(1200):
    assert sum(v[f][4] for k,v in frames.items() if k.startswith(('room','seat','training','heaven')))==1
for hit in [189,317,516,562,618,680,984,1025]:
    assert any(v['id']=='kick' and v['start_frame']==hit for v in read(E/'audio/audio_plan.json')['cues'])
save(C/'stage_assets.json',assets)
print(len(plan['tracks']),report['max_anchor_error_px'])
compose(plan,C,assets,{},'',0,1200)

if '--proof' in sys.argv:
    from production import render
    test=C/'gloves'
    test.mkdir(exist_ok=True)
    render(compose(plan,test,assets,{},'',738,784),test/'proof.mp4',False)
