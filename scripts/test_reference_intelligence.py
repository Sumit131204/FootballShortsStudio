import unittest,json
import reference_guide as g
from reference_index import overlap,EXCLUDE
from test_v3 import fixture,compile_shot
from creative import worksheet
from quality import form
from character_library import requirements
class Reference(unittest.TestCase):
    def test_registry(self):
        sources=g.get('registry')['sources']
        self.assertFalse(any(k.casefold().endswith('/'+EXCLUDE) for k in sources))
        known={s['id'] for s in sources.values()}
        for k,r in g.get('comedy-timing/profiles').items():
            self.assertIn(k,known)
            self.assertTrue(set(r['evidence'])<={v['id'] for v in g.fm.records()})
            self.assertIn(k,g.get('sound-design/cues'))
            self.assertTrue((g.D/'videos'/k/'review.md').is_file())
    def test_overlap(self):
        a=dict(hashes=[i*112376255497 for i in range(30)],step=.25)
        b=dict(a,hashes=a['hashes'][8:22])
        self.assertTrue(overlap(a,b))
        self.assertFalse(overlap(dict(a,hashes=[0]*20),dict(a,hashes=[0]*20)))
    def test_worksheet(self):
        r=worksheet(dict(batch='fixture',choice=1,concept=dict(title='fixture',meme_ids=['strand'])))
        self.assertEqual(list(r['reference_timing']),['R11'])
        self.assertIn(1.77,r['reference_timing']['R11']['intervals'])
    def test_cast(self):
        actor=dict(name='Lionel Messi',action_sequence=[[0,'a']],expression_sequence=[[0,'b']],reusable_assets=[],generation_prompts=[])
        r=requirements(dict(fps=30,scenes=[dict(scene_id='t',start_sec=0,end_sec=1,characters=[actor])]))
        self.assertIn('R14',r['cast'][actor['name']]['reference_study']['studies'][0]['frames'])
        self.assertTrue(g.character('Unknown fixture')['research'])
    def test_reaction_and_lock(self):
        d=fixture()
        d['beats'][0].update(study='R03',emotion='shock')
        d['contact_locks']=[dict(start=4,end=8,joint='hand',point=[8,2],pixels=.1)]
        self.assertEqual(compile_shot(d)[0]['reference_guidance'][0]['device'],'interruption')
        d['contact_locks'][0]['start']=1
        with self.assertRaisesRegex(ValueError,'drift'):compile_shot(d)
        d['beats'][0]['emotion']='shock+rage'
        with self.assertRaisesRegex(ValueError,'contextual'):compile_shot(d)
        self.assertEqual(len(g.get('expressions/library')['states']),31)
    def test_sound_review(self):
        cues=g.sound()
        self.assertIn('foot',cues['footstep']['heard'])
        self.assertFalse(any('references/' in p for v in cues.values() for p in v['local_candidates']))
        rows=form(dict(sha256='synthetic'))['reference_checks']
        self.assertEqual(set(g.compare(rows,1).values()),{'NOT_VERIFIED'})
        rows['contact loss'].update(status='FAIL')
        self.assertIn('NEEDS_CORRECTION',g.compare(rows,1).values())
        rows['contact loss'].update(status='PASS',second=1,evidence='outside')
        self.assertNotIn('PASS',g.compare(rows,1).values())
    def test_incremental(self):
        from unittest.mock import patch
        from tempfile import TemporaryDirectory
        from pathlib import Path
        import reference_index as idx
        def fake(p,d):
            for f in ['motion.csv','overview.jpg','detail.jpg']:(d/f).touch()
            return dict(hashes=[],step=.25)
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            src=root/'references/creative-v3'
            src.mkdir(parents=True)
            cache=root/'cache'
            for name in ('a.mp4','b.mp4',EXCLUDE):(src/name).write_bytes(b'fixture')
            with patch.multiple(idx,R=root,D=cache,V=cache/'videos'),patch.object(idx,'scan',side_effect=fake) as scan:
                idx.main()
                self.assertEqual(scan.call_count,1)
                self.assertEqual(len(idx.load(cache/'registry.json')['sources']),2)
                (src/'b.mp4').rename(src/'rename.mp4')
                idx.main()
                self.assertEqual(scan.call_count,1)
                (src/'a.mp4').write_bytes(b'changed')
                idx.main()
                self.assertEqual(scan.call_count,2)
                self.assertEqual(len(idx.load(cache/'PROGRESS.json')['pending']),2)
    def test_exclusion_and_context(self):
        from story_assets import inspect
        with self.assertRaisesRegex(ValueError,'Study material'):
            inspect(g.D/'studio.jpg','prop',0,False)
        self.assertEqual(g.select('evidence connects','target')['state'],'realization')
        self.assertRaises(ValueError,g.select,'two unrelated emotions','x')
        self.assertRaises(ValueError,g.timing,'unknown')
        self.assertIn('fan_sample',g.story(['ref-london'])['R13'])
