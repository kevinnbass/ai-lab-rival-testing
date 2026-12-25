"""METHOD.md 2.11: the gap rows of all collectors beside the scores as they stand -> data/tests/sweep_open.tsv (could change a score) and sweep_same.tsv (the collector says it does not). python3 -I scripts/sweep_table.py"""
import csv,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; S={(r['tester'],r['target'],r['var']):r for r in csv.DictReader(open(R/'data/all/scores.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}; L={l['lab'] for l in csv.DictReader(open(R/'data/all/labs.tsv'),delimiter='\t')}
o=[];s=[];odd=0
for d in sorted((R/'helpers').glob('e??')):
    for i,r in enumerate(csv.reader(open(d/'gaps.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)):
        if i==0 or not any(r): continue
        r=(r+['']*6)[:6]; a,b,v=(x.strip() for x in r[:3]); v={'PAYS':'PAID'}.get(v.upper(),v.upper()); c=S.get((a,b,v)) or S.get((a,'-',v)); now=f"{c['lo']}{c['base']}{c['hi']}" if c else '?'
        same=bool(re.search(r'no (score )?change|stays?\b|unchanged|as held|as before|same (score|value)|no score|no effect|already',r[5],re.I)); odd+=c is None
        (s if same else o).append([d.name,a,b,v,now,*r[3:]])
for n,x in(('open',o),('same',s)): (R/f'data/tests/sweep_{n}.tsv').write_text('helper\ttester\ttarget\tvar\tnow\theld\tfound\tgives\n'+''.join('\t'.join(y)+'\n' for y in x))
print(len(o),'could change;',len(s),'said to change nothing;',odd,'rows with a name or kind outside the table')
