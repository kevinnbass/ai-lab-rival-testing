"""Rival testing: verdict on each pair and the assignment (METHOD.md sections 3 to 5). Pure Python, no installs.

  python3 -I scripts/solve.py [--data DIR] [--runs N] [--seed S]
reads  DIR/labs.tsv    lab, release, release_alt (open|closed), round (1 or 2 = targets, 0 = not tested), skill;
                       optional: tester (no = never tests), home (its government, for --home)
       DIR/scores.tsv  tester, target, var, lo, base, hi, basis, facts
writes DIR/pairs.tsv, DIR/assignment.tsv, DIR/robustness.json
"""
import argparse,csv,itertools,json,random,sys
from pathlib import Path
MONEY=('OWN','PAID','NEEDS'); PAIRVARS=MONEY+('FATE','RIVAL','FEUD'); LOAD=3

def read(p):
    with open(p,newline='') as f: return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))

def verdict(s):
    m=[s[v] for v in MONEY]
    if max(m)>=3 or sum(x>=2 for x in m)>=2: return 'BARRED'
    return 'FLAGGED' if max(m)>=2 else 'CLEAR'

def value(s,skill,w=None):
    w=w or dict(drive=1,skill=1,fate=1,money=1)
    return w['drive']*(s['RIVAL']+s['FEUD'])/2+w['skill']*skill-w['fate']*s['FATE']-w['money']*max(s[v] for v in MONEY)

def solve(targets,testers,release,S,skill,w=None,load=LOAD,bonus=None,prior=(),mix=True):
    """Best two testers for each target. Rules 1 (no barred pair) and 2 (no swaps) never bend; 4, 5, 3 bend in that order, target by target."""
    ver={(i,j):verdict(S[i,j]) for i in testers for j in targets if i!=j}
    val={(i,j):value(S[i,j],skill[i],w)+(bonus or {}).get((i,j),0) for i,j in ver}
    mb={}
    for x in testers:
        for y in testers:
            if x!=y: mb[x,y]=any(q in S and verdict(S[q])=='BARRED' for q in((x,y),(y,x)))
    def bent(x,j,y):   # rule 4: one tester from each side (mix), or the older form: at least one from the other side
        a,b=release[x]==release[j],release[y]==release[j]; return int(a==b) if mix else int(a and b)
    pr=set(prior); use0={i:sum(x==i for x,_ in prior) for i in testers}; opts={}
    for j in targets:   # every unbarred pair, with what it bends: rule 4 (nobody across the aisle), rule 3 (the two are barred from each other)
        el=[i for i in testers if i!=j and ver[i,j]!='BARRED' and (j,i) not in pr]
        opts[j]=sorted(((val[x,j]+val[y,j],x,y,bent(x,j,y),int(mb[x,y])) for x,y in itertools.combinations(el,2)),reverse=True)
    empty=[j for j in targets if not opts[j]]
    if empty: return None,[f'{j}: no two unbarred testers' for j in empty],ver,val
    n=len(targets); lo4=sum(all(o[3] for o in opts[j]) for j in targets); lo3=sum(all(o[4] for o in opts[j]) for j in targets)
    def run(cap,b4,b3):
        """Best assignment that bends rule 4 for at most b4 targets and rule 3 for at most b3."""
        op={j:[o for o in opts[j] if o[3]<=b4 and o[4]<=b3] for j in targets}
        if any(not o for o in op.values()) or sum(max(0,cap-use0[i]) for i in testers)<2*n: return None
        best=[-1e9,None]; use=dict(use0); pick={}; arcs=set()
        def go(left,tot,r4,r3):
            if not left: best[0]=tot; best[1]=dict(pick); return
            live={}; bound=tot
            for j in left:   # forward check: what each open target can still have
                q=[o for o in op[j] if use[o[1]]<cap and use[o[2]]<cap and o[3]<=r4 and o[4]<=r3 and (j,o[1]) not in arcs and (j,o[2]) not in arcs]
                if not q: return
                live[j]=q; bound+=q[0][0]
            if bound<=best[0]+1e-12: return
            if sum(all(o[3] for o in q) for q in live.values())>r4 or sum(all(o[4] for o in q) for q in live.values())>r3: return
            j=min(left,key=lambda x:len(live[x])); rest=[x for x in left if x!=j]; slack=bound-live[j][0][0]
            for v,x,y,f,g in live[j]:
                if slack+v<=best[0]+1e-12: break
                use[x]+=1; use[y]+=1; arcs.update(((x,j),(y,j))); pick[j]=(x,y); go(rest,tot+v,r4-f,r3-g)
                use[x]-=1; use[y]-=1; arcs.difference_update(((x,j),(y,j))); del pick[j]
        go(list(targets),0.0,b4,b3); return best[1]
    # bend as little as possible, in the order rule 4, rule 5, rule 3 (METHOD.md section 4); rules 1 and 2 never bend
    for b3 in range(lo3,n+1):
        for cap in range(load,n+len(prior)+1):
            for b4 in range(lo4,n+1):
                A=run(cap,b4,b3)
                if A:
                    note=[f'{j}: rule 4 bent' for j,(x,y) in A.items() if bent(x,j,y)]+[f'{j}: rule 3 bent' for j,(x,y) in A.items() if mb[x,y]]
                    if cap>load: note.append(f'cap raised to {cap}')
                    return A,note,ver,val
    return None,['no assignment without a swap'],ver,val

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument('--data',default=str(Path(__file__).resolve().parents[1]/'data')); ap.add_argument('--scores',default='scores.tsv')
    ap.add_argument('--runs',type=int,default=4000); ap.add_argument('--seed',type=int,default=20261223); ap.add_argument('--shift',default='',help='LAB:+1 or LAB:-1 moves every money tie and FATE score of LAB')
    ap.add_argument('--oldrule4',action='store_true'); ap.add_argument('--home',action='store_true',help='one point of FATE for every pair under the same home government'); ap.add_argument('--flat',action='store_true',help='draw every value of a range alike; default gives the base value half the draws'); ap.add_argument('--tag',default=''); a=ap.parse_args(argv); D=Path(a.data); labs=read(D/'labs.tsv'); L=[l['lab'] for l in labs]
    R1=[l['lab'] for l in labs if l['round']=='1']; R2=[l['lab'] for l in labs if l['round']=='2']
    home={l['lab']:l.get('home','') for l in labs}; MAY={l['lab'] for l in labs if l.get('tester','yes')!='no'}; rel={l['lab']:l['release'] for l in labs}; alt={l['lab']:l['release_alt'] for l in labs}; B={}; K={}
    sl,sd=(a.shift.split(':')[0],int(a.shift.split(':')[1])) if a.shift else ('',0)
    for r in read(D/a.scores):
        t=tuple(int(r[k]) for k in('lo','base','hi'))
        if not 0<=t[0]<=t[1]<=t[2]<=3: sys.exit(f'bad range {r}')
        if sl and sl in(r['tester'],r['target']) and r['var'] in MONEY+('FATE',): t=tuple(min(3,max(0,x+sd)) if (x or sd<0 or r['var']=='FATE') else 0 for x in t)   # a tie that does not exist is not invented
        if a.home and r['var']=='FATE' and home[r['tester']] and home[r['tester']]==home[r['target']]: t=tuple(min(3,x+1) for x in t)
        if r['var']=='SKILL': K[r['tester']]=t
        else: B[r['tester'],r['target'],r['var']]=t
    miss=[(i,j,v) for i in L for j in L if i!=j for v in PAIRVARS if (i,j,v) not in B]+[i for i in L if i not in K]
    if miss: sys.exit(f'{len(miss)} scores missing, first {miss[:5]}')
    P=[(i,j) for i in L for j in L if i!=j]
    def both(S,k,rl,w=None,bonus=None):
        E=[i for i in L if k[i]>=2 and i in MAY]; A,n1,_,_=solve(R1,E,rl,S,k,w,bonus=bonus,mix=not a.oldrule4)
        if not A: return None,None,n1
        if not R2: return A,None,n1
        arcs=[(i,j) for j,p in A.items() for i in p]; A2,n2,_,_=solve(R2,E,rl,S,k,w,bonus=bonus,prior=arcs,mix=not a.oldrule4); return A,A2,n1+['round 2: '+x for x in n2]
    draw=lambda x:rnd.choice(sorted(set(x))) if a.flat else rnd.choice((x[0],x[1],x[1],x[2]))
    S={p:{v:B[p[0],p[1],v][1] for v in PAIRVARS} for p in P}; k0={i:K[i][1] for i in L}; rnd=random.Random(a.seed); cnt={}; bar={}; ok=ok2=0; bent={}
    for _ in range(a.runs):
        w={x:rnd.uniform(.5,1.5) for x in('drive','skill','fate','money')}; SS={}
        for i,j in P:
            SS[i,j]={v:draw(B[i,j,v]) for v in PAIRVARS}
            if i>j:
                for v in('OWN','RIVAL','FEUD','FATE'):
                    if (j,i) in SS and B[i,j,v]==B[j,i,v]: SS[i,j][v]=SS[j,i][v]
        kk={i:draw(K[i]) for i in L}; rl={i:rnd.choice([rel[i],alt[i]]) for i in L}; jit={p:rnd.uniform(-1e-6,1e-6) for p in P}
        for p in P: bar[p]=bar.get(p,0)+(verdict(SS[p])=='BARRED')
        A,A2,n=both(SS,kk,rl,w,jit)
        if A:
            ok+=1
            for x in n: bent[x]=bent.get(x,0)+1
            for j,q in A.items():
                for i in q: cnt[i,j]=cnt.get((i,j),0)+1
        if A2:
            ok2+=1
            for j,q in A2.items():
                for i in q: cnt[i,j]=cnt.get((i,j),0)+1
    share={p:c/max(ok if p[1] in R1 else ok2,1) for p,c in cnt.items()}
    A,A2,note=both(S,k0,rel,bonus={p:1e-6*s for p,s in share.items()})
    if not A: sys.exit('no assignment: '+'; '.join(note))
    AA={**A,**(A2 or {})}; val={p:value(S[p],k0[p[0]]) for p in P}; lead={j:max(q,key=lambda i:(round(val[i,j],4),share.get((i,j),0))) for j,q in AA.items()}
    with open(D/f'pairs{a.tag}.tsv','w') as f:
        f.write('\t'.join(['tester','target','verdict','value',*PAIRVARS,'SKILL','role','share_of_runs','barred_share'])+'\n')
        for i,j in P:
            role='-' if j not in AA else 'lead' if lead[j]==i else 'second' if i in AA[j] else '-'
            f.write('\t'.join(map(str,[i,j,verdict(S[i,j]),round(val[i,j],2),*[S[i,j][v] for v in PAIRVARS],k0[i],role,round(share.get((i,j),0),3),round(bar.get((i,j),0)/max(a.runs,1),3)]))+'\n')
    with open(D/f'assignment{a.tag}.tsv','w') as f:
        f.write('round\ttarget\tlead\tsecond\tlead_value\tsecond_value\tlead_share\tsecond_share\n')
        for j in R1+[x for x in R2 if x in AA]:
            s=[i for i in AA[j] if i!=lead[j]][0]; f.write(f"{1 if j in R1 else 2}\t{j}\t{lead[j]}\t{s}\t{val[lead[j],j]:.1f}\t{val[s,j]:.1f}\t{share.get((lead[j],j),0):.2f}\t{share.get((s,j),0):.2f}\n")
    json.dump(dict(runs=a.runs,solved_round1=ok,solved_round2=ok2,seed=a.seed,notes=note,bent_in_shaken_runs={k:round(v/max(ok,1),3) for k,v in sorted(bent.items(),key=lambda x:-x[1])[:14]}),open(D/f'robustness{a.tag}.json','w'),indent=1)
    print(f'round 1 solved in {ok}, round 2 in {ok2} of {a.runs} shaken runs; base notes: {note or "none"}'); print(open(D/f'assignment{a.tag}.tsv').read())
if __name__=='__main__': main()
