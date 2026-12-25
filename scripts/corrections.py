"""METHOD.md 2.5: rows of data/all_corrections.tsv (or of the file named: all_corrections2.tsv, METHOD.md 2.14, applied after the blind scores of 2.12) replace the scores in data/all/scores.tsv and in the scorers' own versions (scores_b*.tsv); OWN, RIVAL and FEUD in both directions. Keeps the facts of the old row when the new one names none. Safe to run twice."""
import csv,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'data/all'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); F={r['fact_id'] for r in rd(R/'data/facts.tsv')}; C={}
FILE=R/'data'/(sys.argv[1] if len(sys.argv)>1 else 'all_corrections.tsv')
for r in rd(FILE):
    t=[int(r[k]) for k in('lo','base','hi')]; assert 0<=t[0]<=t[1]<=t[2]<=3,r; assert r['facts']=='none' or all(f in F for f in r['facts'].split(',')),r
    for k in {(r['tester'],r['target'],r['var'])}|({(r['target'],r['tester'],r['var'])} if r['var'] in('OWN','RIVAL','FEUD') else set()): assert k not in C,k; C[k]=(t,r)
for f in sorted(A.glob('scores*.tsv')):
    S=rd(f); H=list(S[0]); used=set()
    for r in S:
        k=(r['tester'],r['target'],r['var'])
        if k in C:
            t,c=C[k]; used.add(k); old=[int(r[x]) for x in('lo','base','hi')]
            if f.name=='scores.tsv' and old!=t: print(*k,old,'->',t)
            r.update(lo=t[0],base=t[1],hi=t[2],basis=c['basis'],facts=c['facts'] if c['facts']!='none' else r['facts'])
    assert used==set(C),set(C)-used; f.write_text('\t'.join(H)+'\n'+''.join('\t'.join(str(r[h]) for h in H)+'\n' for r in S))
sk={r['tester']:r['base'] for r in rd(A/'scores.tsv') if r['var']=='SKILL'}; L=rd(A/'labs.tsv'); H=list(L[0]); [l.update(skill=sk[l['lab']]) for l in L]; (A/'labs.tsv').write_text('\t'.join(H)+'\n'+''.join('\t'.join(l[h] for h in H)+'\n' for l in L)); print(len(C),'rows corrected in',len(list(A.glob('scores*.tsv'))),'files')
