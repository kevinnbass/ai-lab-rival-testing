"""Words of the two comprehensive maps, with every number taken from the data -> figure/all_text.json. python3 -I figure/all_text.py [DIR]"""
import csv,itertools,json,sys
from pathlib import Path
F=Path(__file__).resolve().parent; W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else F.parent/'data/all'; rd=lambda p:list(csv.DictReader(open(W/p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); L={l['lab']:l for l in rd('labs.tsv')}; CH=[l for l in L if L[l]['home']=='China']; WE=[l for l in L if l not in CH]
S={k:{(r['tester'],r['target'],r['var']):int(r[k]) for r in rd('scores.tsv')} for k in('base','hi')}
def bar(k,i,j): m=[S[k][i,j,v] for v in('OWN','PAID','NEEDS')]; return max(m)>=3 or sum(x>=2 for x in m)>=2
def count(k,P): return [(i,j) for a,b in P for i,j in((a,b),(b,a)) if bar(k,i,j)]
nn=lambda x:len({frozenset(y) for y in x}); C=itertools.combinations; west,china,across=list(C(WE,2)),list(C(CH,2)),[(a,b) for a in WE for b in CH]
Z={k:{n:count(k,P) for n,P in(('west',west),('china',china),('across',across))} for k in('base','hi')}; bw,bc,ba=(nn(Z['base'][k]) for k in('west','china','across')); hw,hc,ha=(nn(Z['hi'][k]) for k in('west','china','across'))
MODES=('west','full'); run={m:json.load(open(W/f'{m}_run.json')) for m in MODES}; st={m:rd(f'{m}_seats.tsv') for m in MODES}
one={m:[j for j in dict.fromkeys(s['target'] for s in st[m]) if len({s['kind'] for s in st[m] if s['target']==j})==1] for m in MODES}
join=lambda x:x[0] if len(x)==1 else ', '.join(x[:-1])+' and '+x[-1]; W_='no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
cap={m:next((int(n.split()[-1]) for n in run[m]['notes'] if n.startswith('cap')),3) for m in MODES}; idle={m:[l for l in run[m]['testers'] if not any(s['tester']==l for s in st[m])] for m in MODES}
def outs(m):
    op=[l for l in run[m]['testers'] if L[l]['release']=='open']; full=all(sum(s['tester']==l for s in st[m])==cap[m] for l in op); assert full or not one[m]   # the reason printed below
    g={k:[j for j in one[m] if {s['kind'] for s in st[m] if s['target']==j}=={k}] for k in('outsider','rival')}
    x=g['outsider']; assert not g['rival']; return f'{W_[len(x)].capitalize()} {"lab gets" if len(x)==1 else "labs get"} two outsiders, here {join(x)}, because the {W_[len(op)]} open labs fit to test have no seat left. ' if x else ''
nofit=lambda m:f'{join(idle[m])} {"is" if len(idle[m])==1 else "are"} fit to test but {"gets" if len(idle[m])==1 else "get"} no seat. ' if idle[m] else ''
weak={m:[l for l in(WE if m=='west' else L) if l not in run[m]['testers']] for m in MODES}
SK={r['tester']:int(r['lo']) for r in rd('scores.tsv') if r['var']=='SKILL'}
def sure(m): a=[l for l in run[m]['testers'] if SK[l]>=2]; return f'The bar for testers is low, two points of three: only {join(a)} clear it beyond doubt, the other {W_[len(run[m]["testers"])-len(a)]} on narrow, small or older tests. '
def other(m):   # single readings that would put another line-up ahead of the one drawn, beside those printed elsewhere
    lead=lambda k:next(float(r['result'].split(';')[0].split()[-1]) for r in rd('close_calls.tsv') if r['map']==m and r['read_the_other_way'].startswith(k) and r['result'].startswith('another line-up leads by'))
    return f'Some single readings would put another line-up ahead: Meta read as open, by {lead("Meta’s strongest"):g} points'+(f', or Anthropic’s own skill at its low reading, by {lead("SKILL of Anthropic"):g}' if m=='west' else f', or SenseTime and iFlytek read as direct rivals of the leading Chinese labs, by {lead("SenseTime and iFlytek"):g}')+'. '
def wrap(t,n=172):
    o=['']
    for w in t.split():
        if len(o[-1])+len(w)+1>n: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    return o
acc=[c for c in('DeepSeek','Moonshot','MiniMax','Alibaba','Z.ai','Xiaomi','SenseTime') if c in CH]; assert len(acc)==6+('SenseTime' in CH)
money=''
cust=[s['tester'] for s in st['west'] if s['target']=='Nvidia']; assert all(S['base'][c,'Nvidia','NEEDS']>=1 for c in cust),cust
box='White box, open: its strongest model’s weights are public, so it can be tested today without its maker'
def ties(m): r=run[m]; return f'Many line-ups tie for the top score: {r["fixed"]} of the {r["seats"]} seats are the same in all, and pale ones could go to another lab. Of the ties, this one stays closest to our first proposal, for the eight signers of the White House accord, and keeps {r["kept_from_first_proposal"]} of its 16 pairings. '
common='Substitutes are ranked by score alone, without labs the target itself tests or money bars from both its testers: one may first have to give up a seat or fit neither, and a pale seat may go to a lab not listed. Barred lists name only labs fit to test, and a lab barred from testing another may still be tested by it. '
nofig=lambda m:join([l for l in('Apple','IBM','Huawei','Ant Group','JD.com','Thinking Machines') if l in(WE if m=='west' else L)])   # METHOD.md 2.1 (2)(iii), 2.5
entry=lambda m:f'In: every lab with its own general language model, a new one within a year, and a top-twelve place on the Artificial Analysis index or about $1 billion a year for AI ({nofig(m)}: likely, no AI figure printed{"; for SenseTime and iFlytek all research is counted as AI" if m=="full" else ""}). '
at=[s['target'] for s in st['full'] if s['tester']=='Anthropic']; n6=sum(x in acc for x in at); by=[s['tester'] for s in st['full'] if s['target']=='Anthropic']; b6=sum(x in acc for x in by); alltest=f', which counts here as a feud; it is drawn testing {W_[n6]} of them and tested by {W_[b6]}'; alltest=alltest if n6 and b6 else ', which counts here as a feud'
ZF=next(r['result'] for r in rd('close_calls.tsv') if r['map']=='full' and r['read_the_other_way'].startswith('Anthropic’s accusations')); alltest+='; without that feud the line-up drawn would still have the top score' if ZF=='keeps the top score' else f'; without that feud another line-up would lead by {float(ZF.split()[-1]):g} points'
T={'all_full_dec25':dict(title=f'Who should test whom: {len(L)} labs, China’s included',
 sub=[f'Two testers for each lab, with substitutes. Money rules out {ba} of the {len(across)} pairings between Western and',f'Chinese labs, {bw} of the {len(west)} among Western labs and {bc} of the {len(china)} among Chinese ones.'],
 foot=wrap(f'{entry("full")}{box}, though Tencent’s license may limit publishing tests and Amazon’s may bar jailbreaks. Black box: closed. For closed models the map shows motive, not permission: Anthropic bars companies owned from China, and OpenAI does not list China as served. The US has put Huawei, iFlytek, Z.ai and a unit of SenseTime on its Entity List. A lab tests at most {W_[cap["full"]]} others; {len(weak["full"])} of the {len(L)} are not yet fit to test. {sure("full")}{nofit("full")}{ties("full")}{other("full")}{outs("full")}{common}With every doubtful score read at its worst, money rules out {ha}, {hw} and {hc}. Money ties of private companies often go undisclosed. Sources: filings, labs’ reports, press to Dec. 24, 2026. Scored and checked with Claude, by Anthropic, a lab on this map that has publicly accused {W_[len(acc)]} of these {W_[len(CH)]} Chinese labs of copying its models{alltest}. In July Moonshot denied the White House’s charge that its Kimi K3 is such a copy.',175)),
'all_west_dec25':dict(title=f'Who should test whom: {W_[len(WE)]} Western labs',
 sub=['Every American, Canadian and European lab that passes one entry test, placed at once. Each gets',f'two testers, with substitutes. Money rules out {bw} of their {len(west)} possible pairings.'],
 foot=wrap(f'{entry("west")}{box}, though Amazon’s license may bar jailbreaks. Black box: closed. For closed models the map shows motive, not permission: the maker may have to agree. A lab tests at most {W_[cap["west"]]} others; {join(weak["west"])} {"is" if len(weak["west"])==1 else "are"} not yet fit to test. {sure("west")}{nofit("west")}{ties("west")}{other("west")}{outs("west")}{common}Nvidia’s two testers, {join(cust)}, both use its chips{money}. With every doubtful score read at its worst, money rules out {hw}. Sources: filings, court records, labs’ reports, press to Dec. 24, 2026. Scored and checked with Claude, by Anthropic, one of the labs on this map.'))}
(F/'all_text.json').write_text(json.dumps(T,ensure_ascii=False,indent=1)); [print(k,v['title'],*v['sub'],*v['foot'],sep='\n  ') for k,v in T.items()]; print('across, barred:',Z['base']['across'])
