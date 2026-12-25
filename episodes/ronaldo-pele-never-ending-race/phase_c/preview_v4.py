from pathlib import Path
import sys,shutil,subprocess as sp
C=Path(__file__).resolve().parent
V=C/'v4'
E=C.parent
R=E.parents[1]
sys.path.insert(0,str(R/'scripts'))
from production import compose,render,save,read,digest
from direct_preview import collect
from direction import solve,audit_refinement
p=read(V/'picture.json')
assets=read(V/'bindings.json')
parts=read(V/'parts.json')
frames,report=solve(p)
report['editorial_review']=audit_refinement(p,frames,assets,R,read(E/'audio/audio_plan.json')['cues'])
if 'register' in sys.argv:
    for file in ['picture.json','bindings.json','parts.json','pilot/shot.mp4','sample/test.mp4']:
        target=C/file
        if not (C/'v3'/file).exists():
            (C/'v3'/file).parent.mkdir(exist_ok=True)
            shutil.copy2(target,C/'v3'/file)
        shutil.copy2(V/file,target)
    spec=read(C/'v3/collection.json')
    spec['contact_review']='C.1 opening pilot and 74 key samples. See phase_c/v4/pilot_grid.jpg, proof2.jpg and preflight.json. Corrected release and contact keys. See qa_report.md for full-cut sample and audio review limits.'
    spec['rights_review']='V3 user-authorized sounds retained in V4. Uploaded originals and V3 cast unchanged. See AUDIO_LICENSES.md and fact_check.md.'
    for file in ('fact_check.md','phase_c/v4/preflight.json','phase_c/pilot/shot.mp4','phase_c/sample/test.mp4'):
        spec['reviewed'][(E/file).relative_to(R).as_posix()]=''
    for key in spec['reviewed']:spec['reviewed'][key]=digest(R/key)
    save(E/'collection.json',spec)
for key in ('picture','bindings','parts'):
    assert digest(C/(key+'.json'))==digest(V/(key+'.json'))
result=collect(E)
assert result['ready'] and not result['dry_run']
save(V/'receipt.json',result)
print(result,flush=True)
if 'render' in sys.argv:
    out=V/'corrected.mp4'
    assert not out.exists()
    project=compose(p,V,assets,parts,'',0,1200)
    render(project,V/'refined.mp4',False)
    sp.check_call(['ffmpeg','-n','-v','error','-i',V/'refined.mp4','-i',E/'audio/final_mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out])

