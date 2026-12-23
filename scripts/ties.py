"""Every round-1 assignment that ties for the best total: how many, and which seats differ. Exhaustive, independent of solve.py's search. Writes data/ties.json."""
import csv,itertools,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; rd=lambda p:list(csv.DictReader(open(R/p,newline=''),delimiter='\t'))
P={(r['tester'],r['target']):r for r in rd('data/pairs.tsv')}; L={l['lab']:l for l in rd('data/labs.tsv')}
T=[l for l in L if L[l]['round']=='1']; E=[l for l in L if int(L[l]['skill'])>=2]; bar=lambda a,b:any(q in P and P[q]['verdict']=='BARRED' for q in((a,b),(b,a)))
O={}
for j in T:
    c=[(float(P[a,j]['value'])+float(P[b,j]['value']),a,b) for a,b in itertools.combinations(E,2) if j not in(a,b) and P[a,j]['verdict']!='BARRED'!=P[b,j]['verdict'] and not bar(a,b)]
    mixed=[x for x in c if (L[x[1]]['release']==L[j]['release'])!=(L[x[2]]['release']==L[j]['release'])]; O[j]=sorted(mixed or c,reverse=True)
order=sorted(T,key=lambda j:len(O[j])); top=[0]*(len(T)+1)
for k in range(len(T)-1,-1,-1): top[k]=top[k+1]+O[order[k]][0][0]
best=[-1e9]; sols=[]
def go(k,tot,use,arcs,pick):
    if tot+top[k]<best[0]-1e-9: return
    if k==len(T):
        if tot>best[0]+1e-9: best[0]=tot; sols.clear()
        sols.append(dict(pick)); return
    j=order[k]
    for v,a,b in O[j]:
        if tot+v+top[k+1]<best[0]-1e-9: break
        if use.get(a,0)<3 and use.get(b,0)<3 and (j,a) not in arcs and (j,b) not in arcs:
            go(k+1,tot+v,{**use,a:use.get(a,0)+1,b:use.get(b,0)+1},arcs|{(a,j),(b,j)},{**pick,j:frozenset((a,b))})
go(0,0,{},frozenset(),{})
A={r['target']:{r['lead'],r['second']} for r in rd('data/assignment.tsv') if r['round']=='1'}; assert A in [{k:set(v) for k,v in s.items()} for s in sols],'the stored assignment is not among the best'
fixed=sorted((i,j) for j in T for i in A[j] if all(i in s[j] for s in sols)); loose={j:sorted(set().union(*[s[j] for s in sols])-{i for i,k in fixed if k==j}) for j in T}
out=dict(best_total=best[0],ties=len(sols),fixed_seats=[list(x) for x in fixed],open_seats={j:v for j,v in loose.items() if v}); json.dump(out,open(R/'data/ties.json','w'),indent=1); print(json.dumps(out))
