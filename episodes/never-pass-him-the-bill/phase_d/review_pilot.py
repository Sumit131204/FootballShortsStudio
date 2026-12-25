from pathlib import Path
import sys
d=Path(__file__).resolve().parent
root=d.parents[2]
sys.path.insert(0,str(root/'scripts'))
import quality as q
mode=sys.argv[1]
folder=d/mode/'inspection'
t=q.read(folder/'technical.json');z=q.form(t)
z['feasibility']=[4,'Uploaded reference matches, 90 local assets checked and all 300 frames decoded. Some pose swaps need hand-drawn breakdowns.']
z['scores']=dict(concept=[18,5.9,'Payment turns the first assist back on the eater. The cup tap is brief.'],hook=[13,.5,'The late fork intercepts the moving stack. Opening left edge crops the giver.'],identity=[12,2.1,'Fringe, nose, beard and fade distinguish the pair. No blind likeness test.'],impact=[12,7.6,'Delayed glance earns the answering toast. Broad jaw changes soften continuity.'],animation=[10,1.6,'Fork reaches mouth and heads act independently. Grip and elbow changes still pop.'],cinema=[8,6.6,'Payment insert cuts cleanly to a held reaction. Second and third shots are similar.'],world=[4,3.8,'Repeated scarf, table seam and chairs anchor geography. Prop drawings shift scale.'],sound=[5,6.27,'Chirp clears the music. Silent hold before the cap squeaks.'])
notes=dict(assets='Pilot manifest hashes verified, isolated scope.',technical='300 decoded frames and AAC, portrait 30 fps.',facts='League and club verification recorded in story.md.',identity='Both uploaded PNGs match the referenced portraits exactly.',audio='Mix and pause checked against decoded AAC.',captions='Opening two lines remain clear of hands.',parody='Opening fictional parody label present.',contacts='Contact poses read at 18 and 180. Finger and fork transition continuity imperfect.',rights='Reference photo redistribution and release permissions not assessed.',disclosure='Internal pilot. Publication disclosure not evaluated.',file='Internal fixture only.')
for key,v in notes.items():z['gates'][key]=['NOT_VERIFIED' if key in ['rights','disclosure','file'] else 'NEEDS_CORRECTION' if key=='contacts' else 'PASS',v]
z['perspectives'].update(dict(casual='Plate to payment legible.',expert='Some forearm transitions too sharp.',international='No spoken language.',newcomer='Opening labels support roles.',animation='Whole-head swaps retain silhouette.',comedy='Look held in quiet.',editor='Two similar mediums.',mobile='Reader tick clear, cup small.'))
z['coverage'].update(dict(motion='Decoded frame differences across 300 frames and targeted image sequences. No continuous real-time playback.',listening='Decoded mix listened to separately.',muted='Sampled frames without audio.',retention_plan='First-second theft and last toast.',mobile='Portrait contact sheet, no physical device test.'))
z['issues']=[dict(kind='contact',shot=1,second=.8,fix='Draw a mid-lift wrist turn between the vertical fork and tilted carry.'),dict(kind='pose',shot=6,second=9.43,fix='Add a half-raised card pose between the low card and salute.')]
q.write(folder/'review.json',z)
r=q.decision(z,t,'fixture')
q.write(folder/'decision.json',r);print(r)

