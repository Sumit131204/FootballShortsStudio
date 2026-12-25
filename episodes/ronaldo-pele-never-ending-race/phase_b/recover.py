from pathlib import Path
import re,json,sys
E=Path(__file__).resolve().parents[1];sys.path.insert(0,str(E.parents[1]/'scripts'))
import character_library
def save(f,t):(E/f).write_text(t if isinstance(t,str) else json.dumps(t,ensure_ascii=False,indent=2),encoding='utf8')
story=(E/'story.md').read_text(encoding='utf8')
beats=re.findall(r'^\*\*([\d.]+)–([\d.]+)\*\* (.+)',story,re.M)
rows="""room|medium shelf|R:lift|cup board cabinet|18|both handles stop at gap, eyes to lens|cup:16
room|low full|R:dip jump siuuu hero|cup board|61|bend then spring, two boots wide, cup overhead, asymmetric jaw drops|brass:0 crowd:0 air:7 siuuu:8 plant:25 cup:30
room|insert to chest|R:lower confusion up|phone cup bench|106|buzz freezes wrists, set base flat then release, phone to sky|buzz:0 cup:22
heaven|wide low|P:roll G:set dive|football practice_goal counter|225|inside boot nudges right, glove misses low, turn 1 to 2|wind:0 kick:9 dive:24 net:30 click:45
heaven|medium two|P:play roll G:dive nod|football practice_goal counter|300|smile at keeper, chin dips to line, second pass exits right|counts:0 cloud:55 kick:77
room|phone insert|R:phone|phone|352|thumb arrests below 23 DEC 2026 on hat trick alert|buzz:0
room|chest to full|R:up pocket boots|portrait phone boots|422|portrait to ceiling, pocket then hook laces and exit right|steps:75
training|wide side|R:run shoot|cones football practice_goal|525|left plant, right instep drives through centre, net bows|day:0 steps:0 kick:36 net:45
heaven|wide side|P:sip tap G:dive|coconut football practice_goal counter|586|straw stays at lip as open boot redirects right, gloves extend, four|sip:0 kick:22 dive:31 ding:46
training|wide side|R:shoot spent|cones football practice_goal|645|weight over planted foot, second strike then hands on knees|kick:18 net:27 pant:33
heaven|wide side|P:heel G:kneel|coconut football practice_goal counter|705|heel flick right, keeper down, five with straw still|sip:0 kick:20 ding:45
heaven|medium line|G:first peel drop walk P:sip watch|gloves practice_goal counter|792|pull cuffs one by one, drop at line, leave right, eyes follow late|drop:30 drop:43 cloud:56
training|low close|R:call|cones|818|raise chin to clouds while knees support hands, hold last 15|retired:0
seat|high medium|P:reply seat|football practice_goal gloves|916|look down left, corner curls up, cloud supports thighs|earth:0
seat|wide side|P:seatedkick|football practice_goal counter gloves|1009|knee hinge sends ball off lip, six after line|kick:9 net:26 click:34
training|wide low|R:shoot inhale|football cones practice_goal|1050|right boot strike then both heels planted wide, arms back|kick:5 net:13 plant:27
training|insert|R:phone|phone|1068|cloud badge six interrupts before shout, thumb clear|buzz:0
training|tight face|R:deadpan|none|1116|jaw closes, eyes alone move upward then freeze|silent
training|medium low|R:pickup carry|football cones|1186|inhale, fingers cup ball from below, lean into next step|pant:0 steps:22""".splitlines()
assert len(rows)==len(beats)==19
names={'R':('Cristiano Ronaldo','2026','Portugal','ronaldo_race_2026'),'P':('Pelé','1970','Brazil','pele_race_1970'),'G':('Angel goalkeeper','fiction','Heaven','angel_race_01')}
world={'room':'bench rail / polished floor / bowed oak shelves, amber window','training':'cone / striped grass / fence and cool blue sky','heaven':'cloud wisp / mint pitch / peach cumulus and sun','seat':'cloud lip / seated ledge / distant mint pitch'}
board=[];plan=[];acting=[];cues=[];docs=[];jobs={};keys={};audio=json.loads((E/'audio/sources.json').read_text())
for i,((a,b,line),row) in enumerate(zip(beats,rows),1):
 bg,cam,cast,props,r,action,sounds=row.split('|');sid=f'S{i:02}';a,b=float(a),float(b);s,t=round(a*30),round(b*30);r=int(r)
 if i==6:props='hat'
 if i==17:props='six'
 if i==4:props+=' two wisp'
 if i==5:props=props.replace('counter','two')
 if i==9:props+=' four'
 if i==11:props+=' five'
 if i==15:props+=' last'
 if i in [9,11,12,15]:props=props.replace('counter',{9:'two',11:'four',12:'five',15:'five'}[i])
 clock=dict(scene_id=sid,start_sec=a,end_sec=b,duration_sec=round(b-a,3),start_frame=s,end_frame_exclusive=t,duration_frames=t-s)
 fg,mid,far=world[bg].split(' / ');actors=[];ab=[]
 for actor in re.split(' (?=[RPG]:)',cast):
  k,poses=actor.split(':');n,period,team,uid=names[k];states=poses.split();seq=[[s+round((r-s)*j/max(1,len(states)-1)),v] for j,v in enumerate(states)]
  if i==2:seq=[[36,'dip'],[47,'jump'],[61,'siuuu'],[71,'hero']]
  if i==12 and k=='G':seq=[[720,'first'],[752,'peel'],[763,'drop'],[776,'walk']]
  match={(3,'R'):[90,122,151],(4,'G'):[180,202],(5,'G'):[240,294],(5,'P'):[240,307],(7,'R'):[378,426,449],(8,'R'):[480,516],(9,'P'):[540,562],(10,'R'):[600,636],(12,'P'):[720,792],(14,'P'):[900,971],(16,'R'):[1020,1047]}
  if (i,k) in match:seq=list(map(list,zip(match[i,k],states,strict=True)))
  if i==19:seq=[[1164,'pickup'],[1186,'carry']]
  master=f'assets/characters/{uid}/master/front.png';jobs[master]='planned'
  prompts=[]
  for state in states:
   path=f'assets/characters/{uid}/poses/{state}.png';jobs[path]='planned';prompts.append(dict(id=state,path=path,prompt=action))
  keys.setdefault(n,set()).update(states)
  actors.append(dict(name=n,period=period,team=team,fictional=k=='G',master=master,reusable_assets=[],generation_prompts=prompts,missing_assets=states,action_sequence=seq,expression_sequence=seq,view_angle=cam,action=action,eye_gaze=action,notes='Complete replacement. Register after approval.'))
  ab.append(dict(actor=n,intent=line,keys=seq,cause=action,passing_frame=(s+r)//2,response_frame=r,hold=[max(r,t-6),t],intensity='exaggerated' if i in [2,9,13] else 'subtle' if i in [6,14,18] else 'moderate'))
 ps=[] if props=='none' else [p if p in ('football','practice_goal') else 'race_'+p for p in props.split()]
 for p in ps:jobs['assets/props/'+p+'.png']='existing' if p in ('football','practice_goal') else 'planned'
 plate='assets/backgrounds/race_'+bg+'.png';jobs[plate]='planned'
 d=dict(composition='9:16 '+cam+' · '+action,positions='R centre, gaze up right' if bg in ['room','training'] else 'P left looking right or down to Earth, G right facing left',angles=cam+' locked unless push indicated, horizon 43%, upper-left light, 6% crop margin',actions=action,expressions=cast,foreground=fg,midground=mid,background=far,props=props,reveal=f'F{r} {line}',transition=f'Cut F{t} on '+action.split(',')[-1],cues=sounds+' / speech captions only, top clear',purpose=line)
 board.append(dict(**clock,background_id=bg,direction=d,keys=cast,acting_beats=ab))
 plan.append(dict(**clock,characters=actors,props=ps,camera=cam,interaction=action,direction=d,materials=[dict(id='bg_'+bg,category='background',path=plate)]))
 acting.append(dict(**clock,acting_beats=ab))
 for cue in sounds.split():
  if cue=='silent':continue
  key,off=cue.split(':');at=s+int(off);v=audio[key];end=min(t,at+round(v['seconds']*30),885 if i==13 else t)
  cues.append(dict(scene_id=sid,id=key,start_frame=at,end_frame_exclusive=end,start_sec=round(at/30,4),end_sec=round(end/30,4),bus='voice' if key in ['counts','siuuu','retired','earth'] else 'music' if key=='brass' else 'ambience' if key in ['day','wind'] else 'sfx',offset=0,path=v['path']))
 docs.append(f'### {sid} · {a:g}–{b:g} s · [{s},{t})\n\n{line}\n\n{bg} · {cam} · {cast} · F{r} {action}. Cut F{t}. Audio offsets in frames — {sounds}.')
asset=dict(fps=30,scenes=plan,assets=jobs)
character_library.requirements(asset)
save('asset_plan.json',asset);save('storyboard.json',dict(title=story.splitlines()[0][2:],fps=30,duration_sec=40,scenes=board))
save('storyboard.md','# The Never-Ending Race · recovered shot contract\n\n30 fps, end exclusive. Screen right is attack. Reserve upper quarter for speech and opening PARODY.\n\n'+'\n\n'.join(docs))
save('emotional_acting_plan.json',dict(fps=30,scenes=acting))
save('audio_cue_sheet.json',dict(fps=30,cues=cues,silence=[[885,900],[1095,1164]],status='editorial windows only'))
save('character_requirements.md','# Acting keys\n\n'+ '\n\n'.join(n+' — '+', '.join(sorted(v)) for n,v in keys.items())+'\n\nUse references/index.json. 2026 short fade, angular jaw, red and green kit. 1970 cropped curls, high cheeks, yellow and blue. Original stocky winged keeper in violet. Unequal lids, broken mouth contours. Whole figures only. Never layer eyes or mouths. Pin soles, grip handles, rotate from hips, shoulders, elbows and ankles. Keep wrists in front of props.')
save('background_design.md','# Vertical stages\n\n'+ '\n\n'.join(k+' — '+v for k,v in world.items())+'\n\nForeground / action / distance. Maintain rightward attack and upper-left highlights. Aim for horizon at 43%, leave central two thirds for bodies. Design for a 6% push. Keep counter separate from training.')
save('production_plan.md','# Direct selection · Phase A recovered\n\nEpisode ronaldo-pele-never-ending-race. Source story.md unchanged. Approved screenplay and direct selection per user. Reconstructed shot details, no batch receipt. 19 shots, 1200 frames, 30 fps. Written review 45/50, feasibility 3/5.\n\nNext phase — B, static assets only. Owner — studio artist. Inputs — asset_plan.json, storyboard.json, emotional_acting_plan.json, references/index.json, audio_cue_sheet.json and AUDIO_LICENSES.md. Blockers — visual approval and separate fresh collector clearance before animation. Stop for user review. No render or final mix.\n\nMute read — gap, triumph, interruption, rule, date, contrasting effort, discarded gloves, exchange, six, near shout, choice. Retirement pun needs captions. Check heel and seated contact at size. Preserve unchanged opening count and final silence.')


