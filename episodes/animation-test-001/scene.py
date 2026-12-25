"""Compile the stage and rig to seekable CSS tracks for HyperFrames."""
import base64
import json
import sys
from pathlib import Path
from math import cos, sin, radians, pi
from random import Random
import numpy as np
import scenery

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'animation-presets'))
from penalty_motion import striker, camera, ease, ramp, track

def matrix(x,y,scale=1,angle=0,ox=0,oy=0,stretch=1):
    c=cos(radians(angle))*scale
    s=sin(radians(angle))*scale
    return np.array([[c,-s*stretch,x-c*ox+s*oy*stretch],[s,c*stretch,y-s*ox-c*oy*stretch],[0,0,1]])

def pivot(x,y,angle):
    return matrix(x,y,1,angle,x,y)

def uri(data):
    if isinstance(data,Path):
        kind='png'
        raw=data.read_bytes()
    else:
        kind='svg+xml'
        raw=data.encode()
    return 'data:image/'+kind+';base64,'+base64.b64encode(raw).decode()

def compile_scene():
    directory=HERE/'renders'/'composition'
    directory.mkdir(exist_ok=True,parents=True)
    actor=ROOT/'assets/characters/nico_flint'
    rig=json.loads((actor/'rig/rig.json').read_text())['layers']
    faces=json.loads((actor/'expressions.json').read_text())
    sources={}
    frames={}
    def place(key,source,transform,alpha=1):
        sources[key]=source
        params=','.join(f'{v:.5f}' for v in transform[:2].T.flatten())
        frames.setdefault(key,[]).append(f'{max(0,f/3-.0001):.6f}%{{transform:matrix({params});opacity:{alpha:.3f}}}')
    shadow=scenery.svg(200,40,'<ellipse cx="100" cy="20" rx="98" ry="18" fill="#073b43" opacity=".34"/>')
    stadium=scenery.stadium()
    keeper=[scenery.keeper(face) for face in ('ready','surprise')]
    random=Random(8)
    confetti=[(random.randrange(540),random.randrange(240,540),random.uniform(6,15),random.randrange(360)) for _ in range(52)]
    for f in range(300):
        cx,cy,z=camera(f)
        cam=matrix(cx,cy,z,0,270,480)
        goal_view=166<=f<240
        end=f>=240
        place('stadium',stadium,cam@matrix(-50,-50 if goal_view else -50-(150 if not end else 0),1,0,0,0,1.18 if not goal_view and not end else 1.06))
        net=matrix(20,260,1) if goal_view else matrix(208,259,.60)
        ripple=sin((f-211)*1.5)*(1-ramp(f,211,220)) if 211<=f<220 else 0
        place('net',scenery.goal,cam@net@matrix(250,240,1+.014*ripple,0,250,240,1+.04*ripple),float(not end))
        dive=ease(f,169,192)
        surprise=ease(f,206,210)
        jump=sin(pi*ramp(f,169,192))
        gx=250-127*dive+12*sin(f*.16)
        gy=144+4*sin(f*.3)+40*dive-57*jump-14*surprise
        size=.72+.14*surprise
        g=cam@net@matrix(gx,gy,size,-57*dive+29*surprise,100,152)
        place('keeperShadow',shadow,cam@net@matrix(gx,238,.88,0,100,20),float(not end))
        for i,d in enumerate((1,-1)):
            ax=100-d*58
            place('arm'+str(i),scenery.glove,g@matrix(ax,145,1,d*(45+12*sin(f*.26)+55*dive+32*surprise),35,22),float(not end))
        for i,art in enumerate(keeper):
            place('keeper'+str(i),art,g,float(not end and i==int(f>=207)))
        x,y,scale,angle,angles,mood=striker(f)
        x+=12*ease(f,136,145)*(f<240)
        hero=cam@matrix(x,y,scale,angle,300,600)
        show=float(not goal_view)
        place('shadow',shadow,cam@matrix(x,739 if not end else 851,1.1+ease(f,120,150)*.36,0,100,20),show)
        transforms={}
        for layer in rig:
            key=layer['id']
            transforms[key]=pivot(*layer['pivot'],angles.get(key,0))
            if key.startswith('thigh_'):
                direction=1 if key.endswith('_r') else -1
                lift=max(0,direction*sin(pi*(f-61)/8))*ease(f,52,66)*(1-ease(f,116,126))
                px,py=layer['pivot']
                transforms[key]=matrix(px,py,1,angles[key],px,py,1-.38*lift)
        for layer in rig:
            key=layer['id']
            m=transforms[key]
            parent=layer['parent']
            while parent:
                m=transforms[parent]@m
                parent=next(l['parent'] for l in rig if l['id']==parent)
            place(key,actor/'rig'/layer['file'],hero@m,show)
        for face in ('smirking','determined','shocked'):
            place(face,ROOT/faces[face]['file'],hero@transforms['head_base'],show*float(mood==face))
        if goal_view:
            roll=1-(1-ramp(f,166,211))**1.65
            bx=242+166*roll
            by=792-324*roll+14*ease(f,211,222)
            radius=49-26*roll
            spin=630+roll*610
        else:
            bx=466-14*ease(f,59,121)+370*ramp(f,138,166)
            by=692+15*(1-ease(f,125,138))-94*ramp(f,138,166)-27*sin(pi*ramp(f,138,155))
            radius=36-9*ramp(f,138,166)
            spin=630*ramp(f,138,166)
        place('ballShadow',shadow,cam@matrix(bx,by+radius,radius*.013,0,100,20),float(not end))
        place('ball',scenery.ball,cam@matrix(bx,by,radius/50,spin,50,50),float(not end))
        for t,px,py in [(138,424,682),(211,408,469)]:
            place('flash'+str(t),scenery.burst,cam@matrix(px,py,.27+.4*ramp(f,t,t+4),f*9,100,100),float(t<=f<t+4)*(1-ramp(f,t,t+4)))
        for i,(px,py,speed,rotation) in enumerate(confetti):
            dt=max(0,f-240)
            color=['#ffcd32','#ff4760','#f8fbe6','#36e9e6'][i%4]
            piece=scenery.svg(9,20,f'<rect width="9" height="20" fill="{color}"/>')
            place('paper'+str(i),piece,matrix(px+30*sin(i+dt*.13),py-dt*speed+.32*dt*dt,.8,rotation+dt*8,4,10,.25+.75*abs(cos(dt*.2+i))),float(end))
    css='body{margin:0;background:#142546}main{position:relative;width:540px;height:960px;overflow:hidden}img{position:absolute;left:0;top:0;transform-origin:0 0;animation:10s steps(1,end) both}'
    tags=[]
    for key,data in sources.items():
        css+='@keyframes k'+key+'{'+''.join(frames[key])+'100%'+frames[key][-1].split('%')[1]+'}'
        tags.append(f'<img style="animation-name:k{key}" src="{uri(data)}">')
    page='<!doctype html><html><head><style>'+css+'</style></head><body><main data-composition-id="penalty" data-duration="10" data-start="0" data-width="540" data-height="960">'+''.join(tags)+'</main></body></html>'
    (directory/'index.html').write_text(page,encoding='utf8')
    return directory

if __name__=='__main__':
    compile_scene()
