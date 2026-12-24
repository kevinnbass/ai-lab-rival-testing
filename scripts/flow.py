"""Exact solver for the wide maps (20 labs and more), as an integer program. Needs SciPy (its HiGHS solver).
Same signature, rules and order of relaxation as solve.solve; test_flow.py holds the two against each other."""
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csr_matrix
import solve as s
M=200.0   # price of bending rule 4 for one target: always dearer than any gain in VALUE

def solve(targets,testers,release,S,skill,w=None,load=s.LOAD,bonus=None,prior=(),mix=True,force=(),forbid=()):
    ver={(i,j):s.verdict(S[i,j]) for i in testers for j in targets if i!=j}
    val={(i,j):s.value(S[i,j],skill[i],w)+(bonus or {}).get((i,j),0) for i,j in ver}
    bar={(x,y) for x in testers for y in testers if x!=y and any(q in S and s.verdict(S[q])=='BARRED' for q in((x,y),(y,x)))}
    pr=set(prior); ok=[a for a in ver if ver[a]!='BARRED' and (a[1],a[0]) not in pr and a not in set(forbid)]; ix={a:k for k,a in enumerate(ok)}
    by={j:[i for i in testers if (i,j) in ix] for j in targets}; empty=[j for j in targets if len(by[j])<2]
    if empty: return None,[f'{j}: no two unbarred testers' for j in empty],ver,val
    n=len(targets); X=len(ok); nv=X+2*n   # seats, then per target: rule 4 bent, rule 3 bent
    R=[];C=[];D=[];lo=[];hi=[]
    def row(items,a,b):
        for c,d in items: R.append(len(lo)); C.append(c); D.append(d)
        lo.append(a); hi.append(b)
    for t,j in enumerate(targets):
        row([(ix[i,j],1) for i in by[j]],2,2); same=[(ix[i,j],1) for i in by[j] if release[i]==release[j]]; f=X+t; g=X+n+t
        if mix: row(same+[(f,1)],1,np.inf); row(same+[(f,-1)],-np.inf,1)
        else: row(same+[(f,-1)],-np.inf,1)
        for a,x in enumerate(by[j]):
            for y in by[j][a+1:]:
                if (x,y) in bar: row([(ix[x,j],1),(ix[y,j],1),(g,-1)],-np.inf,1)
    for (i,j),k in ix.items():
        if (j,i) in ix and i<j: row([(k,1),(ix[j,i],1)],-np.inf,1)
    for a in force: row([(ix[a],1)],1,1) if a in ix else None
    row([(X+n+t,1) for t in range(n)],0,0); r3=len(lo)-1; caps=[]
    for i in testers:
        mine=[(ix[i,j],1) for j in targets if (i,j) in ix]
        if mine: row(mine,-np.inf,0); caps.append((len(lo)-1,sum(x==i for x,_ in prior)))
    A=csr_matrix((D,(R,C)),shape=(len(lo),nv)); lo,hi=np.array(lo,float),np.array(hi,float); c=np.array([-val[a] for a in ok]+[M]*n+[0.0]*n)
    if any(a not in ix for a in force): return None,['forced seat is barred'],ver,val
    lo3=sum(all((x,y) in bar for a,x in enumerate(by[j]) for y in by[j][a+1:]) for j in targets)
    for b3 in range(lo3,n+1):
        for cap in range(load,n+len(prior)+1):
            hi[r3]=b3
            for k,u in caps: hi[k]=cap-u
            z=milp(c,integrality=np.ones(nv),bounds=Bounds(0,1),constraints=LinearConstraint(A,lo,hi),options=dict(mip_rel_gap=0))
            if z.x is None: continue
            P={j:[] for j in targets}
            for a,k in ix.items():
                if z.x[k]>.5: P[a[1]].append(a[0])
            out={j:tuple(p) for j,p in P.items()}; sm=lambda i,j:release[i]==release[j]
            note=[f'{j}: rule 4 bent' for j,(x,y) in out.items() if (sm(x,j)==sm(y,j) if mix else sm(x,j) and sm(y,j))]+[f'{j}: rule 3 bent' for j,(x,y) in out.items() if (x,y) in bar]
            if cap>load: note.append(f'cap raised to {cap}')
            return out,note,ver,val
    return None,['no assignment without a swap'],ver,val
