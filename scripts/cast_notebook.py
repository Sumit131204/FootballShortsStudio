"""Publish the local cast study index. No media or registry mutations."""
import reference_guide as guide

def render():
    notes=guide.get('characters/design_notes')
    profiles=guide.get('characters/profiles')
    roles=guide.get('characters/roles')
    out=['# FootyToons | Cast notebook','',
         f'{len(profiles)} attributed profiles and {sum(map(len,roles.values()))} scene observations across {len(roles)} recordings. Observations include repeated appearances, groups, illustrative props and partial views. They are not a count of unique people.',
         '', 'Study only. Use the [source register](../registry.json) for recording paths and hashes. Names indicate interpretations of drawings. Comparison moments and possible identities need a visual check. Preserve uncertainty. Never source artwork from a study frame.',
         '', ' · '.join(f'[{k}](#{k.lower()})' for k in sorted(roles)), '', '## New players','']
    method=guide.get('characters/method')
    out += [method['observe'],'']+['- '+x for x in method['choices']]+['',method['apply'],method['test'],method['remember'],'','## Named studies','']
    for p in profiles:
        n=p['subject']
        note=notes[n]
        out.extend(['### '+n,'',p['frames']+' s · '+note['confidence'],'',
                    '**Visible cues**  '+p['identity']+'. '+p['silhouette']+'.','',
                    '**Beat**  '+p['parody'],'','**Design choice**  '+note['direction'],'',
                    '**Compare**  '+note['compare']+' s. Check identity before applying.',''])
    for n in sorted(set(notes)-{p['subject'] for p in profiles}):
        out.extend(['### '+n,'',notes[n]['basis']+' '+notes[n]['direction'],''])
    out += ['## Scene index','','Each time is in seconds. Groups and partial views remain scene observations. A question mark denotes a possible match only.','']
    for k in sorted(roles):
        c=guide.cast(k)
        out.extend(['## '+k,'',f'[Overview](../videos/{k}/overview.jpg) · [Detail](../videos/{k}/detail.jpg) · [Review](../videos/{k}/review.md)',''])
        for x in c['subjects']:
            out.append('- '+x['subject']+' · '+x['basis']+' · '+', '.join(f'{t:g}' for t in x['seconds'])+' s')
        out.extend(['','| Second | Role | Visible shape and action | Possible identity |','|---:|---|---|---|'])
        for x in sorted(c['roles'],key=lambda x:x['second']):
            tag=x['possible']+'?' if x.get('possible') else x['type']
            out.append(f"| {x['second']} | {x['role']} | {x['observation']} | {tag} |")
        out.append('')
    return '\n'.join(out)

if __name__=='__main__':
    (guide.D/'characters/CAST.md').write_text(render(),encoding='utf8')
