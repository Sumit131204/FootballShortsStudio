from pathlib import Path
import sys, math, json, copy
from PIL import Image
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
sys.path.insert(0,str(R/'scripts'))
from production import compose,render,read,save
from direction import solve,point,sample
p=read(C/'stage.json')
assets=read(C/'stage_assets.json')
tracks=p['tracks']
files=read(E/'phase_b/candidates.json')['files']
anchors=read(E/'phase_b/anchors.json')
def find(k):return next(t for t in tracks if t['id']==k)
def keys(t,*rows):
    t['keys']=[list(r) for r in rows]
    return t
def actor(k,a,b,x,y,s,z=12,pivot=None,motion=()):
    path=next(v for v in files if v.endswith('/poses/'+k+'.png') or v.endswith('/race_'+k+'.png') and '/props/' in v and k not in ['boots','phone'])
    assets['cast_'+k]=path
    with Image.open(R/path) as im:
        w,h=im.size
        l,top,r,bot=im.getchannel('A').point(lambda x:255 if x>120 else 0).getbbox()
    u,v=pivot or ((l+r)/2,bot)
    t=dict(id='cast_'+k+str(a),start=a,end=b,keys=[[a,x,y,s,0]],offset=[-u,-v],size=[w,h],frame_events=[[0,'cast_'+k]],z=z)
    if motion:t['keys']=[[f,x+dx,y+dy,s*m,angle,*curve] for f,dx,dy,m,angle,*curve in motion]
    tracks.append(t)
    return t
def insert(k,a,b,x,y,s,pivot):
    path='assets/props/race_'+k+'.png'
    name='insert'+k
    assets[name]=path
    with Image.open(R/path) as im:w,h=im.size
    t=dict(id=name+str(a),start=a,end=b,offset=[-v for v in pivot],size=[w,h],frame_events=[[0,name]],z=40)
    tracks.append(t)
    return keys(t,[a,x-13,y+42,s*.87,-6],[a+3,x+6,y,s,3,'out'],[a+5,x-4,y,s,-2],[a+8,x,y,s,0])
def sway(k,a,b,x,y,s,d=4,z=12):
    return actor(k,a,b,x,y,s,z,motion=[(a,0,0,1,d),(a+min(9,b-a-1),0,0,1,0,'settle')])
def limb(t,pivot,mask,rest,angles):
    child=copy.deepcopy(t)
    t['mask']=rest
    child.update(id=t['id']+'joint',parent=t['id'],mask=mask,offset=[-v for v in pivot],z=t['z']+1,keys=[[f,pivot[0]+t['offset'][0],pivot[1]+t['offset'][1],1,r,*ease] for f,r,*ease in angles])
    tracks.append(child)
    return child
# Cup and hands are painted as a unit. Flex around boot plants and a short airborne arc.
find('board0').update(end=36,keys=[[0,248,177,.91,0]])
actor('lift',0,36,263,840,1.36,motion=[(0,0,0,.95,-4),(16,0,-5,1.02,1,'out'),(19,0,0,1,-1),(30,0,0,1,0),(35,0,0,.98,1)])
actor('dip',36,46,268,841,1.37,motion=[(36,0,0,1,1),(41,0,0,.94,-2),(45,0,0,1.03,0,'in')])
actor('jump',46,61,264,835,1.29,motion=[(46,0,-10,1,-4),(53,2,-88,1,1,'out'),(60,3,-6,1,2,'in')])
actor('siuuu',61,80,267,848,1.32,motion=[(61,0,0,1,0),(64,0,0,.96,-2),(68,0,0,1.01,1.5),(72,0,0,1,-.8),(78,0,0,1,0)])
actor('hero',80,92,270,997,1.96,motion=[(80,0,0,1,-2),(87,0,0,1.025,0)])
p['captions'][0]['y']=90
p['captions'][1]['y']=641
p['captions'][1]['end']=80
insert('phone',90,111,270,456,.76,(369,443))
find('bench90').update(start=111,end=123,z=18,keys=[[111,377,778,.93,0]])
actor('lower',111,123,248,829,1.36,motion=[(111,-16,-44,1,-5),(115,0,-5,1,0,'in'),(118,0,-10,1,-1),(122,0,-7,1,0)])
actor('confusion',123,151,257,992,1.91,motion=[(123,0,0,1,6),(137,0,0,1,-2),(148,0,0,1,-2)])
actor('up',151,180,250,1182,2.39,motion=[(151,0,0,1,2),(162,0,0,1,-3)])
# Keeper is late on the first attempt and launches earlier on the second.
def dive(a,b,x,y):
    actor('dive',a,b,x,y,.43,9,motion=[(a,70,-63,.86,24),(a+5,18,-98,1,9,'out'),(a+11,0,0,1,-4,'in'),(a+15,-6,0,1,0)])
sway('set',180,195,411,544,.44,5,9)
dive(195,240,338,472)
sway('play',240,307,150,735,1.11,-6)
sway('dive',240,294,394,574,.4,0,8)
sway('nod',294,330,394,575,.56,-9,8)
insert('hat',330,353,270,466,.78,(260,443))
sway('phone',353,378,240,1007,1.79,6)
actor('portrait',378,426,401,386,.73,7)
sway('up',378,426,157,792,1.22,5)
sway('pocket',426,449,238,815,1.08,-4)
actor('boots',449,480,225,827,1.04,motion=[(449,-60,0,1,-4),(460,35,-15,1,2),(466,100,0,1,0),(479,445,-8,1,4,'in')])
# Strike hinge around the shorts, with the foot planted and the ball stationary until contact.
def strike(a,b,f,x,y,s):
    t=actor('shoot',a,b,x,y,s,pivot=(112,387))
    joint=limb(t,(196,223),[[158,230],[207,197],[270,186],[325,167],[418,110],[418,405],[218,405],[213,259],[162,251]],[[0,0],[418,0],[418,110],[325,167],[270,186],[210,196],[224,250],[217,273],[218,405],[0,405]],[(a,65),(f,43,'in'),(f+4,-6,'out'),(b-1,3)])
    return point(t['keys'][0][1:],point(sample(joint['keys'],f),(212,-64)))
def flight(a,f,xy,r=26,roll=False):
    t=find('football'+str(a))
    x,y=xy
    t['size']=[r*260/104.5]*2
    t['offset']=[-t['size'][0]/2]*2
    t['keys']=([[a,-32,y,1,-500]] if roll else [])+[[f,x,y,1,0,'out']]+[r for r in t['keys'] if r[0]>f]
    return t
run=actor('run',480,511,88,670,.88,motion=[(480,-85,0,1,-7),(487,-38,-25,1,0),(494,0,0,1,2),(502,37,-28,1,-2),(510,63,0,1,1)])
limb(run,(183,238),[[150,230],[226,236],[418,277],[418,416],[166,416],[165,284]],[[0,0],[418,0],[418,267],[221,230],[175,253],[166,300],[166,416],[0,416]],[(480,35),(487,-5),(494,39),(502,-7),(510,42)])
for a,b,f,start,x,y,s in [(480,540,516,511,96,674,.85),(600,636,618,613,90,677,.92),(1020,1047,1025,1020,105,680,.85)]:
    xy=strike(start,b,f,x,y,s)
    flight(a,f,xy,39*s)
sway('spent',600,613,180,680,.94,-6)
sway('spent',636,660,190,741,1.29,9)
for a,b,f,k,x,y,s in [(180,240,189,'roll',146,657,.91),(307,330,317,'roll',145,687,.95),(562,600,562,'tap',172,673,.91),(680,720,680,'heel',158,675,.94),(984,1020,984,'seatedkick',161,434,1.03)]:
    pivot={'roll':(198,409),'tap':(184,411),'heel':(165,410),'seatedkick':(174,280)}[k]
    t=actor(k,a,b,x,y,s,pivot=pivot,motion=[(a,0,0,1,3 if a!=f else 0),(f,0,0,1,0),(f+6,0,0,1,-2),(b-1,0,0,1,0)] if a!=f else [(f,0,0,1,0),(f+6,0,0,1,-2),(b-1,0,0,1,0)])
    u,v,r=anchors[k]['ball']
    flight({307:295,562:540,680:660,984:975}.get(a,a),f,(x+(u-pivot[0])*s,y+(v-pivot[1])*s),s*r,a in (562,680,307))
sway('sip',540,562,173,673,.91,-3)
sway('set',540,562,420,546,.43,1,8)
dive(562,600,339,466)
sway('sip',660,680,155,675,.94,2)
sway('kneel',660,720,350,560,.50,-6,8)
sway('sip',720,792,103,720,.87,0)
sway('watch',792,810,111,720,.56,-4)
for k,a,b in [('first',720,746),('peel',746,758),('drop',758,776)]:
    sway(k,a,b,328,581,.69,-4,10)
actor('walk',776,810,346,583,.69,10,motion=[(776,0,0,1,1),(786,61,-8,1,0),(793,118,0,1,1),(801,191,-7,1,2),(809,276,0,1,1)])
sway('spent',810,817,257,1005,2.0,0)
sway('call',817,900,255,1057,2.02,5)
actor('reply',900,971,234,648,1.16,pivot=(268,417),motion=[(900,0,0,1,-4),(916,0,0,1,0),(963,0,0,1,0)])
actor('seat',971,975,234,648,1.65,pivot=(205,281))
actor('seat',975,984,161,434,1.03,pivot=(205,281))
actor('inhale',1047,1065,260,830,1.43,motion=[(1047,0,0,1,-2),(1064,0,0,1.09,0)])
insert('six',1065,1095,270,466,.78,(259,443))
actor('inhale',1095,1103,265,1192,2.52,motion=[(1095,0,0,1,0),(1102,0,17,.99,0)])
actor('deadpan',1103,1164,250,1182,2.5,motion=[(1103,0,0,1,2),(1116,0,0,1,0)])
sway('pickup',1164,1186,236,827,1.04,6)
actor('carry',1186,1200,248,834,1.46,motion=[(1186,0,0,1,-3),(1193,42,-12,1,1),(1199,85,0,1,0)])
for k in ['counter180','two225','four586','five705','last1009']:
    t=find(k)
    for row in t['keys']:
        row[1]=267 if k.startswith(('counter','four','last')) else 242
        if k=='two225':row[2]=212
        if k=='five705':row[2]=148
find('two225')['end']=240
for t in tracks:
    if t['id'].startswith('gloves'):t['z']=16
# Keep the falling gloves separate from the glove drawn into the release key.
find('cast_drop758')['mask']=[[0,0],[512,0],[512,529],[190,529],[190,443],[207,381],[0,375]]
for name,x,y in [('gloves743',251,552),('gloves756',271,542)]:
    t=find(name)
    for j,row in enumerate(t['keys']):
        row[1]=x+(33 if not j else 0)
        row[2]=y-(143 if not j else 0)
find('cast_peel746')['start']=743
find('football660')['keys'][-1][1]=475
find('cast_first720')['end']=743
# Follow the ball through the goal mouth in front of a diving keeper.
for t in tracks:
    if t['id'].startswith('football'):
        t['z']=11
find('football975')['keys'].insert(0,[975,245,478,.94,0])
find('football975')['keys'][1][5:]=['linear',14]
find('last1009')['keys']=[[1009,374,241,.83,0],[1014,374,241,1,0,'overshoot']]
# Keep score distinct from the top caption, and give the initial raise a visible path.
find('cast_lift0')['keys'][0]=[0,257,850,1.16,-6]
find('cast_lift0')['keys'][1]=[16,263,824,1.37,1,'out']
find('cast_lift0')['keys'][2]=[19,262,839,1.32,-1]
# Contact shadows are confined to the playing surface.
parts={}
def shadow(id,a,b,x,y,w,h,moves=None):
    tracks.append(dict(id=id,start=a,end=b,z=1,keys=moves or [[a,x,y,1,0]]))
    parts[id]=f'<div style="width:{w}px;height:{h}px;left:{-w/2}px;top:{-h/2}px;background:radial-gradient(ellipse,#18221778,transparent 70%)"></div>'
shadow('floor',0,80,268,841,422,45,[[0,268,841,.87,0],[44,268,841,1,0],[53,268,841,.6,0],[61,268,841,1.19,0],[69,268,841,1,0]])
for a,b,x,y,w in [(180,240,149,655,247),(240,330,151,722,244),(480,540,128,675,230),(540,600,180,674,216),(600,636,137,678,229),(636,660,197,741,294),(660,720,158,675,194),(720,810,104,719,158),(1020,1047,110,680,213),(1047,1065,259,830,522),(1164,1186,243,827,448)]:
    shadow('turf'+str(a),a,b,x,y,w,33)
# Stage the seated pass against clear sky and put the reply above the cloud lip.
for t in [find('cast_reply900'),find('cast_seat971')]:
    for row in t['keys']:row[2]+=6
# V2. Push arms and cup up together, leaving the planted legs still.
t=find('cast_lift0')
keys(t,[0,263,840,1.32,-2],[16,263,840,1.32,0],[35,263,840,1.32,0])
# Small rotation isolates the lift from the planted stance.
limb(t,(265,290),[[0,0],[512,0],[512,274],[307,274],[304,288],[224,288],[219,276],[0,276]],[[0,276],[224,276],[304,276],[512,276],[512,479],[0,479]],[(0,-7),(16,3,'out'),(20,-1),(30,0)])
# Track the two glove misses above the ball, then settle on the turf.
for a,y in ((195,572),(562,563)):
    t=find('cast_dive'+str(a))
    keys(t,[a,404,496,.37,21],[a+6,398,432,.36,5,'out'],[a+12,373,468,.37,-4,'in'],[a+19,336,y,.37,-6,'in'],[a+23,331,y-7,.37,-2,'out'],[a+26,330,y,.37,0])
    ball=find('football'+str(180 if a==195 else 540))
    ball['keys'][-1][1]=468
    ball['keys'][-1][2]=515
    ball['keys'][-2][1]=476
    ball['keys'][-2][2]=511
s=find('cast_dive240')
keys(s,[240,360,580,.34,0],[263,360,580,.34,0],[284,360,580,.34,-4])
# Offer a palm, hold the question, then let the keeper answer.
limb(find('cast_play240'),(245,190),[[225,197],[244,160],[257,149],[268,84],[418,84],[418,260],[226,246]],[[0,0],[418,0],[418,84],[268,84],[257,149],[244,166],[227,205],[226,246],[418,260],[418,418],[0,418]],[(240,19),(256,-7),(277,0),(295,0),(305,11)])
keys(find('cast_nod294'),[294,394,575,.55,5],[300,394,575,.535,-4],[306,394,575,.56,0])
# Portrait and gaze meet on screen left. Keep the portrait in place through the exit.
find('cast_portrait378').update(end=480,keys=[[378,121,399,.73,0]])
keys(find('cast_up378'),[378,335,799,1.27,-5],[398,335,799,1.27,-3],[410,335,799,1.27,4],[425,335,799,1.27,4])
keys(find('cast_pocket426'),[426,327,817,1.08,-3],[441,327,817,1.08,0])
keys(find('cast_boots449'),[449,283,827,1.04,-4],[460,348,818,1.04,2],[466,399,827,1.04,0],[479,740,822,1.04,3,'in'])
# Offset the walking legs around the shorts.
t=find('cast_walk776')
limb(t,(200,338),[[186,330],[245,304],[456,304],[456,546],[199,546],[196,396],[186,380]],[[0,0],[456,0],[456,304],[240,304],[196,333],[197,385],[195,546],[0,546]],[(776,24),(786,0),(795,28),(804,0)])
# Raise chin in two pulses on the accents, then rest on the question.
t=find('cast_call817')
limb(t,(193,123),[[0,0],[418,0],[418,138],[224,131],[214,124],[189,139],[182,113],[0,93]],[[0,93],[184,109],[192,129],[213,116],[222,124],[418,138],[418,405],[0,405]],[(817,5),(826,-3),(837,2),(851,-3),(861,0),(871,-3),(883,1)])
# Keep the reply a single relaxed state with a small shift towards the listener.
keys(find('cast_reply900'),[900,234,654,1.14,-4],[916,234,654,1.14,0],[938,234,654,1.14,2],[958,234,654,1.14,0])
find('cast_reply900')['end']=975
tracks.remove(find('cast_seat971'))
# Keep hands and straw still while the new ankle pose settles.
for k,a,d in [('tap',562,6),('heel',680,6),('seatedkick',984,5)]:
    t=find('cast_'+k+str(a))
    if k=='seatedkick':
        limb(t,(232,278),[[212,269],[234,250],[418,250],[418,416],[213,416]],[[0,0],[418,0],[418,250],[232,250],[222,282],[216,416],[0,416]],[(a,0),(a+5,-9),(a+19,15)])
    elif k=='tap':
        limb(t,(276,295),[[251,303],[285,283],[418,269],[418,420],[221,420]],[[0,0],[418,0],[418,269],[285,283],[256,310],[218,420],[0,420]],[(a,0),(a+d,-9),(a+26,13)])
    else:
        limb(t,(202,302),[[194,290],[418,273],[418,420],[204,420],[204,330]],[[0,0],[418,0],[418,273],[208,284],[208,316],[202,333],[202,420],[0,420]],[(a,0),(a+d,-11),(a+25,5)])

# Held reactions, with staggered keeper responses.
p['acting_beats']=[]
previous={}
for s in read(E/'storyboard.json')['scenes']:
    for j,beat in enumerate(s['acting_beats']):
        who=beat['actor']
        a,b=s['start_frame'],s['end_frame_exclusive']
        delay=(5 if j else 0) if a!=720 else (72 if j else 0)
        state=beat['keys'][-1][1]
        trait='competitive' if who.startswith('Cristiano') else 'playful' if who.startswith('Pel') else 'duty giving way to fatigue'
        transition=min(b-a-delay-1, max(0,beat['response_frame']-a-delay))
        p['acting_beats'].append(dict(character=who,trigger_frame=a,delay=delay,transition=transition,hold=b-a-delay-transition,trigger=beat['cause'],knowledge=beat['intent'],intent=beat['intent'],previous=previous.get(who,'entry'),state=state,personality=trait,relationship='rivalry for goals',significance=s['direction']['purpose'],reason=beat['cause'],gaze=s['direction']['positions'],head=s['direction']['expressions'],body=s['direction']['actions'],drawing=state,intensity=beat['intensity']))
        previous[who]=state
p['sync_frames']=[[v['start_frame'],v['start_frame']] for v in read(E/'audio/audio_plan.json')['cues'] if 'attack_ms' in v]
save(C/'parts.json',parts)

save(C/'picture.json',p)
save(C/'bindings.json',assets)
frames,report=solve(p)
def compile_section(start,end,folder):
    folder.mkdir(exist_ok=True)
    return compose(p,folder,assets,parts,'',start,end)
if __name__=='__main__':
    if 'pilot' in sys.argv:
        render(compile_section(0,180,C/'pilot'),C/'pilot/shot.mp4',False)
    elif 'sample' in sys.argv:
        times=[0,18,42,53,61,70,84,101,115,135,169,189,208,215,232,258,303,317,340,360,401,440,462,490,511,516,521,534,551,562,576,593,606,618,627,650,675,680,687,712,735,746,750,755,758,763,765,785,801,831,922,977,984,994,1010,1025,1055,1080,1099,1116,1178,1195]
        # Sample discontinuous instants using the exact solved stage poses.
        q=copy.deepcopy(p)
        q.pop('acting_beats')
        q.pop('sync_frames')
        q.update(frames=len(times),contacts=[],captions=[],camera=[dict(start=0,end=len(times),keys=[[0,270,480,1,0]],shot='wide',why='isolated pose inspection',cut='hard',continuity={})])
        for t in q['tracks']:
            values=[frames[t['id']][f] for f in times]
            visible=[j for j,v in enumerate(values) if v[4]]
            t.pop('parent',None)
            t['start']=min(visible,default=0)
            t['end']=max(visible,default=-1)+1
            t['keys']=[[j,*v[:4]] for j,v in enumerate(values)]
        for c in p['captions']:
            ids=[j for j,f in enumerate(times) if c['start']<=f<c['end']]
            if ids:q['captions'].append(dict(c,start=min(ids),end=max(ids)+1))
        dest=C/'sample'
        dest.mkdir(exist_ok=True)
        save(dest/'times.json',times)
        render(compose(q,dest,assets,parts,'',0,len(times)),dest/'test.mp4',False)




