"""Phase E timing and conflict tests. No artwork required."""
import unittest
from direction import audit_acting, solve
from phase_b_testshot import fixture


def beat(f=0, drawing='listen', **changes):
    b=dict.fromkeys('trigger knowledge intent personality relationship significance reason gaze head body'.split(),'test')
    b.update(character='A',previous='quiet',state='quiet',drawing=drawing,
             trigger_frame=f,delay=0,transition=2,hold=4,intensity='subtle')
    b.update(changes)
    return b


def audit(*rows,**extra):
    return audit_acting(dict(acting_beats=list(rows),frames=90,fps=30,**extra))


class Acting(unittest.TestCase):
    def test_rapid_cycling(self):
        self.assertIn('rapid cycling',' '.join(audit(beat(),beat(6,'shock'),beat(12,'laugh'))))

    def test_conflicting_expressions(self):
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            audit(beat(),beat(5,'smile'))

    def test_conflicting_layers(self):
        p=fixture()
        p['tracks'] += [dict(id='neck',mode='headless')]+[
            dict(id=i,mode='full_head',cleared_base='neck') for i in ('extra_head_1','extra_head_2')]
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            solve(p)

    def test_transition_timing(self):
        for change in (dict(delay=-1),dict(transition=-1),dict(transition=1.2),dict(hold=0),dict(hold=89)):
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'timing'):
                audit(beat(**change))

    def test_stillness(self):
        self.assertEqual(audit(beat(hold=76)),[])

    def test_motivation(self):
        with self.assertRaisesRegex(ValueError,'motivation'):
            audit(beat(reason=' '))

    def test_review_notes(self):
        result=' '.join(audit(beat(),beat(character='B'),sync_frames=[[10,15]],
                              tracks=[dict(id='arm',idle=[1,0,80,2])]))
        for flag in ('simultaneous','short hold','sound','idle'):
            self.assertIn(flag,result)


    def test_screen_space_grip(self):
        p=fixture()
        p['tracks']=[dict(id=k,depth=i,keys=[[0,20,20,1,0]],anchors={'grip':[0,0]})
                     for i,k in enumerate(('hand','prop'))]
        p['contacts']=[dict(id='grip',a=['hand','grip'],b=['prop','grip'],start=0,end=1)]
        p['camera'][0]['keys']=[[0,270,480,1.5,0]]
        with self.assertRaisesRegex(ValueError,'Contact grip'):
            solve(p)
        p['tracks'][0]['depth']=1
        solve(p)
