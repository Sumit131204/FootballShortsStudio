"""Compile human-reviewed studies, with source-bound evidence and dissent."""
import football_memes as fm
from reference_index import D,V,load,save
def publish():
    db={r['id']:r for r in fm.records()}
    sources=load(D/'registry.json')['sources']
    index=[];profiles={};sounds={};patterns={}
    studies=load(D/'studies.json')
    if len({r['id'] for r in studies})!=len(studies):raise ValueError('duplicate study')
    for row in studies:
        k=row['id'];d=V/k;m=load(d/'metrics.json')
        if not any(a['id']==k and a['sha256']==m['sha256'] for a in sources.values()):continue
        if row.get('sha256')!=m['sha256']:raise ValueError('bind review to registered hash '+k)
        if not row.get('sound') or not row.get('lesson') or not row.get('beats'):raise ValueError('incomplete review '+k)
        beats=row['beats'];ts=[s for s,_ in beats]+[m['seconds']]
        assert all(a<b for a,b in zip(ts,ts[1:]))
        stream=next(t for t in m['probe']['streams'] if 'width' in t)
        wh=f"{stream['width']}×{stream['height']}"
        index.append(f"|[{k}](videos/{k}/review.md)|{m['original']}|{wh}|{m['fps']}|{m['seconds']}|{m['updates_per_s']}|")
        au=m['sound']
        profiles[k]=dict(mechanism=row['pattern'],evidence=row['ids'],beats=[dict(start=s,end=ts[j+1],intent=t) for j,(s,t) in enumerate(beats)],principle=row['lesson'])
        sounds[k]=dict(heard=row['sound'],quiet=au['quiet'],onsets=au['onsets'])
        patterns.setdefault(row['pattern'],[]).append(k)
        refs=[db[i] for i in row['ids']]
        lines=[f"# {k} · {row['name']}",m['original'],f"Measured {wh}, {m['fps']} fps, {m['seconds']} s. Active bounds at analysis size {m['active_bbox_144x256']}. Substantial picture changes/s {m['updates_per_s']}.",
        '[Overview](overview.jpg) · [Adaptive sequences](detail.jpg) · [Per-frame log](motion.csv) · [Probe and candidates](metrics.json)',
        f"Cut or flash candidates {m['cuts']}. Near-still candidates {m['holds']}. No confirmed accidental pause. Exclude interface, marks and replay tails from acting analysis.",
        '## Visual interpretation and approximate beat boundaries','\n'.join(f"- {s:g}–{ts[j+1]:g} s · {t}" for j,(s,t) in enumerate(beats)),row['lesson'],
        '## Listening by ear in seconds',row['sound'],
        f"[50 ms measurements](sound.csv) · RMS {au['rms_dbfs']} dBFS. P10/P95 {au['p10_p95_dbfs']}. Below −50 dBFS {au['quiet']}. Flux peaks {au['onsets']}. Pulse candidate BPM and correlation {au['pulse_candidate']} (unverified).",
        '## Documented context and interpretation']
        fan=load(D/'football-memes/supporters.json',{}).get(k)
        if fan:
            lines.append(f"Fan sample [{fan['thread_date']}]({fan['url']}) ({fan['precision']}, no consensus assumed). {fan['reading']}")
        for r in refs:
            lines.extend([r['event']+' · '+r['origin'],r['context'],' · '.join('['+s['published']+']('+s['url']+')' for s in r['sources'])])
        (d/'review.md').write_text('\n\n'.join(lines)+'\n',encoding='utf8')
    (D/'inventory.md').write_text('\n'.join(['# Reviewed sources','Seconds use the picture clock. See registry.json for hashes and aliases.','|ID|Original|Picture|fps|Seconds|Updates/s|','|---|---|---|---|---|---|']+index),encoding='utf8')
    save(D/'comedy-timing/profiles.json',profiles)
    save(D/'sound-design/cues.json',sounds)
    save(D/'storytelling/patterns.json',{p:dict(examples=ids,status='recurring' if len(ids)>1 else 'single') for p,ids in patterns.items()})
    windows=load(D/'comedy-timing/windows.json')['rows']
    ranges={}
    for k in profiles:
        for phase,(start,end) in windows.get(k,{}).items():
            ranges.setdefault(phase,{})[k]=round(end-start,3)
    save(D/'comedy-timing/ranges.json',{k:dict(seconds=v,observed=[min(v.values()),max(v.values())]) for k,v in ranges.items() if len(v)>=3})
    save(D/'PROGRESS.json',dict(discovered=len(sources),measured=sorted({v['id'] for v in sources.values()}),visual=list(profiles),listened=list(sounds),pending=sorted({v['id'] for v in sources.values()}-profiles.keys()),next='Inspect overview, detail and full audio for each pending ID, append a hash-bound study, then run reference_publish.py. With no pending IDs, stop at Phase 1.'))
if __name__=='__main__':publish()
