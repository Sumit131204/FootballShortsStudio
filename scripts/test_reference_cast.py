import unittest
import reference_guide as g
import cast_notebook

class CastTests(unittest.TestCase):
    def test_coverage(self):
        times=g.get('comedy-timing/profiles')
        self.assertEqual(set(g.get('characters/roles')),set(times))
        for k,info in times.items():
            limit=info['beats'][-1]['end']
            c=g.cast(k)
            self.assertTrue(c['subjects'] and c['roles'])
            for t in [x['second'] for x in c['roles']]+[t for x in c['subjects'] for t in x['seconds']]:
                self.assertTrue(0<=t<limit,(k,t))
    def test_retrieval(self):
        for p in g.get('characters/profiles'):
            n=p['subject']
            note=g.get('characters/design_notes')[n]
            for key in [n,*note['aliases'],*p['aliases']]:
                a=g.character(key)['player_design']
                self.assertEqual([n],[x['subject'] for x in a['studies']],key)
                self.assertTrue(a['direction']['direction'])
    def test_no_leak(self):
        for key in ['Another Ronaldo','Another Fernandes','Another De Gea','New player']:
            a=g.character(key)['player_design']
            self.assertFalse(a['studies'])
            self.assertIsNone(a['direction'])
            self.assertTrue(a['method']['choices'])
        self.assertEqual(g.character('Cucurella')['player_design']['direction']['confidence'],'user direction only')
    def test_notebook(self):
        self.assertEqual(cast_notebook.render(),(g.D/'characters/CAST.md').read_text('utf8'))
    def test_role_leads_do_not_assign_traits(self):
        a=g.character('Lamine Yamal')['player_design']
        self.assertEqual({'R02','R08'},{x['recording'] for x in a['unverified_leads']})
        self.assertFalse(a['studies'])
        self.assertIsNone(a['direction'])
