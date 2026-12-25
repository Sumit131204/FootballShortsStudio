"""C.1 picture refinements on the immutable uploaded V3 cast and timeline."""
from pathlib import Path
import sys,copy,json,math
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
V=C/'v4'
sys.path.insert(0,str(R/'scripts'))
from production import compose,render,read,save
from direction import solve,point,sample
p,parts,assets=[read(C/'v3'/f'{x}.json') for x in ('picture','parts','bindings')]
tracks=p['tracks']
def T(name):return next(t for t in tracks if t['id']==name)
def K(name,*keys):
    T(name)['keys']=[list(k) for k in keys]
def span(name,a,b):
    T(name).update(start=a,end=b)
def angle(name,*pairs):
    x,y,s=T(name)['keys'][0][1:4]
    K(name,*[(f,x,y,s,r,*curve) for f,r,*curve in pairs])
def hinge(name,xy,moving,base,angles,tag='bend',behind=False):
    t=T(name)
    child=copy.deepcopy(t)
    x,y=xy
    child.update(parent=name,id=name+tag,keys=[[a,x+t['offset'][0],y+t['offset'][1],1,r,*curve] for a,r,*curve in angles],offset=[-x,-y],mask=moving,z=t['z']+(-1 if behind else 1))
    t['mask']=base
    tracks.append(child)
    return child
def upper(name,x,y,split,angles,overlap=5):
    w,h=T(name)['size']
    return hinge(name,(x,y),[[0,0],[w,0],[w,split],[0,split]],[[0,split-overlap],[w,split-overlap],[w,h],[0,h]],angles)
def overlay(uid,a,b,x,y,html):
    tracks.append(dict(id=uid,start=a,end=b,z=250,depth=0,keys=[[a,x,y,1,0]]))
    parts[uid]=html
# Typography stays in screen coordinates. The title sits above the trophy room.
tracks.remove(T('board0'))
p['captions']=p['captions'][2:]
overlay('tally',0,46,41,80,'<div style="width:438px;background:#102038fa;border:3px solid #f4c866;border-radius:16px;padding:10px 12px;text-align:center;box-shadow:0 5px #592d19;color:#fff6dc;font:900 27px Arial,sans-serif"><span style="color:#ffd770">38 TROPHIES</span> · 992 GOALS<br><span style="font-size:35px;color:#fff">8 TO GO</span><br><span style="font:700 15px Arial;color:#fde0a3;letter-spacing:1px">PARODY &nbsp; / &nbsp; 23 DEC 2026 &nbsp; / &nbsp; GOAL.COM</span></div>')
overlay('shout',54,76,53,600,'<div style="width:400px;text-align:center;color:#ffe58c;font:italic 1000 54px Arial,sans-serif;-webkit-text-stroke:7px #291a18;paint-order:stroke;transform:rotate(-5deg)">SIUUU!</div>')
overlay('traininglabel',480,515,53,118,'<div style="background:#132338ef;border-left:7px solid #ffda69;padding:9px 16px;color:white;font:900 23px Arial;letter-spacing:2px">TRAINING</div>')
# Torso compresses above fixed legs. Arms, fingers and cup remain integral.
K('cast_lift0',[0,258,850,1.265,0])
K('cast_lift0joint',[0,2,-167,.97,-5],[6,2,-164,.965,-6],[18,2,-183,1.027,2,'out'],[22,2,-178,1.01,-1],[30,2,-178,1.01,0],[35,2,-166,.985,2,'in'])
# The base around the cup needs overlap to stay closed during the upstroke.
T('cast_lift0')['mask']=[[0,279],[225,279],[226,295],[302,295],[305,279],[512,279],[512,479],[0,479]]
T('cast_lift0joint')['mask']=[[0,0],[512,0],[512,282],[305,282],[300,309],[217,309],[215,282],[0,282]]
# Compress on bent knees, leaving shoes at floor level.
K('cast_dip36',[36,265,850,1.35,0])
hinge('cast_dip36',(143,310),[[0,293],[168,304],[171,479],[0,479]],[[0,0],[512,0],[512,479],[169,479],[166,317],[0,319]],[(36,5),(41,-4),(45,3)],'left')
t=T('cast_dip36')
left=copy.deepcopy(T('cast_dip36left'))
left.update(id='cast_dip36right',mask=[[290,303],[512,296],[512,479],[290,479]],offset=[-327,-312],keys=[[36,86.5,-140,1,-6],[41,86.5,-140,1,5],[45,86.5,-140,1,-2]])
tracks.append(left)
t['mask']=[[0,0],[512,0],[512,315],[293,315],[288,479],[171,479],[166,315],[0,319]]
K('cast_dip36',[36,265,846,1.35,0],[41,265,850,1.35,0],[45,265,829,1.35,0,'in'])
span('cast_jump46',46,54)
K('cast_jump46',[46,263,813,1.27,-3],[53,267,744,1.27,0,'out'])
span('cast_siuuu61',54,76)
K('cast_siuuu61',[54,267,750,1.28,0],[61,267,849,1.28,0,'in'])
upper('cast_siuuu61',239,355,358,[(54,-2),(61,0),(64,2),(69,-1),(74,0)],10)
K('cast_siuuu61bend',[54,6.5,-188,1,-2],[61,6.5,-188,1,0],[64,6.5,-179,.978,2],[68,6.5,-191,1.01,-1],[73,6.5,-188,1,0])
T('floor')['end']=76
for start,f in [(511,516),(613,618),(1020,1025)]:
    angle('cast_shoot'+str(start)+'joint',(start,65),(f-1,56),(f,43,'linear'),(f+4,-6,'out'),(f+17,3))

span('cast_hero80',76,90)
K('cast_hero80',[76,266,974,1.91,-1],[83,266,983,1.97,0,'out'],[89,266,983,1.97,0])
# Alert, check weight, set down, let the eyes register, then tip up.
span('insertphone90',90,107)
span('bench90',107,131)
span('cast_lower111',107,131)
K('cast_lower111',[107,219,769,1.36,-6],[111,238,795,1.36,-3,'in'],[115,248,827,1.36,0,'in'],[119,248,826,1.36,0],[130,248,826,1.36,0])
span('cast_confusion123',131,157)
K('cast_confusion123',[131,253,993,1.88,3],[137,253,993,1.88,3],[147,255,993,1.88,-1],[156,255,993,1.88,-1])
span('cast_up151',157,180)
K('cast_up151',[157,251,1135,2.23,1],[166,251,1123,2.23,-3,'out'],[179,251,1123,2.23,-3])
# Camera keys use discrete changes on the story clock. Follow the subject, not every gesture.
def cam(n,reason,*poses):
    c=p['camera'][n-1]
    c['keys']=[[a,x,y,s,0,'hold'] for a,x,y,s in poses]
    c['why']=reason
cam(3,'Alert insert, bench contact, then eye level',(90,270,480,1.03),(107,274,494,1.1),(131,270,480,1))
cam(5,'Palm and face ask the question. Cut to the keeper for the answer.',(240,194,411,1.39),(294,389,440,1.95),(307,270,505,1.12))
cam(7,'Match alert to portrait. Drop to the spare boots on the exit.',(378,270,451,1.09),(449,224,653,1.83))
cam(8,'Track the run from a low position. Cut to the planted instep.',(480,236,531,1.2),(511,306,676,2.12),(520,275,490,1.05))
cam(9,'Match the rightward net with a wide sky reveal.',(540,270,480,1.02))
cam(10,'Second effort starts bent. See the cost after contact.',(600,203,469,1.42),(613,263,505,1.15),(636,215,452,1.52))
cam(11,'Sip first. Widen to expose the kneeling keeper.',(660,187,409,1.39),(678,270,486,1.06))
cam(12,'Cuffs and halo first. Reopen the wide for the exit and late glance.',(720,341,418,1.54),(772,270,478,1.04))
cam(16,'Ball height then a cut on the wide plant.',(1020,268,541,1.23),(1047,270,480,1))
# Use enough overscan at each depth. No background edge should enter the crop.
for t in tracks:
    if t['z']==0:t['depth']=.83
# Preload a separate shooting foot. Front edge of the boot touches at the anchor.
for a,f in [(180,189),(307,317)]:
    uid='cast_roll'+str(a)
    angle(uid,(a,0),(f,0),(f+6,-1))
    hinge(uid,(253,291),[[232,281],[335,276],[418,418],[227,418],[226,339]],[[0,0],[418,0],[418,275],[274,295],[237,304],[226,341],[226,418],[0,418]],[(a,10),(f-3,13),(f,0,'in'),(f+5,-12,'out'),(min(f+12,T(uid)['end']-1),2)])
for prev,k,f,early,load,follow in [('cast_sip540','cast_tap562',562,5,17,-10),('cast_sip660','cast_heel680',680,5,14,-11),('cast_seat975','cast_seatedkick984',984,5,25,-13)]:
    T(prev)['end']=f-early
    T(k)['start']=T(k+'joint')['start']=f-early
    angle(k+'joint',(f-early,load),(f-2,load+2),(f,0,'in'),(f+5,follow,'out'),(f+17,6))
T('football975')['keys'].pop(0)
# A visible shadow receives the incoming and outgoing ball. Preserve a true static hold before each drive.
for t in list(tracks):
    if t['id'].startswith('football'):
        uid='shadow_'+t['id']
        if t['start']==975:continue
        parts[uid]='<div style="left:-39px;top:-7px;width:78px;height:14px;background:radial-gradient(ellipse,#14291696,transparent 72%)"></div>'
        values=[]
        for f,x,y,s,r,*_ in t['keys']:
            values.append([f,x,max(y+20,min(661,y+36)),s*.91,0,'linear'])
        tracks.append(dict(id=uid,start=t['start'],end=t['end'],z=1,keys=values))
# Eyeline up on recognition. Follow the portrait with a deliberate silent hold.
K('cast_up378',[378,334,800,1.26,0])
upper('cast_up378',220,216,214,[(378,-4),(394,-4),(408,3),(417,2)],8)
K('cast_phone353',[353,228,1066,1.78,5],[363,241,1008,1.78,1,'out'],[377,241,1008,1.78,1])
K('cast_boots449',[449,277,819,1.04,-2],[459,315,807,1.04,1],[466,346,819,1.04,0],[479,485,805,1.04,2])
# Keeper loads, overcommits and lands later. Keep the chest over the hands on the exhausted save.
for uid,f,bend in [('cast_set180',195,5),('cast_set540',562,9),('cast_kneel660',720,8)]:
    t=T(uid)
    a=t['start']
    angle(uid,(a,0),(f-1,0))
    upper(uid,214,313,313,[(a,0),(a+4,1),(f-4,-bend),(f-1,-bend+2)],11)
# Fixed hips on the recovery, with a second smaller breath.
K('cast_spent636',[636,193,738,1.26,0])
upper('cast_spent636',179,213,227,[(636,-6),(642,4),(647,2),(653,-2),(659,1)],10)
K('cast_spent600',[600,180,680,.94,0])
upper('cast_spent600',179,213,227,[(600,3),(605,3),(612,-8)],10)
# Footfall and counter-swing. Place the lead shoe under the knee before the strike.
K('cast_run480',[480,-9,673,.88,-2],[487,40,645,.88,-3],[494,76,674,.88,0],[502,111,647,.88,-2],[510,135,669,.88,0])
angle('cast_run480joint',(480,19),(487,-6),(494,23),(502,40),(510,18))
# Keeper actually peels above his cuff. The first glove leaves the right hand, then the second falls alongside.
T('gloves743')['layers']=[[743,9],[747,16]]
K('gloves743',[743,337,378,1.23,-15],[745,330,398,1.21,-8],[750,231,547,1.13,6,'in'],[754,228,552,1.13,0,'out',5])
T('gloves756')['start']=758
K('gloves756',[758,278,461,1.17,5],[763,250,541,1.1,-6,'in'],[767,253,542,1.1,0,'out',4])
K('cast_walk776',[776,342,582,.69,0],[785,386,571,.69,0],[794,448,582,.69,0],[802,509,574,.69,0],[809,580,582,.69,0])
angle('cast_walk776joint',(776,-2),(785,23),(794,38),(802,13),(809,-2))
# Delayed response. Stay on one puffed face as shoulders drop, then align eyes on the closed face.
K('cast_inhale1047',[1047,262,831,1.46,0])
upper('cast_inhale1047',221,250,252,[(1047,3),(1052,1),(1064,-2)],9)
K('cast_inhale1047bend',[1047,1,-167,.98,2],[1053,1,-167,1,0],[1064,1,-173,1.055,-2])
span('cast_inhale1095',1095,1106)
span('cast_deadpan1103',1106,1164)
K('cast_inhale1095',[1095,263,1160,2.34,0],[1099,263,1160,2.34,0],[1105,258,1178,2.34,0])
K('cast_deadpan1103',[1106,256,1178,2.34,1],[1117,256,1188,2.34,0])
# Avoid a second unrelated face in the final hold. Finish the original pickup on the step.
K('cast_pickup1164',[1164,236,826,1.04,0])
upper('cast_pickup1164',277,282,284,[(1164,-2),(1174,1),(1185,-2)],9)
# Keep the ink of the ball and both hands together.
p['audio']=[dict(start=v['start_frame'],end=v['end_frame_exclusive'],bus=v['bus'],id=v['id']) for v in read(E/'audio/audio_plan.json')['cues']]
p['sync_frames']=[[v['start_frame'],v['start_frame']] for v in read(E/'audio/audio_plan.json')['cues'] if 'attack_ms' in v]
# Keep the counter legible during the cuff detail. Use the existing fog under the resting ball.
T('cast_sip720')['start']=772
T('cast_play240')['end']=T('cast_play240joint')['end']=294
T('football295')['start']=307
T('shadow_football295')['start']=307
T('football295')['keys'][0][0]=307
T('shadow_football295')['keys'][0][0]=307
five=T('five705')
five['keys'].extend([[719,242,148,1,0],[720,330,197,.76,0,'hold'],[771,330,197,.76,0],[772,242,148,1,0,'hold']])
assets['wisp']='assets/props/race_wisp.png'
tracks.append(dict(id='lip',start=975,end=1020,z=6,keys=[[975,362,478,1,0]],offset=[-95,-95],size=[190,190],frame_events=[[0,'wisp']]))
# Align each incoming pass with the inside of the boot, away from the plant leg.
for start,contact in [(295,317),(540,562),(660,680)]:
    ball=T('football'+str(start))
    ball['keys'][0][1]=559
    ball['keys'][0][4]=430
    ball['keys'][1][5]='linear'
    ball['keys'][1].append(9)
    shadow=T('shadow_football'+str(start))
    shadow['keys'][0][1]=559
    shadow['keys'][1][5]='linear'
# A plant stays in place as the hip passes over it.
def plant(uid,joint,sole,first,last):
    t=T(uid)
    j=T(joint)
    local=[x+y for x,y in zip(sole,j['offset'])]
    def foot(f):
        return point(sample(j['keys'],f),local)
    x,y,s,r=sample(t['keys'],first)
    u,v=point((x,y,s,r),foot(first))
    locked=[]
    for f in range(first,last+1):
        dx,dy=point((0,0,s,r),foot(f))
        locked.append([f,u-dx,v-dy,s,r])
    t['keys']=[k for k in t['keys'] if k[0]<first]+locked+[k for k in t['keys'] if k[0]>last]
    j.setdefault('anchors',{})['sole']=local
    p['contacts'].append(dict(id=uid+' planted sole',start=first,end=last+1,a=[joint,'sole'],b=[u,v],tolerance=.25))
K('cast_run480',[480,-2,662,.88,0],[486,34,651,.88,0],[490,58,666,.88,0],[501,113,646,.88,0],[510,141,670,.88,0])
angle('cast_run480joint',(480,28),(486,-8),(490,0),(497,18,'linear'),(502,37),(510,13))
plant('cast_run480','cast_run480joint',(289,387),490,497)
K('turf480',[480,42,679,.82,0],[490,117,680,1,0],[502,137,680,.91,0],[511,144,677,1,0])
angle('cast_walk776joint',(776,0),(785,24,'linear'),(791,38),(801,5),(809,-2))
plant('cast_walk776','cast_walk776joint',(266,513),776,785)
# Lock net goal centres and visible boot-to-ball guides on the actual shooting layers.
for start,contact,key in [(480,516,'cast_shoot511joint'),(600,618,'cast_shoot613joint'),(1020,1025,'cast_shoot1020joint'),(540,562,'cast_tap562joint'),(660,680,'cast_heel680joint'),(975,984,'cast_seatedkick984joint'),(180,189,'cast_roll180bend'),(295,317,'cast_roll307bend')]:
    t=T(key)
    pose=key.split('_')[1].rstrip('0123456789')
    pose=next(x for x in ['seatedkick','shoot','tap','heel','roll'] if pose.startswith(x))
    xy=read(E/'phase_b/anchors.json')[pose]['ball']
    t.setdefault('anchors',{})['contactBall']=[x+y for x,y in zip(t['offset'],xy)]
    ball=T('football'+str(start))
    ball.setdefault('anchors',{})['center']=[0,0]
    p['contacts'].append(dict(id='boot'+str(contact),start=contact,end=contact+1,a=[key,'contactBall'],b=[ball['id'],'center'],tolerance=.3))
# Stagger dramatic intentions on the actual edit.
for b in p['acting_beats']:
    f=b['trigger_frame']
    if f in (90,1095):
        b.update(delay=17 if f==90 else 4,transition=50 if f==90 else 18,hold=23 if f==90 else 47,
                 state='disbelief' if f==90 else 'deadpan resignation',drawing='up' if f==90 else 'deadpan')
for who in set(b['character'] for b in p['acting_beats']):
    prev='entry'
    for b in p['acting_beats']:
        if b['character']==who:b['previous'],prev=prev,b['state']
# Report the actual timed holds independently of storyboard placeholders.
for b in p['acting_beats']:
    f=b['trigger_frame']
    if f==540:
        b.update(delay=0 if b['character'].startswith('Pel') else 5,transition=22 if b['character'].startswith('Pel') else 36,hold=38 if b['character'].startswith('Pel') else 19)
    if f==975:b.update(delay=4,transition=10,hold=31)
    if f==1164:b.update(delay=0,transition=22,hold=14,important=False)
    if f==720 and b['character'].startswith('Pel'):b.update(delay=72,transition=3,hold=15)
p['refinement']={'strikes':[dict(track='football'+str(a),frame=f,arrival=a in (295,540,660)) for a,f in [(180,189),(295,317),(480,516),(540,562),(600,618),(660,680),(975,984),(1020,1025)]],
'holds':[dict(track='cast_deadpan1103',start=1117,end=1164)],
'beats':[dict(character='Ronaldo',intent='process first notification',trigger=90,states=['attention','disbelief'],bridge='weight settles on bench before the gaze rises',hold=23),dict(character='Ronaldo',intent='absorb final alert',trigger=1065,states=['resignation'],bridge='puffed cheeks relax, eyes align and chin lowers',hold=47)],
'cuts':[dict(frame=f,reason=shot['why']) for shot in p['camera'] for f,*_ in shot['keys']]}
p['refinement']['plants']=[dict(track='cast_run480joint',sole=[106,149],start=490,end=498),dict(track='cast_walk776joint',sole=[66,175],start=776,end=786)]
p['refinement']['swaps']=[dict(frame=f,trigger=t,bridge=why) for f,t,why in [(36,18,'dip under load'),(46,41,'upstroke'),(54,46,'airborne spread'),(76,54,'celebration close-up'),(107,90,'return from insert'),(131,115,'base on bench'),(157,131,'attention moves up'),(1106,1065,'eyes aligned after breath release')]]
from direction import audit_refinement
frames,report=solve(p)
report['editorial_review']=audit_refinement(p,frames,assets,R,read(E/'audio/audio_plan.json')['cues'])
save(V/'preflight.json',report)
for k,value in [('picture',p),('bindings',assets),('parts',parts)]:save(V/(k+'.json'),value)
def sample_project():
    times=[0,17,35,37,41,45,50,54,61,64,73,83,92,110,115,130,138,162,185,189,193,212,259,300,317,342,362,402,442,454,474,485,505,515,516,521,534,545,558,562,585,610,618,640,650,666,678,680,696,711,728,743,750,758,764,780,793,804,825,927,975,981,984,990,1014,1025,1052,1064,1080,1098,1106,1130,1177,1194]
    q=copy.deepcopy(p)
    for k in ['acting_beats','sync_frames']:q.pop(k)
    q.update(audio=[],frames=len(times),contacts=[],captions=[],camera=[dict(start=0,end=len(times),keys=[[0,270,480,1,0]],shot='wide',why='Key review',cut='hard',continuity={})])
    for t in q['tracks']:
        v=[frames[t['id']][f] for f in times]
        ids=[j for j,x in enumerate(v) if x[4]]
        t.pop('parent',None)
        if 'layers' in t:t['layers']=[[j,u[5]] for j,u in enumerate(v)]
        t.update(start=min(ids,default=0),end=max(ids,default=-1)+1,keys=[[j,*x[:4]] for j,x in enumerate(v)])
    for cap in p['captions']:
        ids=[j for j,f in enumerate(times) if cap['start']<=f<cap['end']]
        if ids:q['captions'].append(dict(cap,start=min(ids),end=max(ids)+1))
    d=V/'sample'
    d.mkdir(exist_ok=True)
    save(d/'times.json',times)
    render(compose(q,d,assets,parts,'',0,len(times)),d/'test.mp4',False)
if __name__=='__main__':
    if 'sample' in sys.argv:sample_project()
    if 'pilot' in sys.argv:
        d=V/'pilot'
        d.mkdir(exist_ok=True)
        render(compose(p,d,assets,parts,'',0,180),d/'shot.mp4',False)
