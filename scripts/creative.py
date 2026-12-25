"""Selected-only editorial worksheet and collector preflight. No media operations."""
import reference_guide
import argparse
import hashlib
import json
import re
from story_batch import root, read, save, learning_input, CAPS, SCRIPT

LEGACY = dict(hook=15, clarity=10, relevance=10, impact=15, retention=15,
            visual=10, payoff=10, originality=10, feasibility=5)
GROUPS = {
    'mute': 'who situation conflict feeling change ending',
    'inventory': 'registry expressions poses backgrounds props interactions hyperframes missing_art time',
    'share': 'reaction surprise relatable detail callback reward replay fan_share',
    'checks': 'facts opening progression payoff original honest animatable assets concept mute'
}
BEAT = 'question change action face gaze body dialogue pause emotion camera sound prop transition retention'
JOKE = 'setup expectation anticipation reaction pause reveal punchline final_reaction'
HOOK = 'frame first_second question tradeoff'
RATINGS = 'football emotion curiosity readability feasibility'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def selection(base, batch, choice):
    require(re.fullmatch(r"[A-Za-z0-9-]+", batch), "Invalid batch")
    base = base / "stories"
    b = read(base / "batches" / (batch+".json"))
    h = read(base / "history.json")["batches"][batch]
    s = read(base / "selected" / (batch+".json"))
    require(type(choice) is int and 1 <= choice <= 5 and len(b["stories"]) == len(h) == 5
            and b["status"] == "selected" and choice == b["choice"] == s["choice"]
            and s["batch"] == batch and s["concept"] == b["stories"][choice-1]
            and [x["status"] for x in h] == ["selected" if i == choice else "rejected" for i in range(1,6)]
            and [x["title"] for x in h] == [x["title"] for x in b["stories"]], "Selection mismatch")
    if b.get("direction")==3:
        from football_memes import gate
        gate(s["concept"])
    return s


def blank(fields):
    return dict.fromkeys(fields.split(), '')


def worksheet(s):
    return dict(reference_timing=reference_guide.board(s['concept'].get('meme_ids',[])) if 'meme_ids' in s['concept'] else {},direction=3 if "meme_ids" in s["concept"] else 2, feasibility=None, batch=s['batch'], choice=s['choice'], title=s['concept']['title'],
                premise='', verified_sources='', fiction='', mode='', passes=0, blockers=[],
                hooks=[dict(**blank(HOOK), ratings=blank(RATINGS)) for _ in range(3)],
                chosen=0, rationale='', ending='', originality_comparison='', duration_reason='',
                scenes=[dict(scene_id='', start_sec=0, end_sec=0, **blank(BEAT))],
                jokes=[dict(scene_id='', **blank(JOKE))],
                weaknesses=[dict(at=0, problem='', fix='') for _ in range(3)],
                scores={k:dict(points=None, evidence='') for k in SCRIPT},
                **{k:blank(v) for k,v in GROUPS.items()})


def filled(row, fields):
    for key in fields.split():
        val = row.get(key)
        require(isinstance(val, str) and val.strip() and val.strip().lower() not in
                ('todo','tbd','unknown','-','?'), 'Missing evidence for '+key)


def integer(n, cap):
    return type(n) is int and 0 <= n <= cap


def winner(hooks, v2=True):
    require(len(hooks)==3, 'Compare three hooks')
    ranks = []
    for h in hooks:
        filled(h, HOOK)
        values = [h['ratings'][k] for k in RATINGS.split()]
        require(all(integer(v,2) for v in values), 'Hook ratings 0â€“2')
        merit = values[:-1] if v2 else values
        ranks.append((min(merit)>0, sum(merit), values[3], values[2]))
    require(len({h['frame'].strip().casefold() for h in hooks})==3 and max(ranks)[0],
            'Need distinct frames and a viable hook')
    return ranks.index(max(ranks))+1


SHOT = "composition positions angles actions expressions foreground midground background props reveal transition cues purpose"


def check_board(rows):
    for row in rows:
        filled(row.get('direction',{}), SHOT)
        a,b=row['start_sec'],row['end_sec']
        require(all(abs(t*30-round(t*30))<1e-6 for t in (a,b)), 'Off-frame shot boundary')
        require(row.get('duration_frames')==round((b-a)*30)>0, 'Check shot duration')


def timeline(rows):
    return [(r['scene_id'], r['start_sec'], r['end_sec']) for r in rows]


def evaluate(d, s):
    if "meme_ids" in s["concept"]:
        require(d.get("direction")==3, "V3 worksheet required")
    for k in ('batch','choice','title'):
        require(d[k]==(s['concept']['title'] if k=='title' else s[k]), 'Wrong '+k)
    require(integer(d['passes'],2) and d['blockers']==[], 'Pass limit or unresolved blocker')
    filled(d,'premise verified_sources fiction rationale ending originality_comparison')
    for key, fields in GROUPS.items():
        if key=='checks':
            for gate in fields.split():
                require(d[key].get(gate) is True, 'Unresolved '+gate)
        else:
            filled(d[key], fields)
    require(d['chosen']==winner(d['hooks'], d.get('direction') in (2,3)), 'Use winning hook')
    ids = set()
    t = 0
    for row in d['scenes']:
        filled(row, BEAT+' scene_id')
        a,b = row['start_sec'],row['end_sec']
        require(all(type(x) in (int,float) for x in (a,b)) and a==t<b<1e6 and
                row['scene_id'] not in ids, 'Check scene clock and IDs')
        ids.add(row['scene_id'])
        t = b
    require(ids, 'No scenes')
    if not 25<=t<=40:
        filled(d,'duration_reason')
    require(d['mode'] in ('comedy','emotional','dramatic','mixed'), 'Set mode')
    require(isinstance(d['jokes'],list) and (d['jokes'] or d['mode'] in ('emotional','dramatic')),
            'Missing joke direction')
    for j in d['jokes']:
        filled(j,JOKE)
        require(j['scene_id'] in ids, 'Link joke to scene')
    require(len(d['weaknesses'])==3, 'Three targeted fixes')
    for w in d['weaknesses']:
        filled(w,'problem fix')
        require(0<=w['at']<t, 'Fix outside runtime')
    total = 0
    v2 = d.get('direction') in (2,3)
    if v2:
        require(integer(d.get('feasibility'),5), 'Separate feasibility 0-5')
    limits = SCRIPT if v2 else LEGACY
    require(set(d['scores'])==set(limits), 'Wrong worksheet rubric')
    for key,cap in limits.items():
        row = d['scores'][key]
        filled(row,'evidence')
        require(integer(row['points'],cap), 'Score outside cap for '+key)
        total += row['points']
    return total


def review(folder, s, finalize=False):
    path = folder/'creative.json'
    script = folder/'story.md'
    receipt = folder/'creative_review.json'
    d = read(path)
    total = evaluate(d,s)
    require(script.read_text(encoding='utf-8-sig').strip(), 'Empty story')
    stamp = dict(score=total, hook=d['chosen'], sha256=hashlib.sha256(
        json.dumps([s,d,script.read_text(encoding='utf-8-sig')],sort_keys=True).encode()).hexdigest())
    if d.get('direction') in (2,3):
        stamp.update(out_of=sum(SCRIPT.values()), feasibility=d['feasibility'], direction=d['direction'])
    if finalize:
        save(receipt,stamp)
        return stamp
    require(read(receipt)==stamp, 'Stale creative review')
    for name in ('storyboard.json','asset_plan.json'):
        require(timeline(read(folder/name)['scenes'])==timeline(d['scenes']), 'Creative clock mismatch in '+name)
    if d.get('direction') in (2,3):
        check_board(read(folder/'storyboard.json')['scenes'])
    return [path,receipt]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['init','hook','finalize'])
    parser.add_argument('episode')
    parser.add_argument('batch')
    parser.add_argument('choice',type=int)
    args = parser.parse_args()
    require(re.fullmatch('[a-z0-9_-]+',args.episode),'Invalid episode')
    s = selection(root,args.batch,args.choice)
    folder = root/'episodes'/args.episode
    path = folder/'creative.json'
    if args.action=='init':
        require(not path.exists(),'Resume existing worksheet')
        save(path,dict(**worksheet(s),learning=learning_input(root)))
    elif args.action=='hook':
        d = read(path)
        require((d['batch'],d['choice'])==(s['batch'],s['choice']), 'Wrong worksheet')
        d['chosen'] = winner(d['hooks'], d.get('direction') in (2,3))
        save(path,d)
        print('Use hook',d['chosen'])
    else:
        print(review(folder,s,True))


if __name__=='__main__':
    main()
