import unittest
from pathlib import Path
from direction import audit_refinement

class RefinementTests(unittest.TestCase):
    def setUp(self):
        self.spec=dict(beats=[dict(character='player',trigger=0,states=['focus'],intent='score',hold=2)],holds=[dict(track='face',start=1,end=3)],strikes=[dict(track='ball',frame=2)],plants=[dict(track='stand',sole=[0,0],start=0,end=2)])
        self.plan=dict(fps=30,frames=4,tracks=[dict(id='ball',keys=[[2,0,0,1,0],[3,14,1,1,0]]),dict(id='stand',keys=[[0,0,0,1,0]])],refinement=self.spec)
        self.poses={'face':[(2,3,1,0,1,1)]*4}
        self.audio=[dict(id='kick',start_frame=2)]
    def check(self):
        return audit_refinement(self.plan,self.poses,{},Path.cwd(),self.audio)
    def test_valid(self):self.assertEqual(self.check(),[])
    def test_trigger(self):
        self.spec['beats'][0].pop('trigger')
        with self.assertRaisesRegex(ValueError,'trigger'):self.check()
    def test_hold(self):
        self.poses['face'][2]=(0,0,0,0,0,0)
        with self.assertRaisesRegex(ValueError,'hold'):self.check()
    def test_slide(self):
        self.plan['tracks'][1]['keys'].append([1,8,0,1,0])
        with self.assertRaisesRegex(ValueError,'sliding'):self.check()
    def test_pass(self):
        self.plan['tracks'][0]['keys'].insert(0,[0,-10,0,1,0])
        with self.assertRaisesRegex(ValueError,'before strike'):self.check()
        self.spec['strikes'][0]['arrival']=True
        self.assertEqual(self.check(),[])
    def test_audio(self):
        self.audio[0]['start_frame']=0
        with self.assertRaisesRegex(ValueError,'sync'):self.check()
    def test_missing(self):
        self.plan['tracks'][1]['frame_events']=[[0,'absent']]
        with self.assertRaisesRegex(ValueError,'asset'):self.check()
    def test_prompts(self):
        self.spec['beats'][0]['states'].append('dismay')
        self.spec['swaps']=[dict(frame=1)]
        self.plan['camera']=[dict(shot='wide',keys=[[0,0,0,1,0]])]*3
        self.assertEqual(len(self.check()),4)

