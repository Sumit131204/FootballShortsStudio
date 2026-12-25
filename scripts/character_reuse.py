"""Bridge shot clocks and collection jobs to the permanent library."""
from character_vault import Store,APPROVED,KINDS,need,compatible,intact,save,norm,label
def requests(plan):
    for scene in plan['scenes']:
        for actor in scene['characters']:
            common={k:actor[k] for k in ['name','period','club','nationality','version','hairstyle','role','animation'] if k in actor}
            common.update(scene=scene['scene_id'])
            if actor.get('view_angle'):common['view']=actor['view_angle']
            if actor.get('team') and 'club' not in common:common['club']=actor['team']
            if actor.get('eye_gaze'):common['gaze']=actor['eye_gaze']
            yield {k:v for k,v in dict(common,kind='master',label='front').items() if k not in ('view','gaze')}
            for field,kind in [('expression_sequence','expression'),('action_sequence','pose')]:
                for frame,state in actor[field]:
                    yield {**common,'frame':frame,'kind':kind,'label':state,**actor.get('asset_traits',{}).get(state,{})}
            for r in actor.get('library_requests',[]):yield {**common,**r}
def approved(store):
    out={}
    for p in store.people:
        m=next((a for a in p['assets'] if a['id']==p['active_master'] and a['status']==APPROVED),None)
        if not m or not intact(store.pathof(m['path']),m['sha256']):continue
        for a in p['assets']:
            if a['version']==m['version'] and a['status']==APPROVED and intact(store.pathof(a['path']),a['sha256']):
                out[a['path']]=(dict(a,source=a.get('provenance'),person=p['id']),a)
    return out
def preflight(store,plan,jobs,episode,slug):
    reqs=[]
    owners={}
    for r in requests(plan):
        name=r['name']
        actor=next(a for s in plan['scenes'] if s['scene_id']==r['scene'] for a in s['characters'] if a['name']==name)
        aid=slug(name)
        uid=aid if r['kind']=='master' else actor.get('bindings',{}).get(r['label'],aid+'_'+slug(r['label']))
        reqs.append(dict(r,job=uid,animation=True))
        owners[name]=actor
    for uid,j in jobs.items():
        if j.get('character') and j['category'] in KINDS-{'reference'} and not any(r['job']==uid for r in reqs):
            actor=owners.get(j['character'],{})
            reqs.append(dict(name=j['character'],kind=j['category'],period=actor.get('period'),label=j.get('label',uid),job=uid))
    report=store.plan(reqs,episode)
    blocking={}
    for row in report['rows']:
        r=row['request'];uid=r['job'];name=r['name']
        person=store.find(name,r)
        if person and person['fictional']!=bool(owners.get(name,{}).get('fictional')):
            blocking[uid]='Character classification disagrees with permanent identity'
        if person and not person['fictional']:
            source=jobs.get(slug(name)+'_source')
            if source and row['source']:
                source['path']=row['source']
                source['library_source']=True
            if not row['source']:blocking[slug(name)+'_source']='Verify existing provenance or obtain supplied source'
        if row['action']=='REUSE_EXISTING':
            if uid not in jobs or jobs[uid]['path']!=row['path']:
                blocking[uid]='Bind existing approved file in shot and collection plans: '+row['path']
        else:blocking[uid]=row['action']+' · '+row['reason']
    for uid in blocking:
        if any(x['request']['job']==uid and x['action']=='REUSE_EXISTING' for x in report['rows']):
            blocking[uid]='Conflicting or unbound shot requirements. '+blocking[uid]
    report['blocking']=blocking
    return report
def apply_queue(queue,report):
    for job in queue:
        if job['id'] not in report['blocking']:continue
        reason=report['blocking'][job['id']]
        job['reason']=reason
        if reason.startswith('RESEARCH_REQUIRED'):job['route']='RESEARCH'
        elif reason.startswith('ADAPT_EXISTING'):job['route']='MODIFY'
        elif reason.startswith(('CREATE_NEW_CHARACTER','GENERATE_MISSING_VARIANT')):
            job['route']='GENERATE' if any(r.get('job')==job['id'] or r['name']==job['character'] and r['kind']==job['category']=='master' for r in report['generation_requests']) else 'BLOCKED'
        else:job['route']='BLOCKED'

