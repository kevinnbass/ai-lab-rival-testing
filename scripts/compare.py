"""Agreement of three scorers on NEEDS, RIVAL, FEUD -> data/scores.tsv (base = median of three; range = every value any of them allowed or chose)."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE))
F=rd(R/'data/scores_first.tsv'); B=[]
for b in('b1','b2'):
    d={}
    for r in rd(R/f'scoring/{b}/scores.tsv'):
        k=(r['tester'],r['target'],r['var']); d[k]=r
        if r['var'] in('RIVAL','FEUD'): d[(k[1],k[0],k[2])]=r
    B.append(d)
J=('NEEDS','RIVAL','FEUD'); n={v:[0,0,0,0] for v in J}; diff=[]; out=[]
for r in F:
    if r['var'] in J:
        k=(r['tester'],r['target'],r['var']); q=[b[k] for b in B]; v=[int(r['base'])]+[int(x['base']) for x in q]
        if r['var']=='NEEDS' or k[0]<k[1]:
            c=n[r['var']]; c[0]+=1; c[1]+=v[0]==v[1]==v[2]; c[2]+=max(v)-min(v)<=1; c[3]+=max(v)-min(v)>=2
            if max(v)-min(v)>=2 or (v[0]!=v[1] and v[1]==v[2]): diff.append((k,v,r['basis'][:60],q[0]['reason'][:110],q[1]['reason'][:90]))
        lo=min([int(r['lo'])]+[int(x['lo']) for x in q]+v); hi=max([int(r['hi'])]+[int(x['hi']) for x in q]+v)
        r={**r,'lo':lo,'base':sorted(v)[1],'hi':hi}
    out.append(r)
# METHOD.md 1.2: models bought from another lab count as a need. Base = the value both blind scorers said they would give if models counted.
RULE={('Microsoft','OpenAI'):(2,3,3),('Microsoft','Anthropic'):(1,2,2),('Amazon','Anthropic'):(1,2,2),('Amazon','OpenAI'):(0,1,2),('Meta','Anthropic'):(1,2,2),('Meta','OpenAI'):(0,1,1),('SpaceX','OpenAI'):(0,1,2),
      ('Mistral','Nvidia'):(1,2,3),('Reflection','Google'):(1,1,2),('Mistral','Google'):(0,1,1)}   # the last one: supply fact s0 added after the blind scoring
for r in out:
    k=(r['tester'],r['target'])
    if r['var']=='NEEDS' and k in RULE: r['lo'],r['base'],r['hi']=RULE[k]; r['basis']+=' (ruling 1.2)'
with open(R/'data/scores.tsv','w') as f:
    f.write('tester\ttarget\tvar\tlo\tbase\thi\tbasis\tfacts\n'); [f.write('\t'.join(str(r[k]) for k in('tester','target','var','lo','base','hi','basis','facts'))+'\n') for r in out]
for v,c in n.items(): print(f'{v}: {c[0]} pairs, all three the same {c[1]} ({c[1]/c[0]:.0%}), within one step {c[2]} ({c[2]/c[0]:.0%}), two or more apart {c[3]}')
for d in diff: print(d)
