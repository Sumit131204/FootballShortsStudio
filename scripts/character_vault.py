"""Content-addressed studio character records. No browser credentials or image generation."""
import argparse,hashlib,json,os,re,uuid,time,shutil
from datetime import date,datetime,timezone
from pathlib import Path
from urllib.parse import quote_plus,urlsplit
from PIL import Image
import character_library as lib
import reference_guide as guide

ROOT=lib.ROOT
read,save,norm=lib.read,lib.save,lib.key
APPROVED='V3_APPROVED'
CANDIDATE='V3_CANDIDATE'
LEGACY='LEGACY'
STATUSES={LEGACY,CANDIDATE,APPROVED,'NEEDS_REVISION','DEPRECATED'}
FACIAL={'eyes','eyebrows','nose','mouth'}
KINDS=set('master head expression neck hairstyle body hand leg pose gesture celebration outfit accessory animation motion sound contact_sheet original reference'.split())|FACIAL
DIRS=dict(zip('master head expression neck hairstyle body hand leg pose gesture celebration outfit accessory animation motion sound contact_sheet original reference eyes eyebrows nose mouth'.split(),
              'master head_angles expressions neck_variations hairstyles body hands legs poses gestures celebrations outfits accessories animation_data motion_profiles sound_cues contact_sheets originals source_references eyes eyebrows noses mouths'.split()))
MATCH='view head_angle gaze intensity eyelids mouth eyebrows neck posture hairstyle rig layout transition'.split()
ALIASES={'suspicious':'suspicion','doubtfulsidewaysglance':'suspicion','suspicioussideglance':'suspicion','smiling':'smile','laughing':'laugh','crying':'cry','confused':'confusion','surprised':'surprise'}
TTL=dict(identity=365,appearance=30,kit=30,personality=180,memes=30,gestures=180,celebrations=90,anatomy=365)
def label(s):
    return ALIASES.get(norm(s),norm(s))
def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def token(s):
    need(isinstance(s,str) and re.fullmatch('[a-z0-9_-]{1,80}',s),'invalid identifier')
    return s
def check_source(url):
    u=urlsplit(url)
    return u.scheme=='https' and bool(u.hostname) and not u.username and not u.password
def intact(p,h):
    try:return p.is_file() and digest(p)==h
    except OSError:return False
def verify_file(p,kind,*,candidate_original=False):
    need(p.is_file() and p.stat().st_size,'missing or empty file')
    ext=p.suffix.lower()
    if kind in ('animation','motion'):
        need(ext=='.json','JSON animation required')
        data=read(p)
        if kind=='motion':
            for k in 'keyframes frames fps anchors joints easing anticipation overshoot follow_through delay hold recovery replacements contacts sync scope'.split():
                need(k in data,'missing motion field '+k)
            need(data['scope'] in ('general','signature') and data['fps']==30 and data['frames']>0,'motion scope or clock')
            keys=[k[0] for k in data['keyframes']]
            need(keys and keys==sorted(set(keys)) and keys[0]==0 and keys[-1]<data['frames'],'motion keys')
            need(all(type(data[k]) is int and data[k]>=0 for k in ['delay','hold','recovery','anticipation']),'timing')
            need(data['delay']+data['hold']+data['recovery']<=data['frames'],'motion exceeds duration')
            need(all(0<=s['frame']<data['frames'] for s in data['sync']),'sound marker')
            if data.get('study'):guide.timing(data['study'])
    elif kind=='sound':
        need(ext in ('.wav','.flac','.json'),'sound cue format')
        if ext=='.json':read(p)
    else:
        need(ext in ('.png','.webp','.jpg','.jpeg','.tiff') or kind=='reference' and ext in ('.mp4','.mov','.webm'),'unsupported image')
        if ext in ('.mp4','.mov','.webm'):return
        with Image.open(p) as im:
            im.load()
            if kind not in ('reference','original','contact_sheet'):
                allowed={(0,255)}
                if candidate_original and kind=='master':
                    allowed.add((0,254))
                need(im.format=='PNG' and im.mode=='RGBA' and im.getchannel('A').getextrema() in allowed,'transparent PNG required')
def new_person(name,aliases=(),fictional=False):
    need(norm(name),'empty name')
    return dict(id='ft_'+uuid.uuid4().hex,full_name=name,aliases=list(aliases),fictional=fictional,nationality='',clubs=[],role='',birth_date='',created=stamp(),modified=stamp(),active_master=None,assets=[],history=[],sources=[],episodes=[],research={},studies=[],legacy_research=[],missing=[],design={})
def queries(name,fields,context,chrome=True):
    terms=dict(identity='official profile nationality date of birth position',appearance='dated portrait front profile haircut beard',kit='official squad shirt number kit',anatomy='match photos face smile full body walking three quarter',personality='interview press conference reactions',gestures='gesture match footage',celebrations='celebration interview',memes='supporter discussion meme origin rivalry')
    q=' '.join([name]+[str(context[k]) for k in ('club','nationality','role','period','incident','age') if context.get(k)])
    return [dict(field=k,provider='chrome' if chrome else 'web_search',fallback='web_search',query=q+' '+terms.get(k,k),url='https://www.google.com/search?q='+quote_plus(q+' '+terms.get(k,k))) for k in fields]
def compatible(a,r):
    keys=MATCH+(['club','number','period','costume'] if r['kind'] in ('outfit','accessory') or a.get('baked_outfit') else [])
    return all(norm(str(a.get(k,'')))==norm(str(r[k])) for k in keys if r.get(k) not in (None,''))
def coverage(person,fields,ctx,today=None):
    today=today or date.today()
    missing=[]
    for k in fields:
        rows=person['research'].get(k,[]) if person else []
        def usable(v):
            if v['confidence'] not in ('high','medium') or not v['sources']:return False
            if k in ('kit','appearance') and ctx.get('period') and v.get('period')!=ctx['period']:return False
            if k=='kit' and any(ctx.get(t) and norm(str(v.get(t,'')))!=norm(str(ctx[t])) for t in ('club','number')):return False
            days=(today-date.fromisoformat(v['checked'])).days
            return 0<=days and (days<=TTL.get(k,30) or (v.get('historical') and v.get('period')==ctx.get('period') and bool(ctx.get('period'))))
        if not any(map(usable,rows)):missing.append(k)
    return missing
class Store:
    def __init__(self,root=ROOT):
        self.root=Path(root).resolve()
        self.base=self.root/'assets/characters'
        self.path=self.base/'character_registry.json'
        self.db=read(self.path) if self.path.exists() else dict(schema=2,people=[],events=[],expressions=list(guide.get('expressions/library')['states']))
        self.people=self.db['people']
    def pathof(self,s):
        p=(self.root/s).resolve()
        need(p.is_relative_to(self.root),'external path')
        return p
    def rel(self,p):return p.relative_to(self.root).as_posix()
    def find(self,name,ctx=None):
        ctx=ctx or {}
        hits=[p for p in self.people if norm(name) in map(norm,[p['id'],p['full_name'],*p['aliases']])]
        if len(hits)>1:
            for field in ('nationality','role','birth_date','club'):
                if ctx.get(field):
                    hits=[p for p in hits if norm(ctx[field]) in map(norm,p['clubs'] if field=='club' else [p[field]])]
        if len(hits)!=1:return None
        if norm(name) in ('pedro','joao','danny') and not any(ctx.get(k) for k in ('birth_date','nationality','club')):return None
        p=hits[0]
        if any(ctx.get(k) and p.get(k) and norm(ctx[k])!=norm(p[k]) for k in ('birth_date','nationality')):return None
        return p
    def commit(self,p):
        p['modified']=stamp()
        save(self.path,self.db)
        self.project(p)
    def project(self,p):
        folder=self.base/token(p['id'])
        save(folder/'character_profile.json',{k:v for k,v in p.items() if k!='assets'})
        save(folder/'asset_manifest.json',dict(id=p['id'],active_master=p['active_master'],assets=p['assets'],sources=p['sources']))
        if p['research']:
            out=self.root/'research/characters'/p['id']
            for k,rows in p['research'].items():save(out/(token(k)+'.json'),rows)
            save(out/'sources.json',[s for rows in p['research'].values() for r in rows for s in r['sources']])
            lib.atomic(out/'research_summary.md','# '+p['full_name']+'\n\n'+'\n\n'.join('## '+k+' · '+rows[-1]['checked']+'\n\n'+str(rows[-1]['finding']) for k,rows in p['research'].items()))
    def record(self,d):
        name=d['name']
        p=self.find(d.get('person_id',name),d)
        if not p:
            same=[x for x in self.people if norm(name) in map(norm,[x['full_name'],*x['aliases']])]
            need(not same or d.get('distinct_identity_evidence') and d.get('birth_date'),'ambiguous identity')
            need(not d.get('person_id'),'unknown person ID')
            p=new_person(name,d.get('aliases',[]),d.get('fictional',False))
            if not p['fictional']:
                need(d.get('research',{}).get('identity'),'verify identity before registering a new person')
                phase=guide.character(name)
                p['studies']=phase['studies']
                p['meme_ids']=[x['id'] for x in phase['documented']]
            self.people.append(p)
        if 'design' in d:
            changes=dict(d['design'])
            if 'individuality' in changes:
                periods=changes.pop('individuality')
                need(isinstance(periods,dict),'individuality needs period keys')
                memory=p['design'].setdefault('individuality',{})
                for period,revision in periods.items():
                    need(isinstance(period,str) and period.strip() and isinstance(revision,dict) and revision,'period and design notes required')
                    history=memory.setdefault(period,[])
                    if not history or history[-1]!=revision:history.append(revision)
            p['design'].update(changes)
        for k in ('nationality','role','birth_date','missing'):
            if k in d:p[k]=d[k]
        for k in ('clubs','aliases'):
            p[k]=sorted(set(p[k]+d.get(k,[])))
        for field,r in d.get('research',{}).items():
            need(field in TTL and r.get('finding') and r.get('sources') and r.get('confidence') in ('high','medium','low'),'incomplete research')
            need(date.fromisoformat(r['checked'])<=date.today(),'future research')
            need(all(check_source(s['url']) and s.get('published') and s.get('context') for s in r['sources']),'invalid source')
            records=p['research'].setdefault(field,[])
            if r not in records:records.append(r)
        self.commit(p)
        return p['id']
    def supplied(self,p,ctx):
        for r in p['sources']:
            if r.get('user_supplied') is not True or r.get('authorization')!='animation' or not r.get('provenance'):continue
            if r.get('period')!='any' and r.get('period')!=ctx.get('period'):continue
            if intact(self.pathof(r['path']),r['sha256']):return r
    def ingest(self,d):
        p=self.find(d['name'],d)
        need(p,'unknown or ambiguous identity')
        kind=d['kind'];need(kind in KINDS,'unknown type')
        version=token(d['version'])
        src=self.pathof(d['path'])
        need(any(src.is_relative_to(self.root/k) for k in ('assets','episodes','references')),'use a studio input')
        need(not src.is_relative_to(self.root/'references/creative-v3') or kind=='reference','study only')
        verify_file(src,kind,candidate_original=d.get('candidate_original') is True)
        if kind=='motion':
            d=dict(d,scope=read(src)['scope'])
            if d['scope']=='general':need(d.get('rig'),'general motion needs compatible rig ID')
        h=digest(src)
        if kind!='reference':
            historical=self.base/'asset_manifest.json'
            if historical.exists():
                need(h not in read(historical).get('legacy_art_sha256',{}).values(),'protected archive')
            need(not any(a['sha256']==h and (a['status']==LEGACY or q['id']!=p['id']) for q in self.people for a in q['assets']),'legacy or different identity')
            need(not any(a['sha256']==h for q in self.people for a in q['sources']),'source is not production art')
        if kind=='reference':
            need(d.get('user_supplied') is True and d.get('provenance') and d.get('period') and d.get('authorization') in ('animation','study'),'source evidence')
            for r in p['sources']:
                if r['sha256']==h and r.get('period')==d.get('period') and r.get('authorization')==d['authorization'] and intact(self.pathof(r['path']),h):return r['path']
        else:
            need(all(d.get(k) for k in ['label','author','license','provenance']),'record label and rights')
            if kind in FACIAL:need(d.get('layout') and d.get('cleared_socket')==kind,'a compatible empty socket is required')
            if kind=='master' and d.get('face_mode')=='complete':need(not d.get('empty_sockets'),'complete face has no open sockets')
            if kind in ('expression','head','master'):need(d.get('face_mode') in ('complete','modular','none'),'declare face mode')
            if kind=='expression':need(all(k in d for k in MATCH[:9]+['transition']),'incomplete expression metadata')
            for a in p['assets']:
                if a['sha256']==h:
                    need(a['status']!=LEGACY,'historical art needs new visual assessment')
                    if a['kind']==kind and a['version']==version and a['label']==d['label'] and intact(self.pathof(a['path']),h):return a['id']
        target=self.base/p['id']/'versions'/version/DIRS[kind]/(h+src.suffix.lower())
        for person in self.people:
            for a in person['assets']+person['sources']:
                if a['sha256']==h and intact(self.pathof(a['path']),h) and (kind=='reference')==(a in person['sources']):
                    target=self.pathof(a['path'])
        if not target.exists():
            target.parent.mkdir(parents=True,exist_ok=True)
            tmp=target.with_suffix('.partial')
            shutil.copyfile(src,tmp)
            need(digest(tmp)==h,'copy mismatch')
            tmp.rename(target)
        need(intact(target,h),'preserve damaged file for recovery')
        item=dict(d,path=self.rel(target),sha256=h,created=stamp(),id=uuid.uuid4().hex,status=CANDIDATE)
        if kind=='reference':p['sources'].append(item)
        else:
            p['assets'].append(item)
            if kind=='expression' and d['label'] not in self.db['expressions']:
                self.db['expressions'].append(d['label'])
        self.commit(p)
        return item['id']
    def review(self,d):
        p=self.find(d['name']);need(p,'identity')
        a=next((a for a in p['assets'] if a['id']==d['id']),None)
        need(a and a['status']!=LEGACY and d['status'] in STATUSES-{LEGACY},'immutable or missing version')
        need(d.get('reviewer') and d.get('evidence') and d.get('sha256')==a['sha256'] and intact(self.pathof(a['path']),a['sha256']),'review evidence and matching bytes required')
        if d['status']==APPROVED:
            need(a['kind'] not in ('original','contact_sheet'),'study material cannot become an active drawing')
            need(d.get('visual_review') is True and d.get('rights_checked') is True,'human inspection and rights required')
            if a['kind']=='master':
                verify_file(self.pathof(a['path']),'master')
                need(not any(b['kind']=='master' and b['version']==a['version'] and b['id']!=a['id'] and b['status']==APPROVED for b in p['assets']),'use another version')
                p['active_master']=a['id']
        elif p['active_master']==a['id']:p['active_master']=None
        p['history'].append(dict(d,previous=a['status'],at=stamp()))
        a['status']=d['status']
        self.commit(p)
        return a['status']
    def decide(self,r):
        p=self.find(r['name'],r)
        kind=r['kind'];need(kind in KINDS,'asset type')
        raw=r.get('label','front')
        fields=list(r.get('fields',['identity'] if p and p['active_master'] else ['identity','appearance','anatomy']))
        if not p and 'fields' not in r:fields.extend(['personality','gestures','celebrations','memes'])
        if 'identity' not in fields:fields.insert(0,'identity')
        if kind in ('outfit','accessory') and (r.get('club') or r.get('number')) and 'kit' not in fields:fields.append('kit')
        if (kind=='hairstyle' or r.get('hairstyle')) and 'appearance' not in fields:fields.append('appearance')
        missing=[] if p and p['fictional'] else coverage(p,fields,r)
        if not p:missing=list(dict.fromkeys(['identity']+fields))
        src=self.supplied(p,r) if p and r.get('animation',True) and not p['fictional'] else None
        status=dict(request=r,person_id=p and p['id'],source=src and src['path'],cache_hit=bool(p and not missing and fields and not p['fictional']),research=queries(p['full_name'] if p else r['name'],missing,r,r.get('chrome',True)),studies=p['studies'] if p else [],cached=p['legacy_research'] if p else [])
        def out(action,reason,a=None):
            return dict(status,action=action,reason=reason,path=a and a['path'],asset_id=a and a['id'])
        if p:status['meme_ids']=p.get('meme_ids',[])
        if not p:
            status['studies']=guide.character(r['name'])['studies']
            return out('RESEARCH_REQUIRED','unknown or ambiguous name, confirm full identity and context')
        if missing:return out('RESEARCH_REQUIRED','refresh '+', '.join(missing))
        if not p['fictional'] and r.get('animation',True) and not src:return out('SOURCE_REFERENCE_REQUIRED','no intact user source for this use and period')
        master=next((a for a in p['assets'] if a['id']==p['active_master'] and a['status']==APPROVED),None)
        if not master:
            pending=next((a for a in p['assets'] if a['kind']=='master' and a['status'] in (CANDIDATE,'NEEDS_REVISION')),None)
            if pending:return out('VISUAL_REVIEW_REQUIRED','pending master',pending)
            if any(a['kind']=='master' and a['status']==APPROVED for a in p['assets']):
                return out('VISUAL_REVIEW_REQUIRED','choose an existing approved master')
            return out('CREATE_NEW_CHARACTER','no active V3 design, preserve existing identity')
        if not intact(self.pathof(master['path']),master['sha256']):return out('VISUAL_REVIEW_REQUIRED','missing or corrupt master',master)
        if r.get('version',master['version'])!=master['version']:return out('VISUAL_REVIEW_REQUIRED','requested version is not active')
        if kind in FACIAL and (master.get('face_mode')!='modular' or not r.get('layout') or r['layout']!=master.get('layout') or kind not in master.get('empty_sockets',[])):
            return out('VISUAL_REVIEW_REQUIRED','socket occupied or incompatible, use replacement head')
        if kind in FACIAL and (r.get('occupied') or r.get('base_face')=='complete'):
            return out('VISUAL_REVIEW_REQUIRED','duplicate facial feature')
        choices=[a for a in p['assets'] if a['version']==master['version'] and a['kind']==kind and a['status'] not in (LEGACY,'DEPRECATED')]
        if kind=='master':choices=[master]
        related=[]
        for a in sorted(choices,key=lambda x:(x['status']!=APPROVED,norm(x['label'])!=norm(raw))):
            if kind!='master' and label(a['label'])!=label(raw):continue
            if not compatible(a,r):
                related.append(a);continue
            if not intact(self.pathof(a['path']),a['sha256']):return out('VISUAL_REVIEW_REQUIRED','missing or corrupt asset',a)
            if a['status']!=APPROVED:return out('VISUAL_REVIEW_REQUIRED','pending visual approval',a)
            if norm(raw)!=norm(a['label']) and kind=='expression' and not r.get('equivalence_review'):
                return out('VISUAL_REVIEW_REQUIRED','inspect equivalent expression against target and lids',a)
            return out('REUSE_EXISTING','approved and compatible',a)
        if kind in ('outfit','accessory','hairstyle'):
            for a in choices:
                if a['status']==APPROVED and a.get('editable') and intact(self.pathof(a['path']),a['sha256']) and (not r.get('rig') or r['rig']==a.get('rig')):
                    return out('ADAPT_EXISTING','new separately reviewed variant required',a)
        if kind=='motion' and r.get('rig'):
            for owner in self.people:
                for a in owner['assets']:
                    if a['kind']=='motion' and a.get('scope')=='general' and a['status']==APPROVED and label(a['label'])==label(raw) and a.get('rig')==r['rig'] and intact(self.pathof(a['path']),a['sha256']):
                        return out('ADAPT_EXISTING','retarget general motion and review contacts for this actor',a)
        if related and kind=='master':return out('VISUAL_REVIEW_REQUIRED','master view or baked outfit differs',master)
        return out('GENERATE_MISSING_VARIANT','no compatible drawing or motion for requested state')
    def plan(self,requests,episode=None):
        start=time.monotonic()
        rows=[self.decide(r) for r in requests]
        unique={}
        occupied=set()
        designs={}
        for row in rows:
            r=row['request']
            if r['kind']=='master' or row['action']=='CREATE_NEW_CHARACTER':
                person=self.find(r['name'],r)
                name=person['full_name'] if person else r['name']
                period=r.get('period')
                scope=(row['person_id'],name,period)
                if scope not in designs:
                    design=guide.character(name)['player_design']
                    if person and period:
                        saved=person['design'].get('individuality',{}).get(str(period))
                        if saved:design['period_notes']=saved
                    designs[scope]=design
                row['player_design']=designs[scope]
            if r['kind'] in FACIAL and row['action']=='REUSE_EXISTING':
                socket=(row['person_id'],r.get('scene'),r.get('frame'),r['kind'])
                if socket in occupied:
                    row.update(action='VISUAL_REVIEW_REQUIRED',reason='duplicate facial socket on same exposure')
                occupied.add(socket)
            if row['action'] in ('GENERATE_MISSING_VARIANT','CREATE_NEW_CHARACTER'):
                r=row['request']
                key=(row['person_id'],'master' if row['action']=='CREATE_NEW_CHARACTER' else json.dumps({k:v for k,v in r.items() if k not in ('name','scene','job','frame')},sort_keys=True))
                item=dict(r) if row['action']!='CREATE_NEW_CHARACTER' else dict(name=r['name'],kind='master',period=r.get('period'))
                if 'player_design' in row:
                    item['player_design']=row['player_design']
                unique.setdefault(key,item)
        events=[e for e in self.db['events'] if episode and e['episode']==episode]
        hits=sum(x['action']=='REUSE_EXISTING' for x in rows)
        total=len(rows)
        queue={q['query']:q for row in rows for q in row['research']}
        counts={k:sum(r['action']==k for r in rows) for k in {r['action'] for r in rows}}
        calls=[e for e in events if e['event'] in ('generated','failed')]
        return dict(episode=episode,rows=rows,counts=counts,generation_requests=list(unique.values()),research_requests=list(queue.values()),
            metrics=dict(total=total,reusable=hits,reused=sum(e['event']=='reused' for e in events),adapted=sum(e['event']=='adapted' for e in events),
            generated=sum(e['event']=='generated' for e in events),missing=total-hits,cache_hits=len({r['person_id'] for r in rows if r['cache_hit']}),
            new_research_requests=len(queue),duplicate_generation_prevented=hits+counts.get('CREATE_NEW_CHARACTER',0)+counts.get('GENERATE_MISSING_VARIANT',0)-len(unique),
            failed_attempts=sum(e['event']=='failed' for e in events),reuse_percent=round(100*hits/total,2) if total else None,
            planning_seconds=round(time.monotonic()-start,6),stage_seconds=sum(e['seconds'] for e in events if 'seconds' in e) if any('seconds' in e for e in events) else None,
            generation_calls=len(calls) if calls else None,credits=sum(e['credits'] for e in calls) if calls and all('credits' in e for e in calls) else None))
    def event(self,d):
        need(d['event'] in ('generated','failed','adapted','reused') and d['episode'] and d['event_id'],'event evidence')
        if any(e['event_id']==d['event_id'] for e in self.db['events']):return
        p=self.find(d['name']);need(p,'unknown name')
        if d['event']!='failed':
            need(any(a['id']==d['asset_id'] for a in p['assets']),'register first')
            if d['episode'] not in p['episodes']:p['episodes'].append(d['episode'])
        self.db['events'].append(dict(d,at=stamp()))
        self.commit(p)
    def audit(self):
        errors=[]
        seen=set()
        for p in self.people:
            need(p['id'] not in seen,'duplicate identity')
            seen.add(p['id'])
            for a in p['assets']+p['sources']:
                if not intact(self.pathof(a['path']),a['sha256']):errors.append(a['path'])
            if p['active_master']:need(any(a['id']==p['active_master'] and a['status']==APPROVED and a['kind']=='master' for a in p['assets']),'invalid active master')
        return dict(people=len(seen),assets=sum(len(p['assets']) for p in self.people),sources=sum(len(p['sources']) for p in self.people),errors=errors)
    def publish(self):
        lines=['# Character registry','','[Open the offline browser](../../tools/character-library/index.html) · [Permanent records](character_registry.json) · [Historical dependencies](asset_manifest.json)','',
               'Earlier approvals retain their original scope. Only a reviewed active V3 master may enter new work. Run scripts/character_vault.py dashboard after external file changes.','','|Identity|Permanent ID|Assets|Active V3 master|','|---|---|---|---|']
        for p in self.people:
            self.project(p)
            lines.append(f"|[{p['full_name']}]({p['id']}/character_profile.json)|{p['id']}|{len(p['assets'])}|{p['active_master'] or 'None'}|")
        lib.atomic(self.base/'CHARACTER_REGISTRY.md','\n'.join(lines)+'\n')
        outstanding={}
        for file in (self.root/'episodes').glob('*/character_reuse.json'):
            for row in read(file).get('rows',[]):
                if row['action']!='REUSE_EXISTING' and row['person_id']:
                    r=row['request']
                    item=' · '.join([file.parent.name,r['kind'],r.get('label',''),row['action']])
                    group=outstanding.setdefault(row['person_id'],[])
                    if item not in group:group.append(item)
        data=dict(self.db,health=self.audit(),outstanding=outstanding)
        lib.atomic(self.root/'tools/character-library/registry.js','window.LIBRARY='+json.dumps(data,ensure_ascii=True).replace('<','\\u003c')+';\n')
        return data['health']

def schedule(actors):
    result={}
    for a in actors:
        need(a['id'] not in result and all(type(a[k])==int and a[k]>=0 for k in ('event','delay','transition','hold','recovery')),'actor timing')
        start=a['event']+a['delay']
        hold=start+a['transition']
        result[a['id']]=dict(reaction=start,hold=hold,recovery=hold+a['hold'],end=hold+a['hold']+a['recovery'],comparison=guide.timing(a['study'])['windows'])
    return result

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('cmd',choices=['lookup','plan','research','record','ingest','review','event','dashboard','audit','schedule'])
    cli.add_argument('arg',nargs='?')
    cli.add_argument('--period',default='')
    cli.add_argument('--web',action='store_true')
    cli.add_argument('--still',action='store_true',help='research only: assess a standalone illustration, not animation')
    cli.add_argument('--fields',default='identity,appearance,anatomy,personality,memes')
    cli.add_argument('--club',default='')
    args=cli.parse_args()
    if args.still and args.cmd!='research':
        cli.error('--still applies only to research')
    store=Store()
    cmd=args.cmd
    if cmd=='lookup':result=store.find(args.arg)
    elif cmd=='research':
        r=dict(name=args.arg,kind='master',fields=args.fields.split(','),period=args.period,club=args.club,chrome=not args.web,animation=not args.still)
        result=store.decide(r)
        result['phase1']=guide.character(args.arg)
    elif cmd in ('dashboard','audit'):result=store.publish() if cmd=='dashboard' else store.audit()
    else:
        d=read(store.pathof(args.arg))
        if cmd=='plan':result=store.plan(d['requests'],d.get('episode'))
        elif cmd=='schedule':result=schedule(d)
        else:
            result=getattr(store,cmd)(d)
            store.publish()
    print(json.dumps(result,indent=2,ensure_ascii=True))
    if cmd=='audit' and result['errors']:raise SystemExit(2)
if __name__=='__main__':main()
