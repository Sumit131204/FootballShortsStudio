"""Isolated fictional editorial exercise. Never opens the live batch for writing."""
import tempfile
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
import creative as c
import story_batch as batch


def fixture(s):
    d=c.worksheet(s)
    d.update(premise='A substitute wants his first minute', verified_sources='Fictional training match only',
             fiction='Invented players and fixture',mode='mixed',chosen=2,passes=1,
             rationale='Board and mismatched boots share one silhouette',
             ending='Coach wears the spare boot to spare him embarrassment',
             originality_comparison='Against shirt chase and corridor turn, this hinges on shared embarrassment and footwear.',
             duration_reason='')
    for h,frame,move,q,cost,ratings in zip(d['hooks'],
        ['Empty bench and ball','Anxious sub, raised number board and one slipper','Coach studies a stopwatch'],
        ['Ball rolls','Sub looks down','Thumb freezes'],['Where is he?','Can he play?','Time left?'],
        ['No face','Keep board high','Sport unclear'],[[2,0,1,2,2],[2,2,2,2,1],[1,1,1,2,2]]):
        h.update(frame=frame,first_second=move,question=q,tradeoff=cost,ratings=dict(zip(c.RATINGS.split(),ratings)))
    rows=[]
    for uid,start,end,q,action,face,gaze,body,emotion,cam,prop,review in [
        ('A',0,8,'Can he play?', 'Sub spots slipper under raised board','smile drops','down','stops','hope to panic','full','board','0s remove tunnel intro'),
        ('B',8,18,'Where is his boot?', 'Teammates point at coach wearing it','blush','left','hunch','shame','bench two-shot','boot','10s replace repeated question with pointing'),
        ('C',18,30,'Will coach laugh?', 'Coach trades boots then poses proudly in slipper','wink','at sub','salute','relief','paired feet then faces','slipper','26s hold matching stance for recognition')]:
        rows.append(dict(scene_id=uid,start_sec=start,end_sec=end,question=q,change=action,action=action,
                         face=face,gaze=gaze,body=body,dialogue='silent',pause='26Ã¢â‚¬â€œ27s' if uid=='C' else 'none',
                         emotion=emotion,camera=cam,sound='board click 0s' if uid=='A' else 'silence',
                         prop=prop,transition='cut on gaze' if uid!='C' else 'end on wink',retention=review))
    d['scenes']=rows
    d['jokes']=[dict(scene_id=rows[-1]['scene_id'],setup='0 board up', expectation='sub runs on',
        anticipation='1 eyes drop',reaction='2 freezes',pause='26Ã¢â‚¬â€œ27 music out',reveal='12 coach in boot',
        punchline='25 coach models slipper',final_reaction='28 sub grins')]
    d['mute']=dict(zip(c.GROUPS['mute'].split(),['numbered sub','board raised','one slipper','blush','shoe swap','coach mirrors stance']))
    d['inventory']=dict(zip(c.GROUPS['inventory'].split(),['fictional stand-ins','wink key','salute key','bench flat','shoe prop','offscreen trade','held keys','draw original inserts','one design day']))
    d['share']=dict(zip(c.GROUPS['share'].split(),['wink','coach models','kit error','laces','slipper','solidarity','spot boot early','tag forgetful teammate']))
    d['checks']=dict.fromkeys(d['checks'],True)
    d['weaknesses']=[dict(at=at,problem=p,fix=f) for at,p,f in
                     [(0,'tiny board','crop tighter'),(10,'repeated line','point'),(26,'rushed wink','hold one second')]]
    d['feasibility']=3
    for k,v,e in zip(c.SCRIPT,[16,12,11],['shared footwear reversal','slipper visible','coach shares shame']):
        d['scores'][k].update(points=v,evidence=e)
    return d


class Creative(unittest.TestCase):
    def test_board(self):
        shot=dict(start_sec=0,end_sec=1,duration_frames=30,direction=dict.fromkeys(c.SHOT.split(),"fixture"))
        c.check_board([shot])
        with self.assertRaises(ValueError):
            c.check_board([dict(shot,duration_frames=29)])
        del shot["direction"]["angles"]
        with self.assertRaises(ValueError):
            c.check_board([shot])

    def test_review(self):
        s=dict(batch='test',choice=1,concept=dict(title='Slipper'))
        d=fixture(s)
        self.assertEqual(c.evaluate(d,s),39)
        self.assertEqual(c.evaluate(dict(d,feasibility=0),s),39)
        for flag in d['checks']:
            with self.assertRaises(ValueError):
                c.evaluate(dict(d,checks={**d['checks'],flag:False}),s)
        for change in [dict(chosen=1),dict(hooks=d['hooks'][:2]),dict(jokes=[]),dict(passes=3),
                       dict(blockers=['missing pose']),dict(mute={}),dict(inventory={}),
                       dict(scores={**d['scores'],'impact':dict(points=16,evidence='high')})]:
            with self.assertRaises(ValueError):
                c.evaluate(dict(d,**change),s)
        for row,key in [(d['scenes'][1],'retention'),(d['scenes'][2],'emotion'),(d['jokes'][0],'pause')]:
            old=row.pop(key)
            with self.assertRaises(ValueError):
                c.evaluate(d,s)
            row[key]=old

    def test_footballer_rubric(self):
        self.assertEqual(batch.pitch_caps,[20,20,15,15,10,10,5,5])
        events={i:dict(players=['A','B'],date='2026-01-01',checked='2026-01-02',evidence='fixture') for i in range(5)}
        rows=[dict(incident=i,leads=['A','B'],fan_led=False,interaction='A answers B',
                   punchline='end',blockers='fixture',seconds=25) for i in events]
        rows[4].update(leads=[],fan_led=True,interaction='')
        rows[3].update(leads=['A'],interaction='')
        batch.validate_cast(rows,events)
        for index,change in [(3,dict(leads=[],fan_led=True)),(0,dict(interaction='')),
                             (1,dict(leads=['A','C'])),(2,dict(seconds=41))]:
            altered=rows.copy()
            altered[index]=rows[index]|change
            with self.assertRaises(SystemExit):
                batch.validate_cast(altered,events)
        events[0]['checked']=''
        with self.assertRaises(SystemExit):
            batch.validate_cast(rows,events)

    def test_v3_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            base=root/'stories'
            with patch.multiple(batch,root=root,base=base,history=base/'history.json'):
                cache=patch.object(batch.football_memes,'records',return_value=[dict(id='fixture',subjects=['a','b','c'],classification='fact',verified=__import__('datetime').date.today().isoformat(),tags=[])])
                cache.start()
                self.addCleanup(cache.stop)
                batch.run('start')
                path=next((base/'batches').glob('*.json'))
                key=path.stem
                data=c.read(path)
                self.assertEqual(data['direction'],3)
                self.assertEqual(data['rubric'],3)
                report=root/'research/football-events'/(key+'.json')
                research=c.read(report)
                date=research['date'][:10]
                research['sources']['S1'].update(title='test',url='https://example.invalid',published=date)
                research['events']={}
                data['stories']=[]
                for i in range(5):
                    k=str(i)
                    research['events'][k]=dict(date=date,checked=date,players=['a','b','c'],verified=True,
                                              evidence='fixture',facts='fiction',sources=['S1'])
                    row=dict.fromkeys(batch.fields,'fixture')
                    row.update(dict.fromkeys('premise motivation interaction escalation turn mute punchline blockers'.split(),'test'))
                    row.update(mechanism='fixture '+k,meme_subjects=['a','b','c'],meme_ids=['fixture'],meme_decision='fixture',visible_cause='fixture',hold_reason='fixture',silent_payoff='fixture')
                    row.update(title=k,incident=k,leads=['a','b','c'],fan_led=False,feasibility=i,
                               scenes=[[30,'action']],seconds=30,difficulty='High',realism=1,
                               score=[20-i,12,11],reasons=['fixture']*3)
                    data['stories'].append(row)
                data['recommendations']=dict.fromkeys(data['recommendations'],'test')
                c.save(path,data)
                c.save(report,research)
                batch.run('memes',key)
                c.save(root/'research/competitors'/(key+'-opportunities.json'),
                       {k:dict.fromkeys(batch.TREND_FIELDS,'fixture')|dict(stage='unknown') for k in research['events']})
                data['stories'][1]['mechanism']='fixture 0'
                c.save(path,data)
                with self.assertRaisesRegex(SystemExit,'distinct causal'):
                    batch.run('review',key)
                data['stories'][1]['mechanism']='fixture 1'
                c.save(path,data)
                batch.run('review',key)
                self.assertIn('43/50',path.with_suffix('.md').read_text(encoding='utf8'))
                self.assertEqual(c.read(path)['status'],'pending')

    def test_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            base=root/'stories'
            key='20000101-000000-abcdef'
            with patch.multiple(batch,root=root,base=base,history=base/'history.json'):
                stories=[]
                events={}
                for i in range(5):
                    k=str(i)
                    events[k]=dict(date='2000-01-01',verified=True,facts='fixture only',sources=['s'])
                    stories.append(dict.fromkeys(batch.fields,'fixture') | dict(title=k,incident=k,
                        scenes=[[30,'test']],seconds=30,difficulty='Low',realism=3,score=[1]*8,reasons=['test']*8))
                c.save(base/'batches'/(key+'.json'),dict(id=key,status='draft',stories=stories,
                       recommendations=dict.fromkeys(['overall','comedy','emotional','easiest'],'test')))
                c.save(root/'research/football-events'/(key+'.json'),dict(events=events,date='2000-01-01',
                       window='fixture',sources=dict(s=dict(url='https://example.invalid',title='test',published='2000-01-01'))))
                batch.run('trends',key)
                with self.assertRaises(SystemExit):
                    batch.run('review',key)
                c.save(root/'research/competitors'/(key+'-opportunities.json'),
                       {k:dict.fromkeys(batch.TREND_FIELDS,'fixture')|dict(stage='unknown') for k in events})
                batch.run('review',key)
                with self.assertRaises(FileNotFoundError):
                    c.selection(root,key,2)
                batch.run('select',key,'2')
                self.assertEqual(c.selection(root,key,2)['concept']['title'],'1')
                def resume(action):
                    args=['creative.py',action,'slipper',key,'2']
                    with patch.object(c,'root',root), patch.object(sys,'argv',args):
                        c.main()
                resume('init')
                folder=root/'episodes/slipper'
                path=folder/'creative.json'
                with self.assertRaises(ValueError):
                    resume('init')
                d=fixture(c.selection(root,key,2))
                d['chosen']=0
                c.save(path,d)
                resume('hook')
                self.assertEqual(c.read(path)['chosen'],2)
                (folder/'story.md').write_text('Fictional boot exchange')
                resume('finalize')
                self.assertEqual(c.read(folder/'creative_review.json')['score'],39)
                with self.assertRaises(SystemExit):
                    batch.run('select',key,'3')
