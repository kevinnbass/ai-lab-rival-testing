"""Merge the three scorers for the pairs with a China-based lab: NEEDS, RIVAL, FEUD = middle value, range = every value any of them allowed or chose -> data/wide/scores.tsv"""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]; W=R/'data/wide'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); J=('NEEDS','RIVAL','FEUD')
CH={r['lab'] for r in rd(W/'labs.tsv') if r['home']=='China'}; F=rd(W/'scores_first.tsv'); B=[]
for b in('b3','b4'):
    d={}
    for r in rd(R/f'scoring/{b}/scores.tsv'):
        assert 0<=int(r['lo'])<=int(r['base'])<=int(r['hi'])<=3,(b,r); k=(r['tester'],r['target'],r['var']); d[k]=r
        if r['var'] in('RIVAL','FEUD'): d[k[1],k[0],k[2]]=r
    B.append(d)
# wave 3 (METHOD.md 1.9): two fresh blind scorers replace the first two on Baidu, on every lab's need for Nvidia and on the pairs whose brief or facts were at fault
for b,old in zip(('b5','b6'),B):
    for r in rd(R/f'scoring/{b}/scores.tsv'):
        assert 0<=int(r['lo'])<=int(r['base'])<=int(r['hi'])<=3,(b,r); k=(r['tester'],r['target'],r['var']); old[k]=r
        if r['var'] in('RIVAL','FEUD'): old[k[1],k[0],k[2]]=r
NVD=lambda i:(i,'Nvidia','NEEDS')
FIX={NVD('Reflection'):((2,3,3),'says it trained on Nvidia chips; no other maker known','s1-016,s0-025'),NVD('Moonshot'):((2,2,3),'says it trained on Nvidia chips; runs its models on Chinese ones too','s1-001,s1-017,h4-031'),
NVD('MiniMax'):((1,2,3),'trained on Nvidia chips; runs its newest model on Huawei’s too','s1-003,s1-018,k2-042'),NVD('StepFun'):((2,3,3),'says it trained on Nvidia chips; no use of others stated by it','s1-002,s1-019'),NVD('OpenAI'):((2,2,3),'its training fleet runs on Nvidia; AMD racks in use too','h1-029,h1-030,s1-021'),NVD('Meta'):((2,2,3),'millions of GPUs; AMD racks and its own chips in use too','h3-072,s1-020,s1-022'),('Alibaba','OpenAI','NEEDS'):((0,0,1),'','k4-051,k2-057'),
NVD('Microsoft'):((2,2,3),'trains on Nvidia chips; runs its model on its own chip too','s1-008,s1-009'),NVD('Cohere'):((2,3,3),'says it trains all its models on Nvidia chips','s1-007'),NVD('Amazon'):((1,1,2),'buys them for its cloud; own chips in use','h3-033'),
('Tencent','OpenAI','NEEDS'):((0,1,1),'reported access for a unit in Singapore','s1-011'),('Tencent','Google','NEEDS'):((0,1,1),'reported access for a unit in Singapore','s1-012')}
n={v:[0]*4 for v in J}; diff=[]; out=[]
for r in F:
    if r['var'] in J and (CH&{r['tester'],r['target']} or (r['var']=='NEEDS' and r['target']=='Nvidia')):
        k=(r['tester'],r['target'],r['var']); q=[b[k] for b in B]; v=[int(r['base'])]+[int(x['base']) for x in q]; s=max(v)-min(v)
        if r['var']=='NEEDS' or k[0]<k[1]:
            c=n[r['var']]; c[0]+=1; c[1]+=s==0; c[2]+=s<=1; c[3]+=s>=2
            if s>=2 or (v[0]!=v[1]==v[2]): diff.append((s,k,v,r['basis'][:50],q[0]['reason'][:90],q[1]['reason'][:90]))
        r={**r,'lo':min([int(r['lo'])]+[int(x['lo']) for x in q]),'base':sorted(v)[1],'hi':max([int(r['hi'])]+[int(x['hi']) for x in q])}
        if r['facts']=='none': r['facts']=next((x['facts'] for x in q if x['facts'] not in('','none')),'none')
        if not r['basis'] and r['base']: r['basis']=next((x['reason'] for x in q if x['reason']),'')[:140]
    fx=FIX.get((r['tester'],r['target'],r['var']))   # METHOD.md 1.10 (1) and 1.11: evidence the blind fact files lacked, or one reading applied alike
    if fx: r={**r,**dict(zip(('lo','base','hi'),fx[0])),'basis':fx[1],'facts':fx[2]}
    out.append(r)
H='tester target var lo base hi basis facts'.split()
with open(W/'scores.tsv','w') as f:
    f.write('\t'.join(H)+'\n'); [f.write('\t'.join(str(r[h]).replace('\t',' ') for h in H)+'\n') for r in out]
for v,c in n.items(): print(f'{v}: {c[0]} pairs, all three the same {c[1]} ({c[1]/c[0]:.0%}), within one step {c[2]} ({c[2]/c[0]:.0%}), two or more apart {c[3]}')
print(len(diff),'where I stand alone or two steps apart'); [print(*d,sep=' | ') for d in sorted(diff,key=lambda d:(-d[0],d[1][2]))]
