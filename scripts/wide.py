"""The wide maps (METHOD.md 1.6 and 1.7): every lab, two seated testers each, a ranked bench behind them. Needs SciPy (flow.py).
  .venv/bin/python -I scripts/wide.py --mode full|west|tested [--data data/wide] [--runs 4000] [--seed S] [--tag T] [--shift LAB:+1] [--flat] [--home] [--scores F] [--jobs 8]
full   = every lab is a target, every lab with SKILL of 2 or more tests;  west = the same without the China-based labs;
tested = the China-based labs are the targets, only the others test.
writes DIR/<mode>_pairs<tag>.tsv, DIR/<mode>_seats<tag>.tsv, DIR/<mode>_run<tag>.json"""
import argparse,csv,json,random,sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import solve as s, flow as f
V=s.PAIRVARS
def load(a):
    D=Path(a.data); labs=[l for l in s.read(D/'labs.tsv') if a.mode!='west' or l['home']!='China']; N=[l['lab'] for l in labs]; home={l['lab']:l['home'] for l in labs}
    T=[l for l in N if home[l]=='China'] if a.mode=='tested' else N; E=[l for l in N if home[l]!='China'] if a.mode=='tested' else N
    sl,sd=(a.shift.split(':')[0],int(a.shift.split(':')[1])) if a.shift else ('',0); B={};K={}
    for r in s.read(D/a.scores):
        i,j=r['tester'],r['target']
        if i not in N or (j not in N and j!='-'): continue
        t=tuple(int(r[k]) for k in('lo','base','hi'))
        if not 0<=t[0]<=t[1]<=t[2]<=3: sys.exit(f'bad range {r}')
        if sl and sl in(i,j) and r['var'] in s.MONEY+('FATE',): t=tuple(min(3,max(0,x+sd)) if (x or sd<0 or r['var']=='FATE') else 0 for x in t)
        if a.home and r['var']=='FATE' and home[i]==home[j]: t=tuple(min(3,x+1) for x in t)
        if r['var']=='SKILL': K[i]=t
        else: B[i,j,r['var']]=t
    miss=[(i,j,v) for i in N for j in N if i!=j for v in V if (i,j,v) not in B]+[i for i in N if i not in K]
    if miss: sys.exit(f'{len(miss)} scores missing, first {miss[:5]}')
    return N,T,E,{l['lab']:l['release'] for l in labs},{l['lab']:l['release_alt'] for l in labs},B,K
def shaken(x):
    a,seed,runs=x; N,T,E,rel,alt,B,K=load(a); rnd=random.Random(seed); cnt={};bar={};ok=0;bent={}
    draw=lambda t:rnd.choice(sorted(set(t))) if a.flat else rnd.choice((t[0],t[1],t[1],t[2])); P=[(i,j) for i in N for j in N if i!=j]
    for _ in range(runs):
        w={k:rnd.uniform(.5,1.5) for k in('drive','skill','fate','money')}; SS={}
        for i,j in P:
            SS[i,j]={v:draw(B[i,j,v]) for v in V}
            if (j,i) in SS:
                for v in('OWN','RIVAL','FEUD','FATE'):
                    if B[i,j,v]==B[j,i,v]: SS[i,j][v]=SS[j,i][v]
        k={i:draw(K[i]) for i in N}; rl={i:rnd.choice([rel[i],alt[i]]) for i in N}; jit={p:rnd.uniform(-1e-5,1e-5) for p in P}
        for p in P: bar[p]=bar.get(p,0)+(s.verdict(SS[p])=='BARRED')
        A,n,_,_=f.solve(T,[i for i in E if k[i]>=2],rl,SS,k,w,bonus=jit)
        if A:
            ok+=1
            for y in n: bent[y]=bent.get(y,0)+1
            for j,p in A.items():
                for i in p: cnt[i,j]=cnt.get((i,j),0)+1
    return ok,cnt,bar,bent
def setup(*x): global G; G=x   # each worker gets the problem once (no fork: the solver's threads do not survive one)
def worse(kw):   # does the best answer get worse (lower total or more bending) under this restriction?
    T,Q,rel,S,k0,val,note,total=G; B2,n2,_,_=f.solve(T,Q,rel,S,k0,**kw)
    return not B2 or len(n2)>len(note) or [x for x in n2 if 'cap' in x]!=[x for x in note if 'cap' in x] or sum(val[i,j] for j,p in B2.items() for i in p)<total-1e-6
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--mode',required=True,choices=['full','west','tested']); ap.add_argument('--data',default=str(Path(__file__).resolve().parents[1]/'data/wide')); ap.add_argument('--scores',default='scores.tsv')
    ap.add_argument('--runs',type=int,default=4000); ap.add_argument('--seed',type=int,default=20261223); ap.add_argument('--jobs',type=int,default=8); ap.add_argument('--tag',default=''); ap.add_argument('--shift',default=''); ap.add_argument('--flat',action='store_true'); ap.add_argument('--home',action='store_true'); ap.add_argument('--near',default='',help='an assignment.tsv: among top-scoring line-ups draw the one that keeps most of its round 1 pairings (METHOD.md 2.0, point 5)')
    a=ap.parse_args(); N,T,E,rel,alt,B,K=load(a); D=Path(a.data); jobs=16   # sixteen fixed streams, so the result does not depend on --jobs
    with Pool(a.jobs) as p: R=p.map(shaken,[(a,a.seed*100+k,a.runs//jobs) for k in range(jobs)],chunksize=1)
    ok=sum(r[0] for r in R); runs=a.runs//jobs*jobs; add=lambda n:{k:sum(r[n].get(k,0) for r in R) for k in {k for r in R for k in r[n]}}; cnt,bar,bent=add(1),add(2),add(3); share={k:v/max(ok,1) for k,v in cnt.items()}
    S={(i,j):{v:B[i,j,v][1] for v in V} for i in N for j in N if i!=j}; k0={i:K[i][1] for i in N}; Q=[i for i in E if k0[i]>=2]; tie={p:1e-4*x for p,x in share.items()}
    old={(x,r['target']) for r in s.read(a.near) if r['round']=='1' for x in(r['lead'],r['second'])} if a.near else set()
    for p in old: tie[p]=tie.get(p,0)+1e-2
    A,note,ver,_=f.solve(T,Q,rel,S,k0,bonus=tie)
    if not A: sys.exit('no assignment: '+'; '.join(note))
    val={(i,j):s.value(S[i,j],k0[i]) for i in E for j in T if i!=j}; seats=sorted((i,j) for j,p in A.items() for i in p); total=sum(val[x] for x in seats)
    free=[(i,j) for i in Q for j in T if i!=j and (i,j) not in seats and s.verdict(S[i,j])!='BARRED']
    with Pool(a.jobs,setup,(T,Q,rel,S,k0,val,note,total)) as p: W=p.map(worse,[{}]+[dict(forbid=[x]) for x in seats]+[dict(force=[x]) for x in free],chunksize=4)
    assert not W.pop(0)
    fixed=[x for x,w in zip(seats,W) if w]; swap=[x for x,w in zip(free,W[len(seats):]) if not w]
    barred=lambda x,y:any(q in S and s.verdict(S[q])=='BARRED' for q in((x,y),(y,x))); st=set(seats)
    with open(D/f'{a.mode}_pairs{a.tag}.tsv','w') as o:
        o.write('\t'.join(['tester','target','verdict','value',*V,'SKILL','role','bench_rank','bench_note','share_of_runs','barred_share'])+'\n')
        for j in T:
            bench=sorted([i for i in Q if i!=j and i not in A[j] and s.verdict(S[i,j])!='BARRED'],key=lambda i:(-round(val[i,j],4),-share.get((i,j),0),i)); rank={i:n+1 for n,i in enumerate(bench)}
            for i in E:
                if i==j: continue
                why='; '.join((['swap: '+j+' tests it'] if (j,i) in st else [])+(['barred from both seated testers'] if all(barred(i,x) for x in A[j]) else [])) if i in rank else ''
                role=('rival' if rel[i]==rel[j] else 'outsider') if i in A[j] else 'bench' if i in rank else 'barred' if s.verdict(S[i,j])=='BARRED' else 'not ready'
                o.write('\t'.join(map(str,[i,j,s.verdict(S[i,j]),round(val[i,j],2),*[S[i,j][v] for v in V],k0[i],role,rank.get(i,''),why or '-',round(share.get((i,j),0),3),round(bar[i,j]/runs,3)]))+'\n')
    with open(D/f'{a.mode}_seats{a.tag}.tsv','w') as o:
        o.write('target\ttester\tkind\tvalue\tshare\tfixed\n')
        for j in T:
            for i in sorted(A[j],key=lambda i:(rel[i]!=rel[j],-val[i,j])): o.write(f"{j}\t{i}\t{'rival' if rel[i]==rel[j] else 'outsider'}\t{val[i,j]:.1f}\t{share.get((i,j),0):.3f}\t{'yes' if (i,j) in fixed else 'no'}\n")
    out=dict(mode=a.mode,runs=runs,solved=ok,seed=a.seed,total=round(total,2),labs=len(N),targets=len(T),testers=Q,seats=len(seats),fixed=len(fixed),could_also_sit=[list(x) for x in swap],kept_from_first_proposal=len(set(seats)&old) if old else None,notes=note,bent_in_shaken_runs={k:round(v/max(ok,1),3) for k,v in sorted(bent.items(),key=lambda x:(-x[1],x[0]))[:12]})
    json.dump(out,open(D/f'{a.mode}_run{a.tag}.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if k not in('could_also_sit','bent_in_shaken_runs')}))
if __name__=='__main__': main()
