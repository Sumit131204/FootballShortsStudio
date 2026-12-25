from pathlib import Path
import json,wave,hashlib,re
import numpy as np
P=Path("assets/sound-effects/cartoon-reactions")
A=Path("assets/audio-source/cartoon")
L=Path("episodes/both-feet-on-the-floor/audio/laughter")
M=Path("assets/music/cartoon-reactions")
M.mkdir(exist_ok=True,parents=True)
cat=json.loads((P/'categories.json').read_text(encoding='utf-8-sig'))
S=48000
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with wave.open(str(p)) as w:
  raw=w.readframes(w.getnframes())
  if w.getsampwidth()==3:
   b=np.frombuffer(raw,np.uint8).reshape(-1,3)
   v=np.pad(b,((0,0),(1,0))).view('<i4').reshape(-1,w.getnchannels()).mean(1)/2147483648
  else:v=np.frombuffer(raw,'<i2').reshape(-1,w.getnchannels()).mean(1)/32768
  return np.interp(np.arange(0,len(v),w.getframerate()/S),np.arange(len(v)),v)
def save(p,x):
 p.parent.mkdir(exist_ok=True,parents=True)
 x=x.copy()
 x*=np.minimum(1,np.arange(len(x))/90)*np.minimum(1,np.arange(len(x))[::-1]/950)
 x*=.74/max(.001,max(abs(x)))
 with wave.open(str(p),'wb') as w:
  w.setparams((1,2,S,0,'NONE',''));w.writeframes(np.rint(x*32767).astype('<i2').tobytes())
def clock(d):return np.arange(round(d*S))/S
def osc(f):return np.sin(np.cumsum(f)*2*np.pi/S)
def note(h,d=.45,rate=9):
 t=clock(d);return (np.sin(6.283*h*t)+.27*np.sin(12.65*h*t)+.12*np.sin(18.9*h*t))*np.exp(-t*rate)
def bend(h,j,d,r=3):
 t=clock(d);return osc(np.geomspace(h,j,len(t)))*np.exp(-r*t)
def catx(*a):return np.concatenate(a)
def mute(d):return clock(d)*0
rng=np.random.default_rng(112)
def hiss(d,w=5):
 t=clock(d);x=np.convolve(rng.normal(size=len(t)),np.ones(w)/np.sqrt(w),'same')
 return x*np.sin(np.pi*t/d)**1.6
def riff(h,d):return catx(*(note(k,d,4/d) for k in h))
paths={int(p.name.split('-')[1][:-1]):p for p in [*L.glob('music-*.wav'),*A.glob('music-*.wav')]}
def clip(i,a,b,v=1):
 z=read(paths[i])[int(a*S):int(b*S)]
 return np.interp(np.arange(0,len(z),v),np.arange(len(z)),z)
def local(i,a,b):
 return read(Path('assets/sound-effects/ronaldo_pele')/(str(i)+'.wav'))[int(a*S):int(b*S)]
chirp=catx(*[catx(bend(4350,4780,.025,12)*np.sin(np.linspace(0,np.pi,1200)),mute(.025)) for _ in range(4)],mute(.34))
t=clock(.84)
steam=(osc(1220+40*np.sin(42*t))+osc(1570+60*np.sin(42*t)))*np.sin(np.pi*t/.84)**.4+.25*hiss(.84)
scratch=catx(*[osc(np.linspace(k,j,len(clock(d))))*.45+hiss(d,18)*.36 for k,j,d in [(1220,150,.14),(180,1350,.09),(1100,85,.24)]])
def boom(h,d):
 t=clock(d);return np.tanh(1.8*(osc(h+165*np.exp(-t*39))+0.28*osc(h*2+80*np.exp(-t*30))+.23*hiss(d,70))*np.exp(-3*t/d))
c=clip
sounds=[
 (c(10,.16,.53),10),(catx(bend(360,140,.075),bend(125,660,.07),bend(440,130,.14,18)),0),(c(8,2,2.84,.73),8),(bend(500,2050,.085,9),0),
 (note(1568,1,5)+.38*note(2352,1,6),0),(c(18,14.87,15.26,1.13),18),
 (c(18,.25,.68),18),(c(18,.15,1.61,1.2),18),
 (hiss(.14,12),0),(local(1490,.08,.88),'1490'),
 (c(30,2.43,3.6,1.4),30),(osc(170+680*t+42*np.sin(100*t))*np.sin(np.pi*t/.84)**.6,0),(c(8,1.98,3.11),8),
 (np.tile(chirp,4),0),(mute(1),0),
 (c(30,7.5,9.72),30),(bend(1800,250,.95,.8),0),
 (scratch,0),(c(18,13.98,15.29,.83),18),(c(18,16.06,16.98,.78),18),
 (steam,0),(c(30,12.49,13.02,.82),30),
 (riff([190,245,182,250],.19),0),(c(30,14.62,18.34),30),((osc(1370+130*np.sin(68*t)-900*t)+.42*osc(2400-1100*t)+.55*hiss(.84,3))*np.sin(np.pi*t/.84)**.48,0),
 (note(365,.37,15)+.55*note(713,.37,13),0),(catx(hiss(.038,2),hiss(.092,6)*.5),0),(c(8,0,.58),8),(bend(470,83,.31,13),0),
 (bend(2380,172,1.31,.62),0),(c(30,18.77,20.73),30),
 (local(3022,.11,5.5),'3022'),(c(30,22.51,24.43),30),(c(30,27.61,29.25),30),
 (local(2108,.08,1.394),'2108'),(catx(hiss(.08,3),hiss(.16,6),hiss(.12,8)*.32),0),(c(30,24.9,25.88),30),
 (boom(58,1.65),0),(c(30,.04,2.17,1.67),30),(boom(79,1.14)+.22*hiss(1.14,38),0),
 (bend(330,1200,.115,12),0),(c(8,4.36,5.26),8),(hiss(.47,24),0),
 (c(18,.1,6.99),18),(c(18,6.93,17.42),18),(riff([146,293,220,311,146,293,233,311,146,293,220,311,138,277,207,146],.34),0)]
pairs=[(group,name) for group,qs in cat.items() for name in qs]
assert len(pairs)==len(sounds)
rows=[]
reuse=json.loads(Path('assets/audio/reusable_sfx.json').read_text())
for i,((g,n),(x,k)) in enumerate(zip(pairs,sounds)):
 slug=lambda a:re.sub('[^a-z0-9]+','-',a.lower()).strip('-')
 alt={'bruh':'nonverbal groan','Vine boom':'original bass drop','awkward silence':'one second digital mute'}.get(n,'')
 p=(M if g=='Background music' else P/slug(g))/(slug(n+' '+alt)+'.wav')
 save(p,x)
 if isinstance(k,str):
  key='assets/sound-effects/ronaldo_pele/'+k+'.wav';info=reuse['files'][key]
  assert sha(Path(key))==info['sha256']
  source=info['source'];author=info['author'];license=info['license'];scope=reuse['scope']
 else:
  source=paths[k].as_posix() if k else Path(__file__).relative_to(Path.cwd()).as_posix()
  author='FootballShortsStudio'+(' via OpenAI Sound' if k else '')
  license='Original studio synthesis' if not k else 'Generated audio, recheck terms for intended use'
  scope='Studio library. Verify episode rights before release.'
 rows.append(dict(title=n+(' ('+alt+')' if alt else ''),tags=[n,g],path=p.as_posix(),sha256=sha(p),duration=len(x)/S,author=author,source=source,license=license,scope=scope,kind='music' if g=='Background music' else 'effect'))
(P/'effects.json').write_text(json.dumps(rows,indent=2))
(P/'README.md').write_text('# Cartoon sound library\n\nAudition locally. Check effects.json for sources and restrictions. Search names describe sound families.\n\n'+'\n'.join(' - '+r['tags'][1]+' / ['+r['title']+']('+Path(__import__('os').path.relpath(r['path'],P)).as_posix()+')' for r in rows))
for j in range(0,len(rows),7):
 save(A/f'check-{j}.wav',catx(*(catx(read(Path(r['path']))[:48000],mute(.16)) for r in rows[j:j+7])))

