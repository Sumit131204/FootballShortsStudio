import sys,subprocess as sp,json,hashlib
from pathlib import Path
C=Path(__file__).resolve().parent
E=C.parent
R=E.parents[1]
sys.path.insert(0,str(R/'scripts'))
from story_assets import read,save,digest
from direct_preview import collect
from production import render,compose
if 'reviewed' in sys.argv:
    files=['story.md','retention_audit.md','storyboard.json','asset_plan.json','emotional_acting_plan.json','phase_b/candidates.json','phase_b/anchors.json','phase_c/picture.json','phase_c/parts.json','phase_c/bindings.json','phase_c/pilot/shot.mp4','phase_c/sample/test.mp4','phase_c/mix_sources.json','audio/audio_plan.json','audio/final_mix.m4a','phase_c/validation.json']
    save(E/'collection.json',dict(selection=read(E/'handoff.json')['selection'],scope='private preview',resolution=[540,960],reviewer='Codex single-agent visual and audio inspection',
          upload_name='ronaldo-pele-asset.zip',upload_sha256='ad8fbd1bb2a12c8d7dce1a3ea8388209082c901669713e5e11b73e52df2eafbb',
          reviewed={(E/f).relative_to(R).as_posix():digest(E/f) for f in files},
          contact_review='Opening 0-6 pilot, isolated contact frames in phase_c/sample/times.json and corrections.jpg. Painted trophy grips, F516 drive, F562 redirect, F680 heel, F750/763 releases and F984 contact. V2 inspected in v2_test.jpg. Offset diving and kneeling keeper to clear face and ball. Full playback pending.',
          rights_review='Supplied originals match Phase B sheet hashes. Private parody only. See phase_b/README.md and AUDIO_LICENSES.md. No incoming MP3s or photo pixels. No public-use approval.'))
result=collect(E)
print(result,flush=True)
if 'render' in sys.argv:
    version=sys.argv[-1]
    assert version in ('v1','v2')
    out=R/'exports'/('ronaldo_pele_preview_'+version+'.mp4')
    if out.exists(): raise FileExistsError(out)
    d=C/version
    d.mkdir(exist_ok=True)
    plan=read(C/'picture.json')
    project=compose(plan,d,read(C/'bindings.json'),read(C/'parts.json'),'',0,1200)
    save(d/'receipt.json',result)
    render(project,d/'video.mp4',False)
    sp.check_call(['ffmpeg','-v','error','-n','-i',d/'video.mp4','-i',E/'audio/final_mix.m4a','-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',out])

