"""METHOD.md 2.12: the rows the sweep of 2.11 questioned, scored by three blind scorers (scoring/b13?, b14?, b15? ; parts A FEUD and JOINT, B NEEDS, C SKILL of all labs, D PAID): middle value, widest range. Replaces the values held in data/all/scores.tsv (and in scores_b7, _b8, _b9 the values of one scorer each), FEUD in both directions.
JOINT is point (c) of FATE: written to data/all_joint_wave7.json, which scripts/merge_all.py reads. --joint writes only that file. Prints agreement and every change. Safe to run twice."""
import csv,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'data/all'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); X=[]
for b in('b13','b14','b15'):
    d={}
    for q in 'ABCD':
        want={(r['tester'],r['target'],r['var']) for r in rd(R/f'scoring/rows_wave7_{q}.tsv')}; got=set()
        for r in rd(R/f'scoring/{b}{q}/scores.tsv'):
            t=tuple(int(r[k]) for k in('lo','base','hi')); assert 0<=t[0]<=t[1]<=t[2]<=3,(b,q,r); k=(r['tester'],r['target'],r['var']); assert k in want and k not in got,(b,q,k); got.add(k); d[k]=(t,r['reason'],r['facts'])
        assert got==want,(b,q,list(want-got)[:4])
    X.append(d)
def mid(k):
    v=[d[k] for d in X]; m=sorted(x[0][1] for x in v)[1]; n=next(x for x in v if x[0][1]==m); return (min(x[0][0] for x in v),m,max(x[0][2] for x in v)),n[1].replace('\t',' ')[:170],n[2] or 'none'
json.dump({f'{k[0]}|{k[1]}':mid(k)[0] for k in X[0] if k[2]=='JOINT'},open(R/'data/all_joint_wave7.json','w'),indent=1)
if '--joint' in sys.argv: sys.exit()
V={}
for k in X[0]:
    if k[2]=='JOINT': continue
    for kk in {k}|({(k[1],k[0],k[2])} if k[2]=='FEUD' else set()): V[kk]=(mid(k),[d[k][0] for d in X])
for v in('FEUD','NEEDS','SKILL','PAID','JOINT'):
    K=[k for k in X[0] if k[2]==v]; z=[k for k in K if any(d[k][0][1] for d in X)]; print(v,'rows',len(K),'| not zero for all',len(z),'same base',sum(len({d[k][0][1] for d in X})==1 for k in z),'| two or more apart',[(k[:2],[d[k][0][1] for d in X]) for k in K if max(d[k][0][1] for d in X)-min(d[k][0][1] for d in X)>=2])
for f,i in(('scores.tsv',None),('scores_b7.tsv',0),('scores_b8.tsv',1),('scores_b9.tsv',2)):
    S=rd(A/f); H=list(S[0]); n=0
    for r in S:
        k=(r['tester'],r['target'],r['var'])
        if k not in V: continue
        (t,w,fa),each=V[k]; t=t if i is None else each[i]; old=tuple(int(r[x]) for x in('lo','base','hi'))
        if old!=t:
            n+=1
            if i is None and not(k[2]=='FEUD' and k[0]>k[1]): print('*' if old[1]!=t[1] else ' ',*k,old,'->',t,'|',w[:110],'|',fa[:40])
        r.update(lo=t[0],base=t[1],hi=t[2],basis=w,facts=fa)
    (A/f).write_text('\t'.join(H)+'\n'+''.join('\t'.join(str(r[h]) for h in H)+'\n' for r in S)); print(f,n,'rows changed of',len(V))
sk={r['tester']:r['base'] for r in rd(A/'scores.tsv') if r['var']=='SKILL'}; L=rd(A/'labs.tsv'); H=list(L[0])
for l in L: l['skill']=sk[l['lab']]
(A/'labs.tsv').write_text('\t'.join(H)+'\n'+''.join('\t'.join(l[h] for h in H)+'\n' for l in L)); print('fit to test:',[l['lab'] for l in L if int(l['skill'])>=2])
