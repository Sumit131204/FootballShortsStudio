import json,unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from datetime import datetime,timezone,timedelta
import reference_guide as g
import story_atlas as atlas
import story_originality as o
import story_batch as sb

class LearningTests(unittest.TestCase):
    def test_story_exclusions(self):
        with patch.object(sb, 'exclusions', return_value={'test_id':['Messi','LM10']}):
            for story in [{'cast':['Messi']}, {'scenes':[[2,'LM10 appears']]},
                          {'incident':'E'}]:
                with self.assertRaisesRegex(SystemExit, 'Unavailable character'):
                    sb.check_availability([story], {'E':{'players':['Leo Messi']}})
            sb.check_availability([{'title':'Messina','originality':'Messi','cast':['New player']}], {})

    def test_study_coverage(self):
        data=g.story()
        man=g.get('storytelling/backgrounds/manifest')
        self.assertEqual(len(data),14)
        for k,v in data.items():
            study=g.board([k])[k]
            self.assertEqual(len(v['avoid']),4)
            item=man['sources'][k]
            self.assertEqual(item['sha256'],g.get('videos/'+k+'/metrics')['sha256'])
            self.assertEqual(atlas.digest(g.ROOT/study['internal_sheet']),item['sheet_sha256'])
            self.assertEqual([{a:b for a,b in x.items() if a!='frame'} for x in item['frames']],study['scene_study']['frames'])
        self.assertEqual(atlas.render(),(atlas.OUT/'STORIES.md').read_text('utf8'))
    def test_repeat(self):
        for v in g.story().values():
            s=v['avoid']
            self.assertTrue(o.compare(['different team',*s[1:]],s)['repeat'])
            self.assertFalse(o.compare([s[0],'new motive','different action','independent resolution'],s)['repeat'])
    def test_future_batch(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            with patch.object(sb,'root',root),patch.object(sb,'base',root/'stories'),patch.object(sb,'exclusions',return_value={}):
                sb.run('start')
                path=next((root/'stories/batches').glob('*.json'))
                b=sb.read(path)
                sb.run('compare',b['id'])
                now=datetime.now(timezone.utc)
                with self.assertRaises(SystemExit):o.validate(b,o.report(b,root),now)
                b['discovery']=dict(searched_at=now.isoformat(),queries=['fixture search'])
                r=b['stories'][0]['originality']
                r.update(dict.fromkeys(r,'test'))
                r.update(signature=['race','costly pass','mistaken target','empty boots'],closest_reference='R07',interest_url='https://example.invalid/news',expires=(now+timedelta(days=1)).isoformat())
                o.validate(b,o.report(b,root),now)
                b['stories']*=2
                with self.assertRaisesRegex(SystemExit,'Repeated mechanism'):o.validate(b,o.report(b,root),now)
                b['stories']=b['stories'][:1]
                r['signature']=g.story()['R14']['avoid']
                with self.assertRaisesRegex(SystemExit,'R14'):o.validate(b,o.report(b,root),now)
                r['expires']=now.isoformat()
                with self.assertRaisesRegex(SystemExit,'expired'):o.validate(b,o.report(b,root),now)
