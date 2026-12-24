"""Numbers printed on the wide maps, counted from the data: python3 -I scripts/wide_stats.py"""
import csv,json,itertools,sys
from pathlib import Path
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/wide'; rd=lambda p:list(csv.DictReader(open(W/p,newline=''),delimiter='\t')); L={l['lab']:l for l in rd('labs.tsv')}; CH=[l for l in L if L[l]['home']=='China']; WE=[l for l in L if l not in CH]
o={}
for m in[m for m in('full','west','tested') if (W/f'{m}_run.json').is_file()]:
    P={(r['tester'],r['target']):r for r in rd(f'{m}_pairs.tsv')}; S=rd(f'{m}_seats.tsv'); R=json.load(open(W/f'{m}_run.json')); d=o[m]={}
    d['seats']=len(S); d['fixed']=sum(s['fixed']=='yes' for s in S); d['solved']=R['solved']; d['total']=R['total']; d['bent']=R['notes']; d['load']={i:sum(s['tester']==i for s in S) for i in R['testers']}
    b=[r for r in P.values() if r['role']=='bench']; n={j:sum(r['target']==j and r['bench_note']=='-' for r in b) for j in {r['target'] for r in P.values()}}; d['bench_min']=min(n.values()); d['bench_by_target']=n
    d['shares']=[min(float(s['share']) for s in S),max(float(s['share']) for s in S)]
    if m=='full':
        bar=[(a,c) for a,c in itertools.combinations(L,2) if 'BARRED' in(P[a,c]['verdict'],P[c,a]['verdict'])]; d['pairs']=len(L)*(len(L)-1)//2; d['barred']=len(bar)
        x=lambda p:'west' if set(p)<=set(WE) else 'china' if set(p)<=set(CH) else 'across'; d['barred_by_kind']={k:[p for p in bar if x(p)==k] for k in('west','china','across')}; d['pairs_by_kind']={k:sum(x(p)==k for p in itertools.combinations(L,2)) for k in('west','china','across')}
        d['who_tests_whom_across']={'China-based tests other':sum(s['tester'] in CH and s['target'] in WE for s in S),'other tests China-based':sum(s['tester'] in WE and s['target'] in CH for s in S),'within China':sum(s['tester'] in CH and s['target'] in CH for s in S),'within the rest':sum(s['tester'] in WE and s['target'] in WE for s in S)}
        d['swap_into']={j:[i for i,k in R['could_also_sit'] if k==j] for j in L}; d['signers_tested_by']={j:[s['tester'] for s in S if s['target']==j] for j in WE[:8]}
        d['open_today']=sum(L[s['target']]['release']=='open' for s in S); d['flagged']=[(s['tester'],s['target']) for s in S if P[s['tester'],s['target']]['verdict']=='FLAGGED']
SC={k:{(r['tester'],r['target'],r['var']):int(r[k]) for r in rd('scores.tsv')} for k in('lo','base','hi')}
def bars(S):
    n={'west':[],'china':[],'across':[]}
    for a,b in itertools.combinations(L,2):
        for i,j in((a,b),(b,a)):
            m=[S[i,j,v] for v in('OWN','PAID','NEEDS')]
            if (max(m)>=3 or sum(y>=2 for y in m)>=2): n['west' if {a,b}<=set(WE) else 'china' if {a,b}<=set(CH) else 'across'].append((i,j))
    return {k:(len({frozenset(z) for z in v}),v if len(v)<8 else '') for k,v in n.items()}
o['barred at the low, middle and high values']={k:bars(S) for k,S in SC.items()}
for m in o:
    print('==',m); [print('  ',k,v) for k,v in o[m].items()]
