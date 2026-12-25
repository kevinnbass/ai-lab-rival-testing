"""METHOD.md 2.9 (2): a lab's own filing names another of the 33 as a competitor in AI models, or ranks it among their sellers -> RIVAL 3 (3 to 3); under a coded name that fits it alone -> 3 (2 to 3). From facts of kind RIVAL whose note starts with NAMED-MODELS or CODED-MODELS.
Only raises, both directions, in data/all/scores.tsv and the scorers' own versions; prints every change. Safe to run twice."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'data/all'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); L={l['lab'] for l in rd(A/'labs.tsv')}; N={}
OUT={'r6-005','r6-006','r6-007'}   # Baidu's risk factor lists Kimi, DeepSeek and Gemini as products people have tried, not as its competitors (METHOD.md 2.13)
for r in rd(R/'data/facts.tsv'):
    k=None if 'DOUBT' in r['note'][:60] else next((v for s,v in(('NAMED-MODELS',(3,3,3)),('CODED-MODELS',(2,3,3))) if r['note'].startswith(s)),None)   # a tag its reader calls doubtful raises nothing
    if k and r['fact_id'] not in OUT and r['kind']=='RIVAL' and r['a'] in L and r['b'] in L:
        p=frozenset((r['a'],r['b'])); o=N.get(p,((0,0,0),[])); N[p]=(max(o[0],k),o[1]+[r['fact_id']])
for f in sorted(A.glob('scores*.tsv')):
    S=rd(f); H=list(S[0]); n=0
    for r in S:
        x=N.get(frozenset((r['tester'],r['target']))) if r['var']=='RIVAL' else None
        if not x: continue
        old=[int(r[k]) for k in('lo','base','hi')]; new=[max(a,b) for a,b in zip(old,x[0])]
        if new!=old:
            n+=1; r.update(lo=new[0],base=new[1],hi=new[2]); r['facts']=','.join(dict.fromkeys([y for y in r['facts'].split(',') if y!='none']+x[1]))
            if old[1]<3: r['basis']='ranked as a seller of AI models in the other’s own filing, under a coded name' if x[0][0]<3 else 'named as a competitor in AI models in the other’s own filing'
            if f.name=='scores.tsv' and r['tester']<r['target']: print(r['tester'],'/',r['target'],old,'->',new,x[1])
    f.write_text('\t'.join(H)+'\n'+''.join('\t'.join(str(r[h]) for h in H)+'\n' for r in S)); print(f.name,n,'rows raised;',len(N),'pairs in filings')
