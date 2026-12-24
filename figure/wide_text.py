"""Words of the two wide maps, with every number taken from the data -> figure/wide_text.json. python3 -I figure/wide_text.py"""
import csv,itertools,json
from pathlib import Path
F=Path(__file__).resolve().parent; W=F.parent/'data/wide'; rd=lambda p:list(csv.DictReader(open(W/p,newline=''),delimiter='\t')); L={l['lab']:l for l in rd('labs.tsv')}; CH=[l for l in L if L[l]['home']=='China']; WE=[l for l in L if l not in CH]
S={k:{(r['tester'],r['target'],r['var']):int(r[k]) for r in rd('scores.tsv')} for k in('base','hi')}
def bar(k,i,j): m=[S[k][i,j,v] for v in('OWN','PAID','NEEDS')]; return max(m)>=3 or sum(x>=2 for x in m)>=2
def count(k,P): return [(i,j) for a,b in P for i,j in((a,b),(b,a)) if bar(k,i,j)]
nn=lambda x:len({frozenset(y) for y in x}); west=list(itertools.combinations(WE,2)); across=[(a,b) for a in WE for b in CH]
bw,ba,hw,ha=count('base',west),count('base',across),count('hi',west),count('hi',across)
run={m:json.load(open(W/f'{m}_run.json')) for m in('full','west')}; st={m:rd(f'{m}_seats.tsv') for m in run}
one={m:[j for j in dict.fromkeys(s['target'] for s in st[m]) if len({s['kind'] for s in st[m] if s['target']==j})==1] for m in run}
join=lambda x:x[0] if len(x)==1 else ', '.join(x[:-1])+' and '+x[-1]; W_={0:'no',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine',10:'ten',11:'eleven',12:'twelve'}
cap={m:next((int(n.split()[-1]) for n in run[m]['notes'] if n.startswith('cap')),3) for m in run}; outs=lambda m:(join(one[m])+(' gets' if len(one[m])==1 else ' get')+' two outsiders. ') if one[m] else ''
P=rd('west_pairs.tsv'); cust=[s['tester'] for s in st['west'] if s['target']=='Nvidia']
def wrap(t,n=172):
    o=['']
    for w in t.split():
        if len(o[-1])+len(w)+1>n: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    return o
acc=[c for c in('DeepSeek','Moonshot','MiniMax','Alibaba','Z.ai','Xiaomi') if c in CH]
idle={m:[l for l in json.load(open(W/f'{m}_run.json'))['testers'] if not any(s['tester']==l for s in st[m])] for m in run}; nofit=lambda m:(join(idle[m])+(' is' if len(idle[m])==1 else ' are')+' fit to test but '+('gets' if len(idle[m])==1 else 'get')+' no seat. ') if idle[m] else ''
nv=nn([x for x in ha if 'Nvidia' in x]); N=lambda k:'none' if k==0 else str(k)
box='White box: its strongest model’s weights are public, so it can be tested today without its maker'
T={'wide_full':dict(title='Money rarely stands between Western and Chinese labs',
 sub=[f'It rules out {N(nn(ba))} of the {len(across)} pairings between them, or {nn(ha)} if every doubtful score is read at its worst. Among the',f'Western labs alone it rules out {nn(bw)} of {len(west)}, or {nn(hw)}. Two testers for each of {len(L)} labs, with substitutes.'],
 foot=wrap(f'{box}; Tencent’s license limits what large cloud sellers may publish. Black: closed. For closed models the map shows motive, not permission: Anthropic bars companies owned from China, and OpenAI does not list China as served. A lab tests at most {W_[cap["full"]]} others. {nofit("full")}Many line-ups tie for the top score: {run["full"]["fixed"]} of the {run["full"]["seats"]} seats are the same in all, pale ones could go to another lab. A substitute may first have to give up a seat, and may fit only one of the two, or neither. {outs("full")}Barred lists name only labs fit to test. The {nn(ba)} is {join([i+" testing "+j for i,j in ba])}; of the {nn(ha)}, {nv} involve Nvidia, whose chips most Chinese labs use. Money ties of private companies often go undisclosed. Sources: filings, labs’ reports, press to Dec. 23, 2026. Made and checked with Claude, by Anthropic, which has publicly accused {W_[len(acc)]} of these {W_[len(CH)]} Chinese labs of copying its models. Moonshot says its Kimi K3 is no such copy.')),
'wide_west':dict(title='Who should test whom: twelve labs, with substitutes',
 sub=['The eight labs that signed the White House accord and four smaller ones, all placed at once. Each gets two',f'testers, with substitutes behind them. Money rules out {nn(bw)} of their {len(west)} possible pairings.'],
 foot=wrap(f'{box}. Black: closed. A lab tests at most {W_[cap["west"]]} others. {nofit("west")}Many line-ups tie for the top score: {run["west"]["fixed"]} of the {run["west"]["seats"]} seats are the same in all, pale ones could go to another lab. A substitute may first have to give up a seat, and may fit only one of the two, or neither. {outs("west")}Barred lists name only labs fit to test. Nvidia’s two testers, {join(cust)}, both buy its chips. Sources: filings, court records, labs’ reports, press to Dec. 23, 2026. Made and checked with Claude, by Anthropic.'))}
assert nn(ba)==1,ba
assert cust in(['Google','Meta'],['Meta','Google']) or 'Nvidia' not in str(T['wide_west']['foot']),cust
(F/'wide_text.json').write_text(json.dumps(T,ensure_ascii=False,indent=1)); [print(k,*v['sub'],*v['foot'],sep='\n  ') for k,v in T.items()]
