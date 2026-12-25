from pathlib import Path
import json,subprocess as sp
c=Path(__file__).resolve().parent
root=c.parents[2]
def ff(*args): sp.run(['ffmpeg','-loglevel','error','-y',*args],check=True)
dirs=[root/'assets/characters'/(k+'_cafe_2026') for k in ('florian_wirtz','cody_gakpo')]
for folder in dirs:
 for sub in ['aligned-sprites','poses','master','rig']:(folder/sub).mkdir(parents=True,exist_ok=True)
def head(j,name,sheet,x,y,w,h):
 dst=dirs[j]/'aligned-sprites'/(name+'.png')
 ff('-i',c/(sheet+'.png'),'-vf',f"crop={w}:{h}:{x}:{y},lut=a='if(lt(val,18),0,val)',scale=310:348:force_original_aspect_ratio=decrease,pad=344:366:(ow-iw)/2:(oh-ih)/2:color=black@0,setsar=1",dst)
for i,n in enumerate('hope puzzled glare spark plot laugh polite chew smug shock squeeze sheepish'.split()):
 lo=[0,365,724,1078,1448]
 head(i//6,n,'heads',i%3*362,lo[i//3],362,lo[i//3+1]-lo[i//3])
for i,n in enumerate('narrow blink notice bite heavy side'.split()):
 head(i//3,n,'turns',512*(i%3),512*(i//3),512,512)
rig=[{},{}]
def body(i,name,sheet,rect,neck,arm,hand):
 x,y,w,h=rect;nx,ny=neck
 dx,dy=300-nx,365-ny
 dst=dirs[i]/'poses'/(name+'.png')
 ff('-i',c/(sheet+'.png'),'-vf',f"crop={w}:{h}:{x}:{y},lut=a='if(lt(val,18),0,val)',pad=600:760:{x+dx}:{y+dy}:color=black@0",dst)
 rig[i][name]=dict(atlas=sheet,rect=rect,neck=[300,365],shoulder_elbow_wrist=[[u+dx,v+dy] for u,v in arm],contact=[hand[0]+dx,hand[1]+dy])
body(0,'tilt','poses',(0,110,510,380),(253,147),[(122,235),(69,408),(157,417)],(220,352))
body(1,'offer','poses',(522,105,564,390),(805,145),[(683,230),(590,400),(627,389)],(674,399))
body(0,'guard','poses',(0,538,515,408),(276,571),[(356,612),(452,740),(448,781)],(433,800))
body(1,'point','poses',(514,548,572,392),(795,573),[(656,640),(577,794),(654,727)],(755,809))
body(0,'lift','poses',(0,950,520,460),(289,1094),[(172,1162),(62,1300),(70,1159)],(95,1090))
body(1,'salute','poses',(544,971,542,440),(769,1094),[(914,1158),(1010,1310),(1007,1194)],(999,1084))
body(0,'steady','bridges',(0,105,507,390),(253,145),[(116,210),(52,410),(136,422)],(184,435))
body(1,'eat','bridges',(515,110,571,390),(811,144),[(681,220),(597,389),(599,299)],(621,223))
body(0,'reach','bridges',(0,532,532,385),(264,574),[(126,630),(151,814),(237,835)],(339,847))
body(1,'rest','bridges',(532,539,554,377),(793,574),[(670,631),(601,817),(694,833)],(746,831))
body(0,'grip','bridges',(0,1000,530,415),(284,1057),[(151,1124),(65,1304),(86,1330)],(154,1319))
body(1,'lower','bridges',(530,1000,556,415),(778,1054),[(915,1119),(1008,1266),(983,1287)],(954,1328))
for j,name,sheet,box in [(0,'serve','hands',(0,15,490,496)),(0,'return','hands',(0,515,490,456)),(0,'pass','hands',(15,975,476,447)),(1,'pin','hands',(650,16,375,495)),(1,'carry','hands',(580,516,455,430)),(1,'trap','checkout',(54,10,1000,700)),(1,'pay','checkout',(54,725,1000,700))]:
 x,y,w,h=box
 ff('-i',c/(sheet+'.png'),'-vf',f"crop={w}:{h}:{x}:{y},lut=a='if(lt(val,18),0,val)'",dirs[j]/'poses'/(name+'.png'))
for i,r in enumerate(rig):(dirs[i]/'rig/anchors.json').write_text(json.dumps(r,indent=2))

