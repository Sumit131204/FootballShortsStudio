import unittest
from datetime import date,timedelta
from performance_v3 import compile_shot
import football_memes as m

def fixture():
    def joint(x,y):
        return dict(keys=[[0,[x,y,0,1],'step']])
    return dict(frames=12,nodes=dict(base=dict(keys=[[0,[0,0,0,1],'linear'],[4,[8,0,90,1],'step']]),
               hand=dict(parent='base',**joint(2,0)),item=joint(20,20),
               face=dict(drawings=[[0,'a'],[4,'b']],**joint(0,0))),
               grips=[dict(hand='hand',prop='item',offset=[1,0,0,1],start=3,end=8)],
               beats=[dict(node='face',cause='input',target='item',event=1,perception=2,realization=3,reaction=4,hold=5,recovery=9)],
               audio=[dict(id='mark',beat=0,phase='reaction',offset=1)])

class V3(unittest.TestCase):
    def test_chain_and_release(self):
        a=compile_shot(fixture())
        self.assertAlmostEqual(a[4]['world']['item'][1],3)
        self.assertEqual(a[8]['world']['item'][:2],[20,20])
        self.assertEqual(a[2]['world']['base'][0],4)
    def test_hold_audio(self):
        a=compile_shot(fixture())
        self.assertEqual(a[5]['audio'][0]['sample'],8000)
        self.assertEqual([f['frame'] for f in a if f['holding']],[5,6,7,8])
        self.assertEqual([f['drawings']['face'] for f in a],['a']*4+['b']*8)
    def test_bad_reaction(self):
        for field in ['perception','event','reaction','hold']:
            d=fixture()
            d['beats'][0][field]=11
            with self.assertRaises(ValueError):compile_shot(d)
        d=fixture()
        d['nodes']['face']['drawings'].append([6,'x'])
        with self.assertRaises(ValueError):compile_shot(d)
    def test_cycle_and_ownership(self):
        d=fixture()
        d['grips']*=2
        with self.assertRaises(ValueError):compile_shot(d)
        d=fixture()
        d['nodes']['base']['parent']='item'
        with self.assertRaises(ValueError):compile_shot(d)
    def test_camera(self):
        d=fixture()
        d['camera']=[[0,[0,0,0,1],'ease'],[4,[4,0,0,1],'step']]
        with self.assertRaises(ValueError):compile_shot(d)
        d['camera_reason']='visibility'
        self.assertAlmostEqual(compile_shot(d)[1]['camera'][0],.625)
    def test_cache(self):
        r=m.records()
        self.assertIn('strand',m.lookup(['Frank Ilett'],[x|dict(verified=str(date.today())) for x in r])['Frank Ilett'])
        self.assertEqual(m.norm('Mané'),m.norm(' MANE '))
        self.assertIn('research',m.lookup(['N'],[])['N'])
        old=dict(subjects=['N'],verified=str(date.today()-timedelta(days=8)),tags=['recent'],classification='fact',id='fixture')
        self.assertIn('research',m.lookup(['N'],[old])['N'])
    def test_gate(self):
        s=dict(leads=['N'],meme_subjects=['N'],meme_ids=['fixture'],meme_decision='decline',visible_cause='a',hold_reason='b',silent_payoff='c')
        r=dict(subjects=['N'],verified=str(date.today()),tags=[],classification='fact',id='fixture')
        self.assertEqual(m.gate(s,[r]),{'N':['fixture']})
        for change in [dict(meme_ids=[]),dict(hold_reason=''),dict(meme_subjects=['Z'])]:
            with self.assertRaises(ValueError):m.gate(s|change,[r])
    def test_native_sync(self):
        from direction import check_v3
        b=dict(trigger_frame=1,delay=2,perception=1,realization=2,transition=1,hold=4,
               drawing_track='t',drawing='b',sync=[dict(id='s',phase='hold')])
        plan=dict(frames=10,acting_beats=[b],camera=[],audio=[dict(id='s',start=4)],
                  tracks=[dict(id='t',frame_events=[[0,'a'],[4,'b']])])
        check_v3(plan)
        plan['audio'][0]['start']=3
        with self.assertRaises(ValueError):check_v3(plan)
        plan['audio'][0]['start']=4
        plan['tracks'][0]['frame_events'].append([5,'a'])
        with self.assertRaises(ValueError):check_v3(plan)
