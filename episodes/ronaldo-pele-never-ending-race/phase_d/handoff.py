from master import *
base='../episodes/'+E.name+'/'
entry=f"""## Current handoff | 24 December 2026 | The Never-Ending Race · Phase D

[Local Full HD master](../exports/final/{F.name}) · [QA]({base}phase_d/QA.md) · [Publishing draft]({base}publishing/README.md) · [Tracking]({base}publishing/tracking.json)

V4 approved for local production. 40 seconds at 1080 × 1920 and 30 fps. Stop at publishing approval. Nothing uploaded. Controller BLOCKED. Direct approval lacks the numbered release receipt, 82/100 is below 85, full-speed synchronized viewing and external credit terms remain open. Preserve the dated 38 versus 37 attribution. Keep the old private preview receipts intact. Keep after-you-001 paused and Christmas archived.

"""
for name in ['AGENT_HANDOFF','PRODUCTION_STATE']:
 path=R/'docs'/(name+'.md')
 s=path.read_text(encoding='utf8')
 if entry not in s:
  (D/(name+'_before.md.txt')).write_text(s,encoding='utf8')
  path.write_text(s.replace('## Current handoff',entry+'## Prior handoff',1),encoding='utf8')
with (R/'docs/PRODUCTION_IMPROVEMENTS.md').open('a',encoding='utf8') as stream:
 stream.write("""
## 24 December 2026 · The Never-Ending Race · D1

User approved V4 for rendering. Publication pending. Rendering and QA retained the 3 s interruption, 18.93 s sip and 36.5 s silence. Local delivery check paired identical source hashes with a 1,200-frame grayscale comparison and decoded PCM equality. No timing correction needed. One unidentified nonblocking 404, all media accounted for. The close-up softness comes from finite source resolution. Direct selection does not supply the numbered release receipt. Keep its separate record. No global rule change. 47 tests and architecture passed. 82/100, 3/5 feasibility. No audience data. [Review](../episodes/ronaldo-pele-never-ending-race/phase_d/QA.md).
""")
write(D/'handoff.json',dict(phase='D',next_phase='Publishing review only',published=False,master=read(D/'render.json'),decision=read(D/'final/decision.json'),package='../publishing/README.md',archive='backups/ronaldo_pele_phase_d_approved_v4.zip'))
