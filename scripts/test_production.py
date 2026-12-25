"""Offline Phase B checks. Uses isolated metadata and the existing v3 artwork."""
from pathlib import Path
import tempfile
import unittest
import json
from direction import solve,action_keys,check_speech
from phase_b_testshot import fixture,materials,OUT
from production import compose,ROOT


class DirectionTests(unittest.TestCase):
    def test_joint_swap(self):
        from direction import hybrid_joint
        p=fixture()
        arm=dict(id="arm",keys=[[0,20,20,1,0],[12,25,20,1,60]],anchors={"elbow":[8,0]})
        fore=hybrid_joint("fore","arm","elbow","base",[30,30],
            [(0,"bent",{"base":[2,3],"wrist":[12,4]}),(6,"reach",{"base":[4,3],"wrist":[21,6]})],
            [(0,10),(12,-25,"follow")])
        hand=hybrid_joint("hand","fore","wrist","base",[8,8],[(0,"open",{"base":[3,4]})],[(0,0)])
        p["tracks"]=[arm,fore,hand]
        p["contacts"]=[dict(id=k,a=[k,s],b=[v,"base"],start=0,end=13)
                       for k,s,v in [("arm","elbow","fore"),("fore","wrist","hand")]]
        _,r=solve(p)
        self.assertLess(max(r["max_anchor_error_px"].values()),1e-9)

    def test_transfer(self):
        p=fixture()
        p["tracks"]=[
            dict(id="giver",anchors={"hand":[2,0]},keys=[[0,0,0,1,0],[8,10,0,1,0],[16,0,0,1,0]]),
            dict(id="receiver",anchors={"hand":[-2,0]},keys=[[0,14,0,1,0],[8,14,0,1,0],[16,24,0,1,0]]),
            dict(id="gift",anchors={"grip":[1,0]},keys=[[0,0,0,1,0],[17,21,0,1,0],[24,30,20,1,45,"in",8]],
                 owners=[[0,["giver","hand","grip"]],[8,["receiver","hand","grip"]],[17,None]],layers=[[8,4]])]
        p["contacts"]=[dict(id=k,a=[k,"hand"],b=["gift","grip"],start=a,end=b)
                       for k,a,b in [("giver",0,9),("receiver",8,17)]]
        frames,report=solve(p)
        self.assertEqual(report["max_anchor_error_px"],{"giver":0,"receiver":0})
        self.assertEqual(frames["gift"][8][-1],4)
        self.assertEqual(frames["gift"][16][:2],frames["gift"][17][:2])
        p["tracks"][1]["keys"][1][1]+=4
        with self.assertRaisesRegex(ValueError,"Contact"):
            solve(p)
        p["tracks"][0]["parent"]="gift"
        with self.assertRaisesRegex(ValueError,"cycle"):
            solve(p)

    def test_pose_keys(self):
        names=json.loads((ROOT/"animation-presets/actions.json").read_text())
        self.assertEqual(len(names),19)
        for action in names:
            keys=action_keys(action,0,["ready","load","strike","carry","ready"])
            p=fixture()
            p["tracks"].append(dict(id="test",keys=[[0,0,0,1,0]],phases=[f for f,_ in keys],frame_events=keys))
            solve(p)
        with self.assertRaises(ValueError):
            action_keys("run",0,["still"]*5)

    def test_dialogue(self):
        plan=dict(frames=20,audio=[dict(bus="dialogue",speaker_track="face",start=2,end=16,pauses=[[7,10]])],
                  tracks=[dict(id="face",closed=["shut"],frame_events=[[0,"shut"],[2,"open"],[7,"shut"],[10,"open"],[16,"shut"]])])
        check_speech(plan)
        plan["tracks"][0]["frame_events"].pop(2)
        with self.assertRaises(ValueError):
            check_speech(plan)

    def test_layout(self):
        p=fixture()
        self.assertEqual(solve(p),solve(p))
        p["captions"]=[dict(text="Wait & see",start=151,end=204)]
        p["effects"]=[dict(kind=k,start=165,end=181,xy=[100,200]) for k in
                      "lines impact sweat tear dust trail celebrate emphasis".split()]
        with tempfile.TemporaryDirectory() as d:
            page=(compose(p,Path(d),*materials(),146,240,True)/"index.html").read_text()
            self.assertIn("Wait &amp; see",page)
            self.assertIn("dashed cyan",page)
            self.assertIn("steps(1,end)",page)
        p["camera"][1]["continuity"]={"axis":"reverse"}
        with self.assertRaisesRegex(ValueError,"continuity"):
            solve(p)

    def test_export(self):
        import subprocess
        import numpy as np
        path=OUT/"bruno_direction_v3.mp4"
        raw=subprocess.check_output(["ffmpeg","-v","error","-xerror","-i",path,"-vn","-ac","1","-f","f32le","-"])
        rms=np.frombuffer(raw,dtype="f")[:384000].reshape(240,-1).std(axis=1)
        self.assertLess(max(rms[130:146]),.0001)
        for i in [61,91,146]:
            self.assertGreater(max(rms[i:i+2]),.002)
        subprocess.run(["ffmpeg","-v","error","-xerror","-i",path,"-an","-f","null","-"],check=True)


if __name__=="__main__":
    unittest.main()

