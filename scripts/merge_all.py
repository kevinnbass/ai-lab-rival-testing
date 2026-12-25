"""The larger maps (METHOD.md 2.0, 2.1): old pairs from data/wide/scores.tsv, pairs with an added lab from three blind scorers (scoring/b7, b8, b9), middle value, widest range -> data/all/labs.tsv, scores.tsv"""
import csv,itertools,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; A=R/'data/all'; A.mkdir(exist_ok=True); rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); H='tester target var lo base hi basis facts'.split()
old=rd(R/'data/wide/scores.tsv'); OL=rd(R/'data/wide/labs.tsv'); N1=json.load(open(R/'data/all_new_labs.json')); N2=json.load(open(R/'data/all_new_labs2.json')) if (R/'data/all_new_labs2.json').is_file() else {}; NEW={**N1,**N2}   # lab -> release, release_alt, home, pledge, joint; N2 = the two labs of METHOD.md 2.5 (5), scored by b10 to b12
B=[]
for b,c in(('b7','b10'),('b8','b11'),('b9','b12')):   # the first scorer of each wave, the second, the third
    d={}
    for r in rd(R/f'scoring/{b}/scores.tsv')+(rd(R/f'scoring/{c}/scores.tsv') if N2 else []):
        t=tuple(int(r[k]) for k in('lo','base','hi')); assert 0<=t[0]<=t[1]<=t[2]<=3,(b,r); k=(r['tester'],r['target'],r['var']); assert k not in d or k[2] in('OWN','RIVAL','FEUD'),(b,k); d[k]=(t,r['reason'],r['facts'])
        if r['var'] in('OWN','RIVAL','FEUD'): d[k[1],k[0],k[2]]=d[k]
    B.append(d)
def mid(k):
    v=[d[k] for d in B]; b=sorted(x[0][1] for x in v)[1]; near=next(x for x in v if x[0][1]==b); return (min(x[0][0] for x in v),b,max(x[0][2] for x in v),near[1][:150].replace('\t',' ') if b or near[0][2] else '',near[2] or 'none')
OLDL=[l['lab'] for l in OL]; L=OLDL+list(NEW); n={}; diff=[]; rows=[]
FMF={'OpenAI','Anthropic','Google','SpaceX','Meta','Microsoft','Amazon','Nvidia'}; PLEDGE={'Alibaba','ByteDance','DeepSeek','MiniMax','Tencent','Z.ai','Baidu'}|{l for l,x in NEW.items() if x['pledge']==1}; PMAY={l for l,x in NEW.items() if x['pledge']==.5}|{'Moonshot','StepFun','Xiaomi'}
rel={**{l['lab']:l['release'] for l in OL},**{l:x['release'] for l,x in NEW.items()}}; alt={**{l['lab']:l['release_alt'] for l in OL},**{l:x['release_alt'] for l,x in NEW.items()},'Baidu':'closed'}; home={**{l['lab']:l['home'] for l in OL},**{l:x['home'] for l,x in NEW.items()}}
JOINT={frozenset(k.split('|')):tuple(v) for x in NEW.values() for k,v in x.get('joint',{}).items()}
J7=R/'data/all_joint_wave7.json'
if J7.is_file(): JOINT.update({frozenset(k.split('|')):tuple(v) for k,v in json.load(open(J7)).items()})   # METHOD.md 2.12
RE={('Z.ai','Tencent','NEEDS'),('Z.ai','Alibaba','NEEDS'),('Tencent','Z.ai','PAID'),('Alibaba','Z.ai','PAID')}   # scored again on facts n7
for r in old:
    k=(r['tester'],r['target'],r['var'])
    if k in RE: lo,b,hi,w,f=mid(k); r={**r,'lo':lo,'base':b,'hi':hi,'basis':w,'facts':f}
    if r['var']=='FATE' and 'Baidu' in k[:2]:   # METHOD.md 2.13 (2), 2.14 (4)
        o=rel[k[0] if k[1]=='Baidu' else k[1]]; r={**r,'lo':max(0,int(r['lo'])-(o=='open')),'hi':min(3,int(r['hi'])+(o=='closed'))}
    rows.append(r)
def add(i,j,v,t): rows.append(dict(zip(H,(i,j,v,*t))))
def count(k):
    v=[d[k][0][1] for d in B]; c=n.setdefault(k[2],[0,0,0]); c[0]+=1; c[1]+=len(set(v))==1; c[2]+=max(v)-min(v)>=2
    if max(v)-min(v)>=2: diff.append((k,v,[d[k][1][:80] for d in B]))
for i in NEW: add(i,'-','SKILL',mid((i,'-','SKILL'))); count((i,'-','SKILL'))
for i in L:
    for j in L:
        if i==j or (i in OLDL and j in OLDL): continue
        for v in('OWN','PAID','NEEDS','RIVAL','FEUD'):
            add(i,j,v,mid((i,j,v)))
            if v in('PAID','NEEDS') or i<j: count((i,j,v))
        a=int(rel[i]==rel[j]); free=any(rel[x]!=alt[x] for x in(i,j)); b=int((i in FMF and j in FMF) or (i in PLEDGE and j in PLEDGE)); may=int(not b and i in PLEDGE|PMAY and j in PLEDGE|PMAY); c=JOINT.get(frozenset((i,j)),(0,0,0))
        add(i,j,'FATE',((0 if free else a)+(0 if 'DeepSeek' in(i,j) else b)+c[0],a+b+c[1],min(3,(1 if free else a)+b+may+c[2]),'; '.join(x for x,y in(('same release',a),('same safety body or pledge',b),('joint programme',c[1])) if y),'n1 to n7' if c[2] else 'none'))
with open(A/'scores.tsv','w') as f: f.write('\t'.join(H)+'\n'); [f.write('\t'.join(str(r[h]) for h in H)+'\n') for r in rows]
for b,d in zip(('b7','b8','b9'),B):   # the same table with this one scorer's values for every pair scored in this wave
    with open(A/f'scores_{b}.tsv','w') as f:
        f.write('\t'.join(H)+'\n')
        for r in rows:
            k=(r['tester'],r['target'],r['var'])
            if k in d and (k in RE or not(k[0] in OLDL and k[1] in OLDL+['-'])): r={**r,**dict(zip(('lo','base','hi'),d[k][0]))}
            f.write('\t'.join(str(r[h]) for h in H)+'\n')
sk={r['tester']:r['base'] for r in rows if r['var']=='SKILL'}
with open(A/'labs.tsv','w') as f:
    f.write('lab\trelease\trelease_alt\tround\tskill\thome\n')
    for l in L: f.write('\t'.join(map(str,(l,rel[l],alt[l],1,sk[l],home[l])))+'\n')
need={(i,j,v) for i in L for j in L if i!=j for v in('OWN','PAID','NEEDS','FATE','RIVAL','FEUD')}; have={(r['tester'],r['target'],r['var']) for r in rows}; assert need<=have,list(need-have)[:5]
print(len(L),'labs,',len(rows),'scores'); [print(v,f'{c[0]} scored, all three the same {c[1]} ({c[1]/c[0]:.0%}), two or more apart {c[2]}') for v,c in n.items()]; [print(*d,sep=' | ') for d in diff]; print('SKILL of added labs',{l:sk[l] for l in NEW})
