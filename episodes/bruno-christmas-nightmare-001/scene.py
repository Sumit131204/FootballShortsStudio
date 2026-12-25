"""HyperFrames episode template. Author coordinates in a 540 x 960 stage."""
import base64
import json
import sys
from math import sin, pi
from pathlib import Path
from random import Random

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
rules=[]
sys.path.insert(0, str(ROOT / "scripts"))
from sprite_tracks import track

PLAN=json.loads((HERE/'asset_plan.json').read_text(encoding='utf8'))
TEST=json.loads((HERE/'validation.json').read_text(encoding='utf8'))
IDENTITY=json.loads((ROOT/'assets/characters/bruno_fernandes/identity.json').read_text(encoding='utf8'))
DURATION=32

def keys(poses, ease='ease-in-out'):
    name='move'+str(len(rules))
    if poses[0][0]>0:
        poses=[(0,*poses[0][1:])]+poses
    if poses[-1][0]<DURATION:
        poses=poses+[(DURATION,*poses[-1][1:])]
    data=[]
    for t,x,y,scale,angle,*other in poses:
        opacity=other[0] if other else 1
        sy=other[1] if len(other)>1 else scale
        data.append(f'{t/DURATION*100:.6f}%{{transform:translate({x}px,{y}px) rotate({angle}deg) scale({scale},{sy});opacity:{opacity}}}')
    rules.append('@keyframes '+name+'{'+''.join(data)+'}')
    return f'animation:{name} {DURATION}s {ease} both;'

def node(content,style='',poses=None,origin='0 0',cls=''):
    anim=keys(poses) if poses else ''
    return f'<div class="{cls}" style="{style};transform-origin:{origin};{anim}">{content}</div>'

def hold(a,b):
    return [(max(0,a-.01),0,0,1,0,0),(a,0,0,1,0),(b-.01,0,0,1,0),(b,0,0,1,0,0)] if a else [(0,0,0,1,0),(b-.01,0,0,1,0),(b,0,0,1,0,0)]

def label(text,x,y,w,h,size,color='#fff3d3',bg='#19233d',extra=''):
    return node(text,f'left:{x}px;top:{y}px;width:{w}px;height:{h}px;font:bold {size}px/{h}px Arial;color:{color};background:{bg};border-radius:12px;text-align:center;white-space:nowrap;{extra}')

def png(name):
    return 'data:image/png;base64,'+base64.b64encode((HERE/'art'/name).read_bytes()).decode()

def cut(points,origin,angles):
    points=','.join(f'{x}px {y}px' for x,y in points)
    return node('',f'clip-path:polygon({points})',[(t,0,0,1,r) for t,r in angles],origin,'player')

def expression_track(test):
    if test:
        return TEST['head_track']
    events=[]
    for scene in PLAN['scenes']:
        actor=scene['characters'][0]
        for frame, expression in actor['expression_sequence']:
            if expression in IDENTITY['expression_library']:
                events.append((frame,expression))
            elif scene['scene_id']!='S03':
                raise ValueError(f"Missing complete expression {expression}")
    return events

def bruno(test=False):
    # The original full-body PNG stays intact. CSS masks follow its contours.
    parts=''
    for side,d in [('left',1),('right',-1)]:
        def mirror(points):
            return [(x if d==1 else 1005-x,y) for x,y in points]
        leg=[(0,0),(7,0),(9,0)]+[(9+i*.38,(-20 if i%2 else 8)*d) for i in range(15)]+[(14.9,0),(32,0)]
        if test:
            leg=[(0,0),(6,0)]
        parts+=cut(mirror([(315,1080),(502,1105),(502,1536),(180,1536),(180,1190),(315,1150)]),f'{411 if d==1 else 595}px 1110px',leg)
        arm=[(0,0),(1,6*d),(2,0),(2.45,105 if d==1 else -14),(3.7,100 if d==1 else -13),(4,0),(8,5*d)]
        arm+=[(9+i*.38,(105 if (i+(d==1))%2 else 35)*d) for i in range(15)]
        arm+=[(14.9,5*d),(17,0),(17.7,-63 if d==-1 else 11),(20.9,-60 if d==-1 else 8),(21,0),(22.6,0),(23.5,-58 if d==-1 else 22),(25.8,25*d),(26.1,71*d),(27,8*d),(30,0),(32,0)]
        if test:
            arm=[(0,5*d),(1.4,3*d),(2.1,7 if d==1 else -43),(3.65,9 if d==1 else -36),
                 (4.12,12*d),(4.53,63*d),(4.82,39*d),(5.25,48*d),(6,36*d)]
        parts+=cut(mirror([(225,733),(368,796),(347,892),(333,1158),(90,1158),(96,780)]),f'{321 if d==1 else 683}px 793px',arm)
    parts+=cut([(269,600),(403,510),(598,510),(747,642),(744,783),(648,820),(628,773),(641,1016),(667,1148),(346,1148),(359,992),(382,766),(357,819),(256,780)],'500px 935px',[(0,0),(32,0)])
    # Only the neck and body remain beneath this full replacement.
    head=track(expression_track(test),IDENTITY['expression_library'],round(DURATION*30),30,rules,
               'left:257px;top:-25px;width:496px;height:679px')
    nod=[(0,0,0,1,-5),(1.1,0,0,1,6),(1.65,0,0,1,-7),(2.5,0,0,1,2),(3.5,0,0,1,-9),(4,0,0,1,0),(8,0,0,1,12),(9,0,0,1,-6),(11,0,0,1,9),(12.7,0,0,1,-9),(15,0,0,1,0),(17.5,0,0,1,9),(19,0,0,1,-10),(21,0,0,1,0),(23,0,0,1,9),(25,0,0,1,-5),(26,0,0,1,11),(27.7,0,0,1,4),(29,0,0,1,-6),(30,0,0,1,0),(32,0,0,1,3)]
    if test:
        nod=[(0,0,0,1,-4),(.8,0,3,1,1),(1.3,0,0,1,-2),(1.75,0,4,1,5),
             (2.7,0,8,1,7),(3,0,0,1,-8),(3.8,0,0,1,-10),(4.15,0,0,1,4),
             (4.54,0,-6,1.05,-4),(4.85,0,0,1,2),(6,0,0,1,0)]
    parts+=node(head,'',nod,'505px 540px')
    if test:
        poses=[(0,222,132,.61,0),(1.3,225,116,.64,1),(1.95,233,142,.61,3),
               (2.6,249,155,.62,3),(3.2,233,143,.66,-1),(3.85,249,175,.66,3),
               (4.25,245,146,.68,-1),(4.54,260,88,.79,-2),(4.84,264,112,.73,1),
               (5.28,265,110,.76,0),(6,270,94,.87,0)]
        return node(node(parts,'left:-502px'),'',poses)
    # x/y locate the top centre of the hair.
    poses=[(0,164,209,.56,-3),(1.5,158,196,.59,1),(2,190,240,.55,0),(3.8,202,220,.56,2),
           (4.06,270,260,1.3,0),(4.1,130,550,.19,0),(6,125,523,.21,-4),(7.8,120,555,.19,5),(8.9,165,536,.2,-3)]
    for i in range(10):
        poses.append((9+i*.38,191+12*(-1)**i,510-i*25,.22,(-1)**i*7))
    poses += [(12.73,211,279,.24,-12),(13.17,187,425,.22,8),(13.45,189,397,.22,-7),(14.8,170,524,.2,-4),
              (14.99,170,524,.2,2),(15,120,317,.45,-6),(16.7,121,343,.46,1),(18.1,115,312,.49,5),(20.98,118,326,.47,-4),
              (21,120,303,.49,1),(23,134,269,.5,0),(24,142,312,.48,5),(25.7,150,258,.49,-4),
              (26.03,132,229,.55,-6),(26.5,136,249,.5,1),(28,149,241,.5,0),(29.96,188,226,.55,-3),
              (30.12,273,147,1.16,0),(30.27,265,164,1.04,0),(32,270,142,1.16,0)]
    climb=PLAN['scenes'][2]['characters'][0]['action_sequence']
    actions=[(0,'brace')]+[(f,k) for f,k in climb if k!='stand']
    sprite=track(actions,IDENTITY['pose_library'],960,30,rules,
                 'left:-206px;top:-516px;width:1410px;height:2585px')
    # Hip anchor (360,820) maps to the same hip as the standing rig.
    start,stop=climb[0][0]/30,climb[-1][0]/30
    window=hold(start,stop)
    outside=[(t,x,y,z,r,1-(flags[0] if flags else 1)) for t,x,y,z,r,*flags in window]
    body=node(parts,'',outside)+node(sprite,'',window)
    return node(node(body,'left:-502px'),'',poses)

def cast(index,poses,extra=''):
    start,end=[(0,450),(453,1066),(1072,1536)][index]
    return node(node(extra,f'width:{end-start}px;height:989px;background-position:-{start}px 0;overflow:hidden',cls='cast'),'',poses)

def ladder():
    body=''
    for i in range(20):
        bend=64*sin(pi*i/19)
        row=node('','width:204px;height:15px;background:#ffc45c;border:4px solid #331e30;border-radius:10px;box-shadow:inset 0 -4px #cb6330')
        rails=''.join(node('',f'left:{x}px;top:-5px;width:23px;height:46px;border:3px solid #49202a;background:#de813c;border-radius:5px') for x in (5,178))
        body+=node(rails+row,f'top:{i*29}px',[(4,0,0,1,0),(9,0,0,1,0),(11,-bend*.5,0,1,0),(12.65,-bend,0,1,0),(13.2,bend*.35,0,1,0),(13.5,-bend*.4,0,1,0),(14.95,0,0,1,0)])
    body+=label('1   ARSENAL',-14,-30,238,53,28,'#fff','#c92139','border:4px solid #fff4c4')
    body+=label('20   MAN UTD',-16,552,242,53,29,'white','#261734','border:4px solid #ffb542')
    return node(body,'left:239px;top:182px',[(4.09,0,552,1,0,1,.02),(5.6,0,-18,1,0,1,1.04),(5.9,0,0,1,0),(8.9,0,0,1,0),(12.8,0,0,1,-4),(13.3,0,0,1,2),(14.95,0,0,1,0)],'bottom center')

def sack():
    graphic="""<svg width="220" height="265" viewBox="0 0 220 265"><path d="M95 66Q184 25 212 123" fill="none" stroke="#5b2925" stroke-width="17"/><path d="M95 66Q184 25 212 123" fill="none" stroke="#e8ae58" stroke-width="9"/><path fill="#933441" stroke="#35182d" stroke-width="7" d="M89 54L59 8L147 15L131 56Q221 108 211 201Q211 258 114 256Q11 265 8 199Q1 120 89 54Z"/><path fill="#e8493d" d="M85 65Q30 98 20 176Q14 239 90 231L133 224Q52 196 85 65"/><path stroke="#ffc454" stroke-width="14" d="M76 53L145 57"/></svg>"""
    return node(graphic+label('MAN',30,110,158,47,40,'white','transparent')+label('UNITED',26,151,168,46,37,'white','transparent'),'',[(8.8,0,-315,.8,0),(9.08,12,531,.74,-6),(9.25,10,491,.74,-7),(10.2,8,431,.75,2),(11.6,8,380,.8,-3),(12.7,7,300,.83,4),(13.15,4,473,.81,-4),(14.95,13,580,.76,4)])

def compile_scene(test=False):
    global DURATION
    DURATION=TEST['duration'] if test else 32
    rules.clear()
    target=HERE/('renders/validation' if test else 'renders/composition')
    target.mkdir(exist_ok=True,parents=True)
    pieces=validation_stage() if test else stage()
    css=(HERE/'style.css').read_text()+'.player{background-image:url('+png('bruno.png')+')} .cast{background-image:url('+png('cast.png')+')}'
    page='<!doctype html><html><head><meta charset="utf-8"><style>'+css+''.join(rules)+'</style></head><body><main data-composition-id="nightmare" data-start="0" data-width="540" data-height="960" data-duration="'+str(DURATION)+'">'+pieces+'</main></body></html>'
    (target/'index.html').write_text(page,encoding='utf8')
    return target

from props import stage,validation_stage
