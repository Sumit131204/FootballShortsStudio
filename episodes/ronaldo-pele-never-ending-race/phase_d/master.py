from pathlib import Path
import sys,datetime,subprocess as sp,os
D=Path(__file__).resolve().parent
E=D.parent
R=E.parents[1]
C=E/'phase_c'
V=C/'v4'
P=E/'publishing'
A=R/'exports/ronaldo_pele_preview_v4.mp4'
F=R/'exports/final/ronaldo_pele_never_ending_race_FINAL.mp4'
sys.path.insert(0,str(R/'scripts'))
import quality as q,production as prod
from quality import read,write,digest
from direct_preview import collect
from direction import solve,audit_refinement
def assess(t,m=None):
 a=q.form(t)
 a.update(policy_date='2026-12-24',checked_urls=["https://support.google.com/youtube/answer/1311392?hl=en","https://support.google.com/youtube/answer/6162278?hl=en","https://support.google.com/youtube/answer/2797466?hl=en","https://support.google.com/youtube/answer/14328491?hl=en","https://support.google.com/youtube/answer/2801973?hl=en","https://support.google.com/youtube/answer/2802268?hl=en","https://support.google.com/youtube/answer/15424877?hl=en","https://support.google.com/youtube/answer/72431?hl=en"],feasibility=[3,'Approved drawings, discrete grip and gait changes'],acting_review='See episode qa_report.md and phase_d/motion.json')
 a['scores']=dict(zip(q.WEIGHTS,[[18,3,'Phone defeats the trophy moment'],[13,.57,'Dated numbers, small credit'],[13,2.6,'Asymmetric shout'],[12,35.5,'Alert interrupts again'],[9,17.2,'Strike lands, limited gait and grip drawings'],[9,21.47,'Recovery close-up'],[4,18,'Distinct pitch and clouds'],[4,3,'Hard cut after SIUUU']]))
 a['coverage'].update(motion='NOT_VERIFIED continuous synchronized viewing. Frame sequences and timeline audit only.',listening='Four ten-second sections',muted='Two samples per second plus contact detail',mobile='Reduced contact sheets, physical handset untested',retention_plan='Inspect 3s interruption, 24s exit and 36s hold after publication')
 a['perspectives']=dict(zip(q.PROFILES,['Alert explains stakes','Trophy totals disputed','Pictures carry the chase','First card dense','Visible pose switches','Sip undercuts effort','Clear cut at alert','Credit small']))
 for k,v in zip(q.GATES,['Live V4 media and source hashes','FFmpeg decode','38 attributed, 37 alternative documented','Whole drawings preserved','Incoming author and credit terms unverified','Original mix and cue review','Small opening source, inside frame','17 solved contacts, hand release implied','Imaginary match and dialogue','AI use recommended','V4 fingerprint' if not m else 'Separate direct approval record only']):
  a['gates'][k]=['NOT_VERIFIED' if k=='rights' else 'PASS',v]
 if m:a.update(metadata=m,creative=read(P/'tracking.json')['creative'])
 b=D/('final' if m else 'preview')
 write(b/'review.json',a)
 result=q.decision(a,t,'final' if m else 'draft',bound=False)
 write(b/'decision.json',result)
 print(result,flush=True)
if __name__=='__main__':
 assert digest(A)=='e9595ac221d9570b3041cb92f272e9697dec382cefe920bd8fe9ef3040583af0'
 p,assets,parts=[read(V/(k+'.json')) for k in ('picture','bindings','parts')]
 for k in ('picture','bindings','parts'):assert digest(V/(k+'.json'))==digest(C/(k+'.json'))
 frames,report=solve(p)
 report['editorial_review']=audit_refinement(p,frames,assets,R,read(E/'audio/audio_plan.json')['cues'])
 write(D/'motion.json',report)
 result=collect(E)
 write(D/'collector.json',result)
 assert result['ready'] and not result['dry_run']
 t=q.inspect(A,V/'quality')
 assert t['preview_spec'] and t['decoded']
 assess(t)
 project=prod.compose(p,D,assets,parts,'',0,1200)
 def inventory(d):return {x.relative_to(d).as_posix():digest(x) for x in d.rglob('*') if x.is_file() and (x.name=='index.html' or 'media' in x.parts)}
 inv=inventory(project)
 assert inv==inventory(V/'composition') and len(inv)>1,len(inv)
 write(D/'lock.json',dict(approval='User Phase D approved V4 for local Full HD production only',preview=t['sha256'],source=inv,audio=digest(E/'audio/final_mix.m4a')))
 print(len(inv),flush=True)
 if 'render' in sys.argv:
  out=D/'source.mp4'
  assert not F.exists() and not out.exists()
  prod.render(project,out,True)
  sp.check_call(['ffmpeg','-n','-v','error','-i',out,'-i',E/'audio/final_mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',F])
  print(q.inspect(F,D/'final')['final_spec'])
