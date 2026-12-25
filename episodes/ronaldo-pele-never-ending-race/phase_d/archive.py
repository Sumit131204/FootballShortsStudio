from master import *
import zipfile
dest=R/'backups/ronaldo_pele_phase_d_approved_v4.zip'
dest.parent.mkdir(exist_ok=True)
files={F,*A.parent.glob('ronaldo_pele_preview_v*.mp4'),*R.glob('tools/hyperframes/package*.json'),*R.glob('scripts/*.py')}
for folder in [E,R/'assets/audio/incoming/ronaldo_pele',R/'assets/sound-effects/ronaldo_pele',*(R/'assets/characters'/k for k in ['ronaldo_race_2026','pele_race_1970','angel_race_01'])]:
 files.update(i for i in folder.rglob('*') if i.is_file() and not any(k.startswith('.') or k=='__pycache__' for k in i.parts) and i.suffix not in ['.dat','.bak'])
files.update(R/f for f in read(E/'phase_b/candidates.json')['files'])
files.update(R/x['source'] for x in read(C/'mix_sources.json').values() if x.get('source'))
files.update(R/k for k in ['episodes/after-you-001/LICENSES.md','docs/AGENT_HANDOFF.md','docs/PRODUCTION_STATE.md','docs/PRODUCTION_IMPROVEMENTS.md','docs/PHASE_C.md','style-bibles/PHASE_E.md','style-bibles/STYLE_CONFIG.json','style-bibles/CREATIVE_DIRECTION_V2.md'])
assert all(x.is_file() for x in files),[str(x) for x in files if not x.is_file()]
with zipfile.ZipFile(dest,'x',allowZip64=True) as z:
 for i in sorted(files):
  z.write(i,i.relative_to(R).as_posix(),compress_type=8 if i.suffix in ['.wav','.md','.html','.json','.txt','.py'] else 0,compresslevel=1)
 z.writestr('SHA256SUMS',''.join(digest(i)+'  '+i.relative_to(R).as_posix()+'\n' for i in sorted(files)))
with zipfile.ZipFile(dest) as z:assert z.testzip() is None
dest.with_suffix('.zip.sha256').write_text(digest(dest)+'  '+dest.name+'\n')
print(dest,len(files),dest.stat().st_size)
