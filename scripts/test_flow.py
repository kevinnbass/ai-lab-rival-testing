"""flow.py against solve.py (exact, slower; itself tested against brute force). .venv/bin/python -I scripts/test_flow.py [part parts]"""
import sys,random,signal
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import solve as s, flow as f
part,parts=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,1); n=same=bent=raised=none=slow=0
def stop(*_): raise TimeoutError
signal.signal(signal.SIGALRM,stop)
for t in range(part,240,parts):
    r=random.Random(t); nt=r.choice([4,6,8]); ne=nt+r.choice([0,2]); L=[f'L{i}' for i in range(ne)]; rel={l:('open','closed')[i%2] for i,l in enumerate(L)}
    if t%4==0: rel={l:r.choice(['open','closed']) for l in L}
    hard=t%3==0; c=[0]*(3 if hard else 8)+[1,2,3]
    S={(i,j):dict(OWN=r.choice(c),PAID=r.choice(c),NEEDS=r.choice(c),FATE=r.randint(0,3),RIVAL=r.randint(0,3),FEUD=r.randint(0,3)) for i in L for j in L if i!=j}; sk={l:r.randint(1,3) for l in L}; T=L[:nt]; load=r.choice([2,3])
    mix=t%5>0; signal.alarm(4)
    try: a,na,_,va=s.solve(T,L,rel,S,sk,load=load,mix=mix); signal.alarm(0)
    except TimeoutError: slow+=1; continue
    b,nb,_,vb=f.solve(T,L,rel,S,sk,load=load,mix=mix); n+=1
    assert (a is None)==(b is None),(t,na,nb)
    if a is None: none+=1; continue
    tot=lambda A,v:sum(v[i,j] for j,p in A.items() for i in p)
    assert abs(tot(a,va)-tot(b,vb))<1e-6,(t,tot(a,va),tot(b,vb),na,nb); assert sorted(x.split(': ')[-1] for x in na)==sorted(x.split(': ')[-1] for x in nb),(t,na,nb)
    arcs={(i,j) for j,p in b.items() for i in p}; assert not any((j,i) in arcs for i,j in arcs) and all(s.verdict(S[x])!='BARRED' for x in arcs)
    same+=1; bent+=bool(nb); raised+=any('cap' in x for x in nb)
print(f'part {part}: {n} cases compared, same total and same relaxations in {same}, no answer by either in {none}; {bent} had a rule bent, {raised} the limit raised; {slow} left out, the first solver took over 4 seconds')
assert parts>1 or (same>100 and bent>20 and raised>5)
