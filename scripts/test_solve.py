"""Ladder for solve.py: each level has a control that must fail or differ. python3 -I scripts/test_solve.py"""
import sys,random,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import solve as s
z=dict(OWN=0,PAID=0,NEEDS=0,FATE=0,RIVAL=0,FEUD=0)
def V(**k): return {**z,**k}
assert s.verdict(V(OWN=3))=='BARRED' and s.verdict(V(OWN=2,NEEDS=2))=='BARRED' and s.verdict(V(OWN=2))=='FLAGGED' and s.verdict(V(OWN=1,PAID=1))=='CLEAR' and s.verdict(V(FATE=3))=='CLEAR'
assert s.value(V(RIVAL=3,FEUD=1,FATE=1,PAID=2),3)==2+3-1-2
MIX=True
def check(A,T,E,rel,S,load):
    arcs=[(i,j) for j,p in A.items() for i in p]
    assert set(A)==set(T) and all(len(set(p))==2 and j not in p for j,p in A.items())
    assert all(s.verdict(S[a])!='BARRED' for a in arcs) and not any((j,i) in arcs for i,j in arcs)
    assert all(sum(i==e for i,_ in arcs)<=load for e in E)
    for j,(a,b) in A.items():
        same=(rel[a]==rel[j])+(rel[b]==rel[j]); assert same==1 if MIX else same<2; assert not any((x,y) in S and s.verdict(S[x,y])=='BARRED' for x,y in((a,b),(b,a)))
def brute(T,E,rel,S,sk,load):
    best=None; o=[]
    for j in T:
        o.append([p for p in itertools.combinations([i for i in E if i!=j],2)])
    for c in itertools.product(*o):
        A=dict(zip(T,c))
        try: check(A,T,E,rel,S,load)
        except AssertionError: continue
        v=sum(s.value(S[i,j],sk[i]) for j,p in A.items() for i in p)
        if best is None or v>best: best=v
    return best
tot=[0,0]
for t in range(100):
    MIX=t<50
    if t%50==0: rnd=random.Random(1); same=none=0
    L=list('ABCDEF'); rel=dict(zip(L,rnd.sample(['open']*3+['closed']*3,6))); T=L[:4]; hard=t%5==0
    S={(i,j):V(OWN=rnd.choice([0,2,3] if hard else [0,0,0,0,0,1,2,3]),PAID=rnd.choice([0,0,0,0,0,2]),NEEDS=rnd.choice([0,2] if hard else [0,0,0,0,1,2]),FATE=rnd.randint(0,3),RIVAL=rnd.randint(0,3),FEUD=rnd.randint(0,3)) for i in L for j in L if i!=j}
    sk={i:rnd.randint(1,3) for i in L}
    b=brute(T,L,rel,S,sk,3); A,note,_,val=s.solve(T,L,rel,S,sk,mix=MIX)
    if A: arcs=[(i,j) for j,p in A.items() for i in p]; assert all(s.verdict(S[a])!='BARRED' for a in arcs) and not any((j,i) in arcs for i,j in arcs), 'rules 1 and 2 must never bend'
    if b is None:
        none+=1; assert A is None or note, 'solver claims a clean answer where none exists'
        if t%50==49: print('one from each side:' if MIX else 'older rule 4:','brute force agrees on',same,'cases;',none,'had no clean answer and the solver said so'); assert same>=12 and none>=5
        continue
    assert A and not note,(note,b); check(A,T,L,rel,S,3); v=sum(val[i,j] for j,p in A.items() for i in p); assert abs(v-b)<1e-9,(v,b); same+=1
    if t%50==49: print('one from each side:' if MIX else 'older rule 4:','brute force agrees on',same,'cases;',none,'had no clean answer and the solver said so'); assert same>=12 and none>=5
bad={'A':('B','C'),'B':('A','C')}
try: check(bad,['A','B'],list('ABC'),dict(A='open',B='closed',C='open'),{(i,j):V() for i in 'ABC' for j in 'ABC' if i!=j},3); sys.exit('control failed: a swap passed')
except AssertionError: print('control: a planted swap is caught')
