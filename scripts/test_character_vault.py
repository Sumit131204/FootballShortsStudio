"""Offline fixtures only. Tiny alpha swatches stand in for files."""
import tempfile,unittest
from pathlib import Path
from datetime import date,timedelta
from PIL import Image
from character_vault import Store,MATCH,APPROVED,CANDIDATE,LEGACY,schedule,save
from character_reuse import preflight,apply_queue
from story_assets import slug
class VaultTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.s=Store(self.root)
        self.name='Fixture Example'
        self.record=dict(name=self.name,aliases=['EX','Fíxture'],nationality='Test',birth_date='1990-01-01',research={k:self.fact() for k in ('identity','appearance','anatomy','kit')})
        self.s.record(self.record)
        self.p=self.s.find('EX')
        self.n=0
        self.s.ingest(dict(name='EX',kind='reference',version='input',path=self.swatch(),period='A',user_supplied=True,authorization='animation',provenance='synthetic user source'))
        self.master=self.add('master','front')
    def fact(self,age=0):
        return dict(checked=str(date.today()-timedelta(days=age)),confidence='high',period='A',club='New',finding='synthetic',sources=[dict(url='https://example.invalid/test',published='fixture',context='test')])
    def swatch(self):
        self.n+=1
        path=self.root/'assets/incoming'/f'{self.n}.png'
        path.parent.mkdir(parents=True,exist_ok=True)
        im=Image.new('RGBA',(2,1))
        im.putpixel((0,0),(self.n,1,1,255));im.save(path)
        return str(path.relative_to(self.root))
    def approve(self,a):
        self.s.review(dict(name='EX',id=a['id'],status=APPROVED,sha256=a['sha256'],visual_review=True,rights_checked=True,reviewer='test',evidence='synthetic review'))
    def add(self,kind,label,approved=True,**opts):
        d=dict(name='EX',version='v1',kind=kind,label=label,author='test',license='fixture',provenance='fixture',face_mode='complete',path=self.swatch())
        if kind=='expression':d.update(dict.fromkeys(MATCH,'neutral'),gaze='left')
        d.update(opts)
        ident=self.s.ingest(d)
        a=next(a for a in self.p['assets'] if a['id']==ident)
        if approved:self.approve(a)
        return a
    def req(self,kind='master',label='front',**kwargs):
        return dict(dict(name='EX',kind=kind,label=label,period='A'),**kwargs)
    def action(self,*args,**kwargs):
        return self.s.decide(self.req(*args,**kwargs))['action']
    def test_distinct_player_briefs(self):
        self.p['assets'].clear()
        self.p['active_master']=None
        self.p['full_name']='Kylian Mbappé'
        report=self.s.plan([self.req(),self.req(),self.req(name='Marc Cucurella'),self.req(name='Bruno Fernandes')])
        self.assertEqual(len(report['generation_requests']),1)
        brief=report['generation_requests'][0]['player_design']
        self.assertEqual(brief['studies'][0]['frames'],'R10 3,51')
        self.assertIn('wrist',brief['direction']['direction'])
        curly,bruno=[row['player_design'] for row in report['rows'][2:]]
        self.assertIn('curls',curly['direction']['direction'])
        self.assertIn('incisors',bruno['direction']['direction'])
    def test_design_period_history(self):
        for period,anchor in [('A','hair'),('B','stance'),('A','ears'),('A','ears')]:
            self.s.record(dict(name=self.name,design={'individuality':{period:{'anchor':anchor}}}))
        rows=self.s.plan([self.req(period=x) for x in 'ABC'])['rows']
        self.assertEqual([r['anchor'] for r in rows[0]['player_design']['period_notes']],['hair','ears'])
        self.assertEqual(rows[1]['player_design']['period_notes'],[{'anchor':'stance'}])
        self.assertNotIn('period_notes',rows[2]['player_design'])
    def test_repeat(self):
        report=self.s.plan([self.req(),self.req()])
        self.assertEqual(report['metrics']['reuse_percent'],100)
        self.assertEqual(report['generation_requests'],[])
        self.assertIsNone(report['metrics']['credits'])
    def test_missing(self):
        self.add('expression','smile')
        report=self.s.plan([self.req(),self.req('expression','smile'),self.req('expression','shock'),self.req('expression','shock')])
        self.assertEqual([r['label'] for r in report['generation_requests']],['shock'])
    def test_transfer(self):
        self.add('outfit','home',club='Old',period='A',editable=True)
        self.assertEqual(self.action(club='New',number=8),'REUSE_EXISTING')
        self.assertEqual(self.action('outfit','home',club='New'),'ADAPT_EXISTING')
    def test_alias(self):
        self.assertIs(self.s.find('Fixture'),self.s.find('EX'))
        self.assertIs(self.s.find(self.p['id']),self.p)
        self.assertIsNone(self.s.find('EX',dict(birth_date='1998-01-01')))
    def test_cache(self):
        self.assertEqual(self.s.plan([self.req(fields=['identity','appearance'])])['research_requests'],[])
    def test_refresh(self):
        self.p['research']['appearance']=[self.fact(60)]
        rows=self.s.plan([self.req(fields=['identity','appearance'])])['research_requests']
        self.assertEqual([x['field'] for x in rows],['appearance'])
    def test_unknown(self):
        r=self.s.decide(self.req(name='Person Unknown'))
        self.assertEqual(r['action'],'RESEARCH_REQUIRED')
        self.assertIn('gestures',[q['field'] for q in r['research']])
    def test_legacy(self):
        self.master['status']=LEGACY
        self.p['active_master']=None
        self.assertEqual(self.action(),'CREATE_NEW_CHARACTER')
        with self.assertRaises(ValueError):self.approve(self.master)
    def test_corruption(self):
        path=self.root/self.master['path']
        path.write_bytes(b'broken')
        self.assertEqual(self.action(),'VISUAL_REVIEW_REQUIRED')
        path.unlink()
        self.assertEqual(self.s.audit()['errors'],[self.master['path']])
    def test_interrupt(self):
        self.add('pose','wave',False)
        self.s=Store(self.root)
        self.assertEqual(self.action(),'REUSE_EXISTING')
        self.assertEqual(self.action('pose','wave'),'VISUAL_REVIEW_REQUIRED')
    def test_duplicate(self):
        a=self.add('pose','wave')
        self.assertEqual(self.s.ingest(a),a['id'])
        self.assertEqual(len(self.p['assets']),2)
    def test_independent(self):
        rows=schedule([dict(id=str(i),study='R10',event=20,delay=i,transition=2,hold=20,recovery=4) for i in [2,8]])
        self.assertEqual([r['reaction'] for r in rows.values()],[22,28])
    def test_dependencies(self):
        path=self.root/self.master['path']
        before=path.read_bytes()
        self.add('master','front',version='v2')
        self.assertEqual(path.read_bytes(),before)
        self.assertEqual(self.action(version='v1'),'VISUAL_REVIEW_REQUIRED')
    def test_source(self):
        self.assertTrue(self.s.decide(self.req())['source'])
        self.assertEqual(self.action(period='B'),'SOURCE_REFERENCE_REQUIRED')
        self.p['sources'][0]['authorization']='study'
        self.assertEqual(self.action(),'SOURCE_REFERENCE_REQUIRED')
    def test_research_still_cli(self):
        import io,json,character_vault
        from unittest.mock import patch
        self.p['sources'].clear()
        self.p['assets'].clear()
        self.p['active_master']=None
        base=['character_vault.py','research','EX','--period','A','--fields','identity,appearance,anatomy']
        for flags,expected in [([], 'SOURCE_REFERENCE_REQUIRED'),(['--still'],'CREATE_NEW_CHARACTER'),(['--still','--fields','identity,memes'],'RESEARCH_REQUIRED')]:
            with patch('sys.argv',base+flags),patch('character_vault.Store',return_value=self.s),patch('character_vault.guide.character',return_value={}),patch('sys.stdout',new_callable=io.StringIO) as output:
                character_vault.main()
                self.assertEqual(json.loads(output.getvalue())['action'],expected)
    def test_browser_fallback(self):
        r=self.s.decide(self.req(name='New person',chrome=False))
        self.assertTrue(all(q['provider']=='web_search' for q in r['research']))
    def test_eyes(self):
        self.assertEqual(self.action('eyes','right'),'VISUAL_REVIEW_REQUIRED')
        with self.assertRaises(ValueError):self.add('mouth','A')
    def test_equivalent(self):
        self.add('expression','suspicious')
        self.assertEqual(self.action('expression','doubtful sideways glance',gaze='left'),'VISUAL_REVIEW_REQUIRED')
        self.assertEqual(self.action('expression','doubtful sideways glance',gaze='left',equivalence_review='matches left target'),'REUSE_EXISTING')
        self.assertEqual(self.action('expression','suspicious',gaze='right'),'GENERATE_MISSING_VARIANT')
    def test_events(self):
        e=dict(event='generated',event_id='1',episode='demo',name='EX',asset_id=self.master['id'],credits=3,seconds=4)
        self.s.event(e);self.s.event(e)
        self.s.event(dict(e,event_id='2',event='failed',credits=0))
        m=self.s.plan([],episode='demo')['metrics']
        self.assertEqual((m['generation_calls'],m['credits'],m['generated'],m['failed_attempts']),(2,3,1,1))
    def test_collection(self):
        actor=dict(name='EX',period='A',expression_sequence=[],action_sequence=[[0,'wave']])
        jobs=dict(ex=dict(category='master',path=self.master['path'],character='EX'),ex_source=dict(category='reference',path='pending'),ex_wave=dict(category='pose',path='missing',character='EX'))
        p=dict(scenes=[dict(scene_id='A',characters=[actor])])
        result=preflight(self.s,p,jobs,'demo',slug)
        self.assertEqual(jobs['ex_source']['path'],self.p['sources'][0]['path'])
        self.assertEqual(list(result['blocking']),['ex_wave'])
        queue=[dict(id='ex_wave',category='pose',character='EX')]
        apply_queue(queue,result)
        self.assertEqual(queue[0]['route'],'GENERATE')
    def test_motion(self):
        path=self.root/'assets/wave.json'
        data=dict(scope='signature',frames=14,fps=30,keyframes=[[0,0],[6,1]],joints={'arm':'chest'},anchors={'hand':[0,1]},easing='ease',anticipation=2,overshoot=1,follow_through=2,delay=2,hold=5,recovery=3,replacements=[],contacts=[],sync=[dict(frame=5)],study='R11')
        save(path,data)
        self.add('motion','wave',path='assets/wave.json')
        self.assertEqual(self.action('motion','wave'),'REUSE_EXISTING')
        save(path,dict(data,sync=[dict(frame=14)]))
        with self.assertRaises(ValueError):self.add('motion','break',path='assets/wave.json')

    def test_general_motion_retarget(self):
        data=dict(scope='general',frames=14,fps=30,keyframes=[[0,0],[6,1]],joints={'arm':'chest'},anchors={'hand':[0,1]},easing='ease',anticipation=2,overshoot=1,follow_through=2,delay=2,hold=5,recovery=3,replacements=[],contacts=[],sync=[dict(frame=5)],study='R11')
        save(self.root/'assets/general.json',data)
        self.add('motion','wave',path='assets/general.json',rig='A')
        self.add('master','front',version='v2')
        self.assertEqual(self.action('motion','wave',rig='A'),'ADAPT_EXISTING')
        self.assertEqual(self.action('motion','wave',rig='B'),'GENERATE_MISSING_VARIANT')
    def test_socket_collision(self):
        self.add('master','front',version='v2',face_mode='modular',layout='m',empty_sockets=['eyes'])
        self.add('eyes','left',version='v2',layout='m',cleared_socket='eyes')
        req=self.req('eyes','left',layout='m',frame=0)
        self.assertEqual([r['action'] for r in self.s.plan([req,req])['rows']],['REUSE_EXISTING','VISUAL_REVIEW_REQUIRED'])
    def test_research_partial_and_low(self):
        self.s.record(dict(name='EX',research=dict(appearance=dict(self.fact(),confidence='low',period='B'))))
        self.assertEqual(self.action(fields=['appearance'],period='B'),'RESEARCH_REQUIRED')
        self.assertEqual(self.action(fields=['appearance'],period='A'),'REUSE_EXISTING')
        self.assertEqual(len(self.p['research']['appearance']),2)
    def test_dashboard_projection(self):
        self.s.publish()
        self.assertTrue((self.root/'tools/character-library/registry.js').exists())
        self.assertTrue((self.s.base/self.p['id']/'asset_manifest.json').exists())
        self.assertTrue((self.root/'research/characters'/self.p['id']/'sources.json').exists())
