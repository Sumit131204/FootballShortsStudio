from master import *
import channel
t=q.inspect(F,D/'final')
assert read(D/'render.json')['sha256']==t['sha256']
titles=['Ronaldo’s Mid-SIUUU When Pelé Scores Again ⚽','Ronaldo vs Pelé and the Goal That Shouldn’t Count','Why Is Pelé Still Scoring, Ronaldo?','Ronaldo Can’t Celebrate in Peace With Pelé Around','Ronaldo vs Pelé Gets Weird at 992 Goals']
titles[0]='Ronaldo Starts a SIUUU. Then Pelé Strikes ⚽'
desc="""Ronaldo has the trophy. Pelé has a ball, a drink and all the time in the world. Who keeps sending those goal alerts?

Football parody. The heavenly goals, training, rivalry, alerts and dialogue are invented. No real quotes or endorsement. Includes AI-generated music and fictional voice performances.

On 23 December 2026, Ronaldo was reported at 992 career goals, eight from 1,000. The opening follows GOAL’s count of 38 trophies. AS counted 37."""
credit='Original animation production by FootballShortsStudio. Harp, montage music and fictional dialogue made with OpenAI Sound. Fanfare, choir, SIUUU and other sounds supplied for this episode. Additional effects by Mixkit (mixkit.co) and FootballShortsStudio.'
tags=['Cristiano Ronaldo','Pelé','Ronaldo vs Pelé','SIUUU','football animation','football parody','1000 goals']
sources=__import__('re').findall(r'\]\((https[^)]+)\)',(E/'fact_check.md').read_text(encoding='utf8'))[:3]
m=dict(titles=titles,recommended=titles[0],description=desc,hashtags=['#Ronaldo','#Pelé','#FootballComedy'],tags=tags,cover_second=68/30,pinned='You’re keeping score. Does a goal in heaven count? ⚽',topic='A celebration interrupted by a rival in heaven',audience='Football fans and animation viewers',timing=None,sources=sources,attribution=credit,disclosure='Recommend Yes for AI use. Fictional speech attributed to real people and generated music. Clearly stylized animation alone does not decide this. No voice cloning by the studio. Review the incoming shout separately.',published=None)
write(P/'metadata.json',m)
creative=dict(zip(q.FIELDS,[['Cristiano Ronaldo','Pelé'],['Al Nassr'],'Football parody','Saudi Super Cup, 23 December 2026','Trophy milestone into interrupted SIUUU','Escalation and deadpan reversal','Pride to panic to exhausted resolve versus effortless amusement',19,'Fictional English exchange','Asymmetric whole-pose swaps and anchored kicks','Reaction punches, match cuts and close inserts','Second interruption and silent stare','Return to training, no seamless loop','Ducked fanfare, recurring alerts, timed kicks, silence','Three characters, two worlds, training montage','Heavenly score alerts during the 1,000 chase','Hard cuts, parallel montage, delayed reaction','Imaginary cross-era scoring contest'],strict=True))
write(P/'tracking.json',dict(episode_id=E.name,creative=creative,duration_seconds=t['duration'],assessment='45/50 written, 82/100 inspected, 3/5 feasibility. Strong interruption and contrasting effort. Limited gait, jaw and grip detail.',file=str(F),sha256=t['sha256'],recommended_title=titles[0],status='UNPUBLISHED_APPROVAL_HOLD',youtube_url=None,published_at_utc=None,metrics=dict.fromkeys(channel.DEFS),definitions=channel.DEFS,checkpoints=[dict(hours_after_publication=h,due_utc=None,observed_utc=None,metrics=dict.fromkeys(channel.DEFS)) for h in (24,72,168,672)]))
credits=read(C/'mix_sources.json')
for x in credits.values():
 assert digest(R/x['path'])==x['sha256']
 if x.get('source'):assert digest(R/x['source'])==x['source_sha256']
write(P/'credits.json',dict(sources=credits,mixkit=[x for x in read(R/'assets/sound-effects/ronaldo_pele/effects.json') if any(j.get('source')==x['file'] for j in credits.values())],incoming='Episode use confirmed by user. Independent terms, origin and attribution unverified. See ../audio/user_rights.json.',generated='FootballShortsStudio with OpenAI Sound under account terms. See ../AUDIO_LICENSES.md',picture='../phase_b/README.md'))
(P/'README.md').write_text(f"""# YouTube draft · unpublished

## Recommended title

{titles[0]}

The signature shout sets up a question about Pelé without giving away his reply.

## Alternatives

"""+'\n'.join('- '+z for z in titles[1:])+f"""

## Description

{desc}

{credit}

{' '.join(m['hashtags'])}

## Pinned comment

{m['pinned']}

## Search tags

{', '.join(tags)}

## Frame choices

1. [SIUUU · 2.267 s](siuuu.png) — first choice for the lifted cup, open mouth and short caption.
2. [Pelé · 18.933 s](sip.png) — a drink in the middle of a scoring chance.
3. [The stare · 37.500 s](deadpan.png) — the reaction with no explanation.

Use the corresponding frame in the Shorts editor. Check the crop before saving.

## Internal review before publishing

{m['disclosure']} [YouTube guidance]({q.POLICY[1]}).

[Fact check](../fact_check.md) · Event and reports dated 23 December 2026, checked 24 December. GOAL and Gulf News give 38, AS gives 37. All three report 992. The difference in trophy totals is unresolved. Keep the attribution and date. These are the three sources used here.

"""+'\n'.join(f'- [{label}]({url})' for label,url in zip(['GOAL','Gulf News','AS'],sources))+"""

[Audio records](../AUDIO_LICENSES.md) · [Source register with Mixkit titles and terms](credits.json) · [Episode authorization](../audio/user_rights.json). 18 incoming MP3s used. User permission is recorded for this episode. The original authors and mandatory credit wording of these files have not been independently established, including the fanfare, choir and shout. Confirm these before release. The harp in this cut is the studio-generated cue.

[Pending analytics](tracking.json) uses the studio channel definitions. Set the actual URL and UTC publication time only after publication. Review the first alert at 24 h, the montage and keeper exit at 72 h, retention through the silent reaction at 7 days and shares and subscriptions at 28 days. Keep unknown measurements null. No channel entry or scheduled upload has been created.

[Controller decision](../phase_d/final/decision.json) · [QA](../phase_d/QA.md). Hold publication for review.
""",encoding='utf8')
assess(t,m)
