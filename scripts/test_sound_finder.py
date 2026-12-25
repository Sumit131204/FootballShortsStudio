import hashlib,json,tempfile,unittest,wave
from pathlib import Path
import sound_finder as sf
import audio_rights

class Finder(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.path=self.root/'assets/sound-effects/003.wav'
        self.path.parent.mkdir(parents=True)
        with wave.open(str(self.path),'wb') as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(8000)
            f.writeframes(bytes(1600))
        self.h=hashlib.sha256(self.path.read_bytes()).hexdigest()
        self.meta=dict(file='assets/sound-effects/003.wav',title='Soccer ball quick kick',source='https://example.invalid/kick',license='test',sha256=self.h)
        self.path.with_name('effects.json').write_text(json.dumps([self.meta]))
        self.rights=self.root/'episodes/demo/audio/user_rights.json'
        self.rights.parent.mkdir(parents=True)
        self.row=dict(episode='demo',file='003.wav',sha256=self.h,status=audio_rights.USER,evidence='fixture only')
        self.rights.write_text(json.dumps([self.row]))
    def test_reusable_match(self):
        self.meta.update(author='fixture',download='https://example.invalid/003.wav')
        self.path.with_name('effects.json').write_text(json.dumps([self.meta]))
        catalog=self.root/'assets/audio/reusable_sfx.json'
        catalog.parent.mkdir()
        catalog.write_text(json.dumps(dict(terms='fixture',scope='fixture',files={self.meta['file']:self.meta})))
        found=sf.find('kick',sf.inventory(self.root,'other'))
        self.assertEqual(found['selected'],self.meta['file'])
        self.assertEqual(found['candidates'][0]['rights'],'reusable effect')
        self.rights.write_text(json.dumps([dict(self.row,conflict=True)]))
        self.assertIsNone(sf.find('kick',sf.inventory(self.root,'demo'))['selected'])
        self.path.with_name('effects.json').write_text(json.dumps([dict(self.meta,source='changed')]))
        self.assertIsNone(sf.find('kick',sf.inventory(self.root,'other'))['selected'])
    def test_scope(self):
        self.assertEqual(sf.find('kick',sf.inventory(self.root,'demo'))['state'],'audition')
        for ep in (None,'other'):
            self.assertEqual(sf.find('kick',sf.inventory(self.root,ep))['state'],'review rights')
        with self.assertRaises(ValueError):list(sf.inventory(self.root,'../other'))
    def test_conflict_precedence(self):
        self.rights.write_text(json.dumps([self.row,dict(self.row,conflict=True)]))
        self.assertEqual(sf.find('kick',sf.inventory(self.root,'demo'))['state'],'missing')
    def test_changed_file(self):
        self.path.write_bytes(b'changed')
        x=list(sf.inventory(self.root,'demo'))[0]
        self.assertEqual(x['rights'],'blocked')
        self.assertFalse(x['evidence'])
    def test_lookup(self):
        x=sf.find('football kick',sf.inventory(self.root))
        self.assertEqual(x['candidates'][0]['seconds'],.1)
        self.assertEqual(sf.find('goalpost',sf.inventory(self.root))['state'],'missing')
        self.assertEqual(sf.find('quiet',[])['state'],'intentional quiet')
    def test_music_intent(self):
        x=dict(next(sf.inventory(self.root)),kind='music',tags=['memory'])
        self.assertFalse(sf.find('music',[x],intent='chase')['candidates'])
        self.assertTrue(sf.find('music',[x],intent='memory')['candidates'])
        self.assertFalse(sf.find('kick',[x])['candidates'])
    def test_full_memory(self):
        self.assertEqual(set(sf.guide.get('sound-design/cues')),{v['study'] for v in sf.CHOICES.values()})
        for k in sf.CHOICES:
            r=sf.recommend(k)
            self.assertTrue(set(r['suggestions'])<=sf.FAMILIES.keys())
            self.assertTrue(r['heard'] and r['music'] and r['effects'])
        self.assertEqual(sf.memory(),(sf.guide.D/'sound-design/MEMORY.md').read_text('utf8'))
    def test_plan(self):
        d=sf.read(sf.ROOT/'templates/sound-finder/example.json')
        d['episode']='demo'
        result=sf.plan(d,self.root)
        self.assertNotIn(28,result['gaps'])
        self.assertIn(43,result['gaps'])
        self.assertEqual(result['cues'][1]['search']['candidates'][0]['duration_check'],'shorter than window')
        d['beats'][3]['frame']=58
        with self.assertRaises(ValueError):sf.plan(d,self.root)
        d['beats'][3]['frame']=59
        d['beats'][2]['frame']=38
        with self.assertRaises(ValueError):sf.plan(d,self.root)
