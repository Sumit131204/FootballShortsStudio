from pathlib import Path
import sys,json,hashlib,wave
sys.path.insert(0,'scripts')
import story_assets as sa
from PIL import Image
D=Path('episodes/united-christmas-hotel-2026')
R=D/'renders/direction'
R.mkdir(exist_ok=True,parents=True)
def read(f):return sa.read(D/f)
def dump(f,v):(D/f).write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf8')
def verify():
 report={'ready':False,'scope':'Direct DOCX private Step 5 only','final_authorized':False}
 dump('asset_readiness.json',report)
 phase=sa.verify_handoff(D)
 assert phase['frames']==1140 and phase['shots']==8
 sel=read('selection.json')
 assert sel['sha256']==sa.digest(D/'submitted.docx') and sel['choice']==1 and sel['batch']==read('collection.json')['batch']
 ledger=list(map(json.loads,(D/'shorts-progress.jsonl').read_text().splitlines()))
 checks={}
 def check(path,h):
  assert sa.digest(Path(path))==h,path
  checks[str(path)]=h
 for step in range(1,5):
  sub,app,done=[e for e in ledger if e['step']==step][-3:]
  assert [e['state'] for e in (sub,app,done)]==['submitted','approved','complete'] and app['files']==sub['files'] and app['files'].items()<=done['files'].items()
  for p,h in done['files'].items():check(p,h)
 sources=read('cast/sources.json')
 assert len({v['name'] for v in sources})==8
 for v in sources:
  check(v['path'],v['sha256'])
  assert D.name in v['license']
 poses=read('cast/poses.json')
 files={}
 for v in poses:
  check(v['library'],v['sha256']);check(v['path'],v['sha256'])
  assert v['episode']==D.name and (v['name']=='Santa Claus' or v['name'] in [x['name'] for x in sources])
  with Image.open(v['library']) as im:assert im.getchannel('A').getextrema()==(0,255)
  files[Path(v['path']).stem]=v['library']
 chart=read('cast/emotion-chart.json')['beats']
 assert len(chart)==27 and all(files[Path(p['path']).stem] for b in chart for p in b['poses'])
 art=read('visuals-v1/layout.json')['assets']
 for k,v in art.items():
  check(v['path'],v['sha256'])
  with Image.open(v['path']) as im:assert list(im.size)==read('visuals-v1/inventory.json')['technical'][k]['size'];im.verify()
 cues=read('audio_cue_sheet.json')['cues']
 for a,c in zip(read('audio/sources.json'),cues,strict=True):
  assert a['id']==c['id'] and a['scope'].lower().startswith('private') and not c['missing']
  check(a['source'],a['source_hash']);check(c['path'],a['sha256'])
 mix=D/'audio/master_mix.wav'
 check(mix,read('audio/verification.json')['master_sha256'])
 with wave.open(str(mix)) as w:assert w.getnframes()*30==1140*w.getframerate()
 assert len(cues)==58 and len(art)==72 and len(files)==33
 report.update(ready=True,selection=sel['sha256'],shots=8,frames=1140,poses=len(files),visuals=len(art),cues=len(cues),resolution=[720,1280],renderer='Local raster compositor',hyperframes_receipt=False)
 dump('asset_manifest.json',dict(receipt=report,bindings=files,visuals=art,sources=sources,rights=read('visuals-v1/inventory.json')['rights'],audio=read('audio/sources.json'),verified=checks))
 dump('asset_readiness.json',report)
 return files,art
if __name__=='__main__':verify();print(read('asset_readiness.json'))
