"""METHOD.md 2.2: an app store or phone system of another of the 31, NAMED in a lab's own filing as something its business depends on or is exposed to -> NEEDS at least 2, range 1 to 3. One rule for all, from facts of kind NEEDS (n2-033, n2-043, n8-*, n9-*, n11-*, and rows of n14, n15 whose note says APP STORE) with status actual; n9-006 is left out by 2.4 (3).
Rewrites data/all/scores.tsv and the three scores_b?.tsv in place, raising low, base and high each to the rule's value where it is larger; prints every change. Safe to run twice."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'data/all'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); L={l['lab'] for l in rd(A/'labs.tsv')}; N={}
for r in rd(R/'data/facts.tsv'):
    if r['fact_id'] in('n2-033','n2-043') or (r['fact_id'][:4] in('n8-0','n9-0','n11-','n14-','n15-') and r['kind']=='NEEDS' and r['status']=='actual'):
        if r['a'] in L and r['b'] in L and r['a']!=r['b'] and r['fact_id']!='n9-006' and not(r['fact_id'][:4] in('n14-','n15-') and 'APP STORE' not in r['note']): N.setdefault((r['a'],r['b']),[]).append(r['fact_id'])
for f in('scores.tsv','scores_b7.tsv','scores_b8.tsv','scores_b9.tsv'):
    S=rd(A/f); H=list(S[0]); n=0
    for r in S:
        ids=N.get((r['tester'],r['target'])) if r['var']=='NEEDS' else None
        if not ids: continue
        old=[int(r[k]) for k in('lo','base','hi')]; new=[max(x,y) for x,y in zip(old,(1,2,3))]
        if new!=old:
            n+=1; r.update(lo=new[0],base=new[1],hi=new[2]); w='its own filing names this company’s app store or phone system'; r['basis']=w if old[1]<2 else r['basis']; r['facts']=','.join(dict.fromkeys([x for x in r['facts'].split(',') if x!='none']+ids))
            if f=='scores.tsv': print(r['tester'],'towards',r['target'],old,'->',new,ids)
    (A/f).write_text('\t'.join(H)+'\n'+''.join('\t'.join(str(r[h]) for h in H)+'\n' for r in S)); print(f,n,'rows raised of',len(N),'pairs named')
