"""Frame-based curves. All rotations are clockwise in screen coordinates."""
from math import pi, sin, cos

def ramp(f,a,b):
    return min(1,max(0,(f-a)/(b-a)))

def ease(f,a,b):
    u=ramp(f,a,b)
    return u*u*(3-2*u)

def track(f,*points):
    value=points[0][1]
    for (a,x),(b,y) in zip(points,points[1:]):
        value+=(y-x)*ease(f,a,b)
    return value

def striker(f):
    bob=sin(f*pi/22)
    cycle=pi*(f-61)/8
    run=ease(f,52,66)*(1-ease(f,116,126))
    fall=ease(f,123,150)*(1-ease(f,239,240))
    cheer=ease(f,240,252)
    reach=track(f,(118,0),(128,.85),(143,.25),(150,.75),(159,.67),(239,.67),(240,0))
    swing=sin(cycle)*run
    tilt=track(f,(0,0),(42,-4),(56,10),(116,9),(126,-16),(139,-39),(149,-85),(154,-74),(162,-82),(239,-82),(240,0),(251,7),(263,-6),(280,5),(299,-3))
    x=track(f,(0,148),(45,150),(55,126),(120,192),(130,204),(138,230),(150,255),(165,262),(239,262),(240,270))
    y=track(f,(0,553),(47,553),(56,579),(64,551),(117,551),(128,582),(140,634),(148,684),(153,669),(160,684),(239,684),(240,660),(252,542),(264,601),(277,551),(292,584))
    y+=4*bob-19*abs(swing)
    scale=track(f,(0,.49),(55,.49),(120,.5),(160,.5),(239,.5),(240,.58),(253,.61),(299,.6))
    joints={'head_base':track(f,(0,4),(28,-9),(50,-4),(60,3),(119,3),(131,17),(147,-8),(160,18),(239,18),(240,-10),(262,9),(291,-7))+bob*2}
    for side,direction in [('r',1),('l',-1)]:
        stride=swing*direction
        joints['upper_arm_'+side]=direction*(6+4*bob+92*reach+cheer*(99+10*bob))+32*stride
        joints['forearm_'+side]=direction*(-18+36*reach+cheer*33)+34*stride
        joints['thigh_'+side]=-14*stride+direction*(4+run*3+fall*13+cheer*5)
        joints['shin_'+side]=run*max(0,cos(cycle)*direction)*direction*24+fall*(13 if side=='r' else -9)
        joints['boot_'+side]=-16*stride+fall*13
    joints['thigh_l']-=track(f,(119,0),(128,0),(138,12),(149,0))
    face='smirking' if f<50 or f>=240 else 'determined' if f<124 else 'shocked'
    return x,y,scale,tilt,joints,face

def camera(f):
    zoom=track(f,(0,1),(49,1.045),(60,1),(116,1),(128,1.015),(146,1.01),(166,1),(217,1),(224,1.5),(239,1.5),(240,1),(285,1.08),(299,1.14))
    shake=sum(9*sin((f-t)*2.5)*(1-ramp(f,t,t+7)) for t in (148,211) if f>=t)
    return 270+shake+120*ease(f,217,224)*(f<240),480+shake*.6,zoom
