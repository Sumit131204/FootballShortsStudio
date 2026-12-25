"""Read-only inventory against the pre-migration archive. Print a Markdown review log."""
from pathlib import Path
import tarfile,re,ast,json
root=Path(__file__).resolve().parents[1]
rules=re.compile(r'Bruno|head.to.body|zoom|bounce|idle|overlay|reset/|organic_2018|rf2018|V2|caption|music',re.I)
def main():
    print('# Phase 1 inventory\n\nBaseline is intelligence-before.tar. Hits are lines for review, including prohibitions, technical names and historical fixtures. Changed indicates a byte difference. Analysis helpers were staged before backup. Scope excludes installed dependencies, secrets and episode sources.\n')
    with tarfile.open(root/'backups/intelligence-before.tar') as arc:
        members={m.name.replace(chr(92),'/'):m for m in arc if m.isfile()}
        for folder in ['.agents/skills','templates','scripts','animation-presets','style-bibles']:
            print('## '+folder+'\n\n|File|Disposition|Signal lines|\n|---|---|---|')
            for p in sorted((root/folder).rglob('*')):
                if p.suffix not in ('.py','.md','.ps1','.json','.csv','.js') or '__pycache__' in p.parts: continue
                rel=p.relative_to(root).as_posix()
                raw=p.read_bytes()
                s=raw.decode('utf-8-sig')
                if p.suffix=='.py':ast.parse(s)
                if p.suffix=='.json':json.loads(s)
                state='outside baseline' if folder=='animation-presets' else 'added' if rel not in members else 'changed' if arc.extractfile(members[rel]).read()!=raw else 'retained'
                if folder=='style-bibles' and s.startswith('> [V3 governs'):state='historical defaults'
                hits=[str(i) for i,line in enumerate(s.splitlines(),1) if rules.search(line)]
                print('|'+p.relative_to(root/folder).as_posix()+'|'+state+'|'+', '.join(hits)+'|')
            print()
if __name__=='__main__':main()
