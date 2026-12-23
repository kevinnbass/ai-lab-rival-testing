"""Counts the money map again, out of the tables of this folder. Needs nothing but Python 3.
  python3 -IB build/count.py --check    the rule on every score, the ten pairs, the page and the card held against them. Last line: count: PASS
  python3 -IB build/count.py --shake    draws every uncertain score 10,000 times and prints how often each pair is barred
  python3 -IB build/count.py --faults   puts a mistake into the tables in memory, one after the other, and must see each of them"""
import copy,csv,html,itertools,random,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent
def read(n):
    with open(H/n,encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def cut(p): return 3 if p>=10 else 2 if p>=1 else 1 if p>0 else 0          # percent of a stake, or of the tester's revenue
def barred(v): return max(v)==3 or sum(x>=2 for x in v)>=2                 # one tie of 3, or two ties of 2 or more
def count(T,page=True):
    bad=[]; say=lambda ok,t: ok or bad.append(t)
    S,P,Q,F,L=(T[n] for n in ('scores','pairs','ten_ties','facts','labs')); labs=sorted(x['lab'] for x in L)
    say(len(labs)==8,'eight labs'); V={}
    for s in S:
        V.setdefault((s['tester'],s['target']),{})[s['what']]=int(s['score']); say(0<=int(s['low'])<=int(s['score'])<=int(s['high'])<=3,'range '+s['tester']+s['target']+s['what'])
        if s['percent_that_decides']: say(cut(float(s['percent_that_decides']))==int(s['score']),f"cut-off {s['tester']} {s['target']} {s['what']}")
        for f in s['facts'].split(): say(f in F,'no such fact '+f)
    say(set(V)==set(itertools.permutations(labs,2)) and all(set(v)=={'OWN','PAID','NEEDS'} for v in V.values()),'56 directions with three scores each')
    say(all(V[a,b]['OWN']==V[b,a]['OWN'] for a,b in V),'a stake counts for both sides')
    B={k:barred(list(v.values())) for k,v in V.items()}; pairs=[p for p in itertools.combinations(labs,2)]; ten=[p for p in pairs if B[p] or B[p[::-1]]]
    say({(p['lab_1'],p['lab_2']):(p['lab_1_tests_lab_2'],p['lab_2_tests_lab_1'],p['money_in_the_way']) for p in P}=={p:tuple('barred' if x else 'may test' for x in (B[p],B[p[::-1]]))+('yes' if p in ten else 'no',) for p in pairs},'pairs.tsv is not what the rule gives')
    say(sorted({(q['lab_1'],q['lab_2']) for q in Q})==ten,'ten_ties.tsv has other pairs')
    for q in Q:
        f=F.get(q['fact'],{}); say(f.get('words_of_the_source')==q['words_of_the_source'] and f.get('address')==q['address'] and q['address'].startswith('https://') and q['words_of_the_source'],'the source of '+q['fact'])
        a,b=q['lab_1'],q['lab_2']; say(q['what_it_bars']==('neither may test the other' if B[a,b] and B[b,a] else f'{a} may not test {b}' if B[a,b] else f'{b} may not test {a}'),'direction '+a+b)
    n=lambda lab:sum(lab in p for p in ten); testers=sorted(a for a,b in B if b=='Anthropic' and B[a,b])
    if page:
        R=(H/'README.md').read_text(encoding='utf-8'); C=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',(H/'build/card.html').read_text(encoding='utf-8').split('</style>')[1]))).replace('\u2019',"'")
        W=dict(enumerate('none one two three four five six seven eight nine ten eleven twelve'.split()))
        for t in (f'{len(ten)} of the {len(pairs)} pairs',f'Anthropic is in {W[n("Anthropic")]} of them',f'OpenAI is in {W[n("OpenAI")]}',f'SpaceX in {W[n("SpaceX")]}',f'Meta in {W[n("Meta")]}',f'{W[len(testers)].capitalize()} labs may not test Anthropic: '+', '.join(testers[:-1])+' and '+testers[-1]): say(t in R,'the page does not say: '+t)
        say(f'Money spoils {W[len(ten)]} of the {len(pairs)} possible pairings' in C and f'Anthropic is tied to {W[n("Anthropic")]} of the other seven, Meta to {W[n("Meta")]}' in C,'title of the card')
        for q in Q: say(q['the_tie_as_on_the_card'].replace(' ','') in C.replace(' ',''),'the card says something else on '+q['lab_1']+' and '+q['lab_2'])
        dark=lambda x:re.search(r'<rect [^>]*fill="(#[0-9a-f]+)"[^>]*/><text [^>]*text-anchor="middle" >'+x+'<',(H/'build/card.html').read_text(encoding='utf-8'))[1]=='#141413'
        for l in L: say(dark(l['lab'])==(l['strongest_model']=='closed'),'color of '+l['lab'])
    return bad,ten,n,testers,V
def tables(): T={n:read(f'tables/{n}.tsv') for n in ('scores','pairs','ten_ties','facts','labs')}; T['facts']={f['fact']:f for f in T['facts']}; return T
def shake(runs=10000,seed=20261223):
    T=tables(); r=random.Random(seed); K={}
    for s in T['scores']: K.setdefault((s['tester'],s['target']),[]).append((int(s['low']),int(s['score']),int(s['high'])))
    D={k:0 for k in K}; hist={}
    for _ in range(runs):
        b={k:barred([r.choice((lo,x,x,hi)) for lo,x,hi in v]) for k,v in K.items()}
        for k,v in b.items(): D[k]+=v
        c=sum(b[p] or b[p[::-1]] for p in itertools.combinations(sorted({a for a,_ in K}),2)); hist[c]=hist.get(c,0)+1
    return {k:v/runs for k,v in D.items()},hist
if __name__=='__main__':
    a=sys.argv[1:] or ['--check']
    if a[0]=='--check':
        bad,ten,n,testers,V=count(tables()); print(len(ten),'of 28 pairs have money in the way:',', '.join(' and '.join(p) for p in ten)); print('Anthropic is in',n('Anthropic'),'of them, Meta in',n('Meta')); [print('WRONG',b) for b in bad]; print('count:','FAIL' if bad else 'PASS'); sys.exit(bool(bad))
    if a[0]=='--shake':
        D,h=shake(); [print(f'{x:.2f}  {a} as the tester of {b}') for (a,b),x in sorted(D.items(),key=lambda z:-z[1]) if x]; print('pairs with money in the way, by the share of runs:',{k:round(v/10000,3) for k,v in sorted(h.items())})
    if a[0]=='--faults':
        T=tables(); seen=0; tries=[]
        def one(f): x=copy.deepcopy(T); f(x); tries.append(bool(count(x)[0]))
        def st(a,b,w,v): return lambda x:[s.update(score=v,low='0',high='3') for s in x['scores'] if (s['tester'],s['target'],s['what'])==(a,b,w)]
        one(st('Amazon','Anthropic','OWN','1')); one(st('SpaceX','Anthropic','PAID','2')); one(st('Meta','Nvidia','NEEDS','3')); one(st('Google','SpaceX','OWN','1')); one(st('OpenAI','Google','NEEDS','3'))
        one(lambda x:x['pairs'].pop()); one(lambda x:x['pairs'][0].update(money_in_the_way='no')); one(lambda x:x['ten_ties'].pop(0) and [x['ten_ties'].remove(q) for q in list(x['ten_ties']) if (q['lab_1'],q['lab_2'])==('Anthropic','Google')])
        one(lambda x:x['ten_ties'][0].update(words_of_the_source='another sentence')); one(lambda x:x['ten_ties'][0].update(the_tie_as_on_the_card='Google owns 14.3% of Anthropic.')); one(lambda x:x['facts'].pop(x['ten_ties'][3]['fact'])); one(lambda x:x['labs'][0].update(strongest_model='closed')); one(lambda x:x['scores'].pop()); one(lambda x:[s.update(percent_that_decides='9.6') for s in x['scores'] if s['percent_that_decides']=='14.6'])
        print(sum(tries),'of',len(tries),'planted mistakes seen'); print('faults:','PASS' if all(tries) and not count(T)[0] else 'FAIL'); sys.exit(not all(tries))
