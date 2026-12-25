"""Fixed internal review only. Borrow the supplied Christmas art and set without writing there."""
import sys
from story_assets import ROOT,read

OLD = ROOT/"episodes/bruno-christmas-nightmare-001"
OUT = ROOT/"exports/bruno_direction_v3"
IDENTITY=read(ROOT/"assets/characters/bruno_fernandes/identity.json")


def materials():
    sys.path.insert(0,str(OLD))
    import scene
    from props import backdrop
    scene.DURATION=8
    scene.rules.clear()
    assets = dict(IDENTITY["expression_library"],body=IDENTITY["master"])
    assets["fx"]=str(next((OLD/"audio").glob("music-12*.wav")).relative_to(ROOT))
    parts = {"sky":backdrop(8),"box":'<div class="gift"></div>',
             "lid":scene.node("","width:206px;height:52px;background:#fa4042;border:5px solid #46152c;border-radius:9px"),
             "card":scene.label("CHAMPIONSHIP",0,0,304,65,31,"#fff5d3","#a51d37","border:5px solid #ffdd86;font-family:Noto Sans")}
    css=(OLD/"style.css").read_text()+"".join(scene.rules)
    return assets,parts,css


def fixture():
    tracks=[]
    def layer(uid,z,keys,**kwargs):
        tracks.append(dict(id=uid,z=z,keys=keys,**kwargs))
    layer("sky",0,[[0,0,0,1,0]],depth=.22)
    layer("root",1,[[0,210,162,.48,0],[52,210,162,.48,0],[81,210,162,.48,0],
                    [134,210,162,.48,0],[146,210,162,.48,0]],anchors={"shoe":[-142,1514]})
    def piece(uid,z,x,y,poly,angles):
        layer(uid,z,[[f,x-505,y,1,r] for f,r in angles],parent="root",offset=[-x,-y],
              size=[1024,1536],mask=poly,frame_events=[[0,"body"]])
    piece("legs",1,505,1110,[[315,1080],[695,1080],[695,1150],[840,1190],[840,1536],[180,1536],[180,1190],[315,1150]],[[0,0]])
    for side,d,x in [("left",1,321),("right",-1,683)]:
        arm=[[u if d==1 else 1005-u,v] for u,v in [(225,733),(368,796),(347,892),(333,1158),(90,1158),(96,780)]]
        piece(side,2,x,793,arm,[(0,4*d),(39,2*d),(61,7*d),(88,9*d),(127,9*d),
                               (142,3*d),(155 if d==1 else 158,48*d),(168,30*d),(183,36*d),(224,25*d)])
    piece("shirt",3,505,1100,[[269,600],[403,510],[598,510],[747,642],[744,783],[648,820],[628,773],[641,1016],[667,1148],[346,1148],[359,992],[382,766],[357,819],[256,780]],
          [(0,0),(39,-.7),(60,0),(84,2),(127,2),(142,3),(153,-3),(166,0),(182,-1),(228,0)])
    tracks[-1]["idle"]=[8,0,54,1.8]
    heads=read(OLD/"validation.json")["head_track"]
    layer("head",4,[[0,0,540,1,-2],[44,-5,540,1,0],[59,2,542,1,1],[79,17,550,1,6],
                    [98,18,548,1,5],[112,14,544,1,-4],[131,14,544,1,-4],[142,24,559,1,3],
                    [151,-29,517,1,-5,"recoil",8],[162,2,543,1,2],[176,-8,538,1,-1],[221,0,546,1,0]],
          idle=[72,0,52,3],parent="root",offset=[-248,-565],size=[496,679],
          frame_events=[[f,h[1]] for f,h in zip([0,26,27,29,30,55,95,108,146,151,161],heads,strict=True)])
    layer("box",6,[[0,300,-195,.79,0],[39,300,-195,.79,0],[61,300,768,.79,0,"impact"],
                   [66,300,756,.79,0,"out"],[73,300,768,.79,0,"in"],[127,300,768,.79,0]],
          anchors={"rim":[0,0]},end=146)
    layer("lid",7,[[0,0,0,1,0],[91,295,748.25,.79,0],[103,491,399,.79,52,"out",51],
                   [120,596,665,.79,134,"in"]],anchors={"lip":[6.33,25]},
          owners=[[0,["box","rim","lip"]],[91,None]],end=121)
    layer("card",8,[[0,334,766,.05,0],[91,334,766,.05,0],[102,186,614,.83,-6,"overshoot",16],
                    [111,178,614,.84,-3],[145,178,614,.84,-3]],start=91,end=146)
    cont=dict(axis="front",gaze="down right then forward",light="cool",set="street",prop="screen right",movement="vertical")
    def shot(start,end,kind,cut,why,keys):
        return dict(start=start,end=end,shot=kind,cut=cut,why=why,keys=keys,continuity=cont)
    return dict(frames=240,fps=30,tracks=tracks,camera=[
        shot(0,146,"medium","hard","Read the label before his response",[[0,270,480,1,0],[73,270,480,1,0],[116,264,469,1.04,0]]),
        shot(146,240,"reaction","reaction","Cut on the intake of breath",[[146,216,375,1.49,0],[160,216,375,1.49,0],[212,223,365,1.59,0]])],
        performance=[dict(actor="Bruno",scene="insert",intention="Read the surprise",emotion="pleased to appalled",focus="card",
                          gaze="down right",expression="frontal replacements",posture="lean then recoil",hands="open late",
                          weight="planted",timing="hold confusion until 146",intensity="small then sharp",relationship="alone",objects="observe only")],
        contacts=[dict(id="plant",a=["root","shoe"],b=[141.84,888.72],start=0,end=240),dict(id="lid seat",a=["lid","lip"],b=["box","rim"],start=39,end=91)],
        audio=[dict(id="fx",bus=b,start=f,end=f+length,offset=o,db=db) for b,f,length,o,db in
               [("object",61,22,9.57,-4),("transition",91,38,6.18,1),("comedy",146,44,4.11,0)]],
        mix=dict(lufs=-15),captions=[],effects=[],silence=[[129,146]])
