"""First scorer's scores for the pairs with a China-based lab (METHOD.md 1.6) -> data/wide/scores_first.tsv, labs.tsv. Pairs without one are copied from data/scores.tsv.
Everything not listed is 0 with no fact found. (lo,base,hi, fact ids, reason)."""
import csv,itertools
from pathlib import Path
R=Path(__file__).resolve().parents[1]; W=R/'data/wide'; rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE))
O,A,G,X,M,MS,AZ,N,MI,C,T,RE='OpenAI','Anthropic','Google','SpaceX','Meta','Microsoft','Amazon','Nvidia','Mistral','Cohere','Thinking Machines','Reflection'
D,K,Q,MM,Z,ST,TC,B,XI,BA='DeepSeek','Moonshot','Alibaba','MiniMax','Z.ai','StepFun','Tencent','ByteDance','Xiaomi','Baidu'
WEST=[O,A,G,X,M,MS,AZ,N,MI,C,T,RE]; CH=[D,K,Q,MM,Z,ST,TC,B,XI,BA]; five=[D,K,Q,MM,Z]
OPEN={D,K,Z,TC,XI,BA}; ALT={MM:'open',ST:'open'}; PLEDGE={Q,B,D,MM,TC,Z,BA}
OWN={(Q,MM):(3,3,3,'h4-001,k3-006','11.36% in Aug. 2026'),(Q,K):(2,3,3,'h4-016','36% bought by March 2024; today’s share unknown'),(Q,Z):(0,1,2,'k3-002,k3-003,h4-007','only through its affiliate Ant Group, about 3.7%'),
(TC,MM):(2,2,2,'k3-005,h4-003','2.58%'),(TC,Z):(2,2,2,'k3-001,h4-006','1.49%'),(TC,D):(2,2,2,'h4-010,h4-011,k3-007','about 4% through two partnerships'),(TC,K):(1,2,3,'h4-017','a shareholder, size undisclosed'),(TC,ST):(1,2,3,'h4-021,k3-011','a shareholder, size undisclosed'),(XI,Z):(0,0,1,'h4-008,k3-004','its founder is named as a holder, not the company'),(Q,ST):(0,0,1,'k3-012','')}
PAID={ # (tester who is paid, target who pays)
(Q,MM):(1,1,1,'h4-026,h4-038','about 0.1% of its yearly revenue'),(MM,Q):(1,1,1,'h4-029,h4-039','about 0.4% of its yearly revenue'),(Q,K):(1,1,2,'h4-031,k3-019','a cloud customer, sum undisclosed'),(K,Q):(1,1,2,'k3-020','a share of usage revenue, undisclosed'),(Q,Z):(1,1,2,'k3-018','a cloud customer, sum undisclosed'),
(TC,ST):(1,1,2,'k3-021','a cloud customer, sum undisclosed'),(B,TC):(0,0,1,'k3-022,k3-023','reported for early 2025, denied'),(B,Q):(0,0,1,'k3-024','reported for early 2025, denied'),
(Z,B):(1,1,3,'k3-046','long the largest user of its models, sum undisclosed'),(K,B):(1,1,3,'k3-046','long the largest user of its models, sum undisclosed'),(D,B):(1,1,3,'k3-046','long the largest user of its models, sum undisclosed'),
(Z,TC):(1,1,3,'k3-046,k3-027','now the largest user of its models, sum undisclosed'),(K,TC):(1,1,3,'k3-046,k3-028','now the largest user of its models, sum undisclosed'),(D,TC):(1,1,3,'k3-046,k3-025','now the largest user of its models, sum undisclosed'),(MM,TC):(0,0,1,'k3-026',''),
(Z,AZ):(1,1,2,'k2-086','a revenue share, size undisclosed'),(K,AZ):(1,1,2,'s1-010,k2-088','a revenue share, size undisclosed'),(O,TC):(0,1,1,'s1-011','reported access for a unit in Singapore'),(G,TC):(0,1,1,'s1-012','reported access for a unit in Singapore'),(O,BA):(0,1,1,'s1-013,k4-052','reported access for a unit in Singapore'),(G,BA):(0,1,1,'s1-014,k4-053','reported access for a unit in Singapore'),(N,BA):(0,1,1,'k2-035,s1-005','chips, sum undisclosed'),(K,MS):(0,0,2,'k2-087','a revenue share was sought; no deal found'),(K,G):(0,0,1,'k2-089','a revenue share was sought; no deal found'),(K,X):(0,0,1,'k2-066','no payment found'),(D,MS):(0,0,1,'k2-090',''),(D,G):(0,0,1,'k2-094',''),(D,AZ):(0,0,1,'k2-083',''),
(N,B):(1,1,2,'k2-018,k2-019,k2-026','chips; under 7.3% of its revenue'),(N,Q):(1,1,2,'k2-018,k2-019,k2-029','chips; under 7.3% of its revenue'),(N,TC):(1,1,2,'k2-018,k2-019,k2-032','chips; under 7.3% of its revenue'),**{(N,c):(0,1,1,'h4-033,k2-045,k2-046,k2-047,k2-048,k2-049,k2-042','chips, mostly through others') for c in(D,K,Z,MM,ST,XI)},
(MS,B):(1,1,1,'k2-052,k2-053','over $1 billion a year, about 0.3% of its revenue'),(MS,TC):(1,1,1,'k2-055','a smaller customer than ByteDance'),(O,B):(0,1,1,'k2-054','its models through Microsoft'),(O,Q):(0,1,1,'k2-057,k4-051','staff use; access since suspended'),(A,Q):(0,1,1,'k2-056,k4-072','staff use until July 2026'),(G,Q):(0,1,1,'k2-058','staff use'),
**{(M,c):(0,0,2,'k2-059,k2-061','no advertising sum found for this company') for c in(B,Q,TC)}}
NEEDS={ # (tester who needs, target who supplies)
(D,N):(2,2,3,'h4-033,s1-004,k2-045','says it trained on Nvidia and Huawei chips together'),(K,N):(2,2,3,'s1-001,s1-017,h4-031','says it trained on Nvidia chips; runs its models on Chinese ones too'),(BA,N):(1,2,2,'s1-005,s1-006,k2-035','uses Nvidia chips beside its own'),(BA,D):(1,1,2,'k3-047,k3-048','runs its models in search and maps'),(BA,O):(0,1,1,'s1-013,k4-052',''),(BA,G):(0,1,1,'s1-014,k4-053',''),(TC,O):(0,1,1,'s1-011',''),(TC,G):(0,1,1,'s1-012',''),(Q,N):(1,2,3,'h4-035,k2-029,k2-050','large orders, own chips in use'),(TC,N):(2,2,3,'h4-034,k2-032','$4.2 billion planned for 2027, Huawei in use'),(B,N):(2,2,3,'h4-036,k2-036','large orders, own and Huawei chips in use'),(MM,N):(1,2,3,'s1-003,s1-018,k2-042','Nvidia chips, others beside them'),(Z,N):(1,2,3,'k2-049,k2-044,h4-037','Nvidia and Huawei'),(ST,N):(2,3,3,'s1-002,s1-019','says it trained on Nvidia chips; no use of others stated by it'),(XI,N):(1,1,3,'k2-048',''),
(B,MS):(2,2,2,'k2-052,k2-053','over $1 billion a year'),(B,O):(0,1,2,'k2-054','its models through Microsoft'),(TC,MS):(1,1,1,'k2-055','model access'),(Q,G):(0,1,1,'k2-058','staff use'),(Q,O):(0,0,1,'k2-057,k4-051',''),(Q,A):(0,0,1,'k2-056,k4-072',''),
(Z,AZ):(1,1,2,'k2-086','its models are sold there'),(K,AZ):(1,1,2,'s1-010,k2-081,k4-089','its models are sold there for a share'),(K,MS):(0,0,1,'k2-092',''),(K,G):(0,0,1,'k2-089',''),(D,AZ):(0,0,1,'k2-083',''),(D,MS):(0,0,1,'k2-090',''),(D,G):(0,0,1,'k2-094',''),(MM,AZ):(0,0,1,'k2-084',''),(Q,AZ):(0,0,1,'k2-082',''),
(X,K):(1,1,2,'k2-066,k2-067','Cursor’s model was built on Kimi; being replaced'),(T,K):(0,1,1,'k2-068,k2-070','learned a little from Kimi, offers it for tuning'),(T,Q):(0,1,1,'k2-071','offers its models for tuning'),(T,Z):(0,1,1,'k2-072','offers its models for tuning'),(T,D):(0,0,1,'k2-069',''),(M,Q):(0,0,1,'k2-073',''),
(N,Q):(0,1,2,'k2-074,k4-078','Nvidia’s model learned from Qwen'),(N,MM):(0,1,1,'k2-075','Nvidia’s model learned from it'),(N,Z):(0,1,1,'k2-076','Nvidia’s model learned from it'),(N,K):(0,1,2,'k2-077,k4-079',''),(N,D):(0,1,2,'k4-077',''),(RE,K):(0,0,1,'k2-079',''),(RE,Z):(0,0,1,'k2-080',''),
(AZ,Z):(0,1,1,'k2-086',''),(AZ,K):(0,0,1,'k2-081',''),(AZ,Q):(0,0,1,'k2-082',''),(AZ,D):(0,0,1,'k2-083',''),(AZ,MM):(0,0,1,'k2-084',''),(MS,D):(0,1,1,'k2-090,k4-087','sells DeepSeek’s models itself'),(MS,Q):(0,0,1,'k2-091',''),(MS,K):(0,0,1,'k2-092',''),(MS,Z):(0,0,1,'k2-093',''),(G,D):(0,0,1,'k2-094',''),(G,Z):(0,0,1,'k2-095',''),
(MM,Q):(3,3,3,'k3-015,h4-028,h4-027','its largest supplier'),(K,Q):(2,3,3,'h4-031,k3-019','most of its known computing'),(Z,Q):(1,1,2,'k3-018','rents its cloud'),(ST,TC):(1,2,3,'k3-021','rents its cloud'),
(TC,D):(1,1,2,'k3-025,k3-031','sells its models in its apps'),(TC,ST):(0,1,1,'k3-030','sells its models in its apps'),**{(TC,c):(0,1,1,'k3-025,k3-026,k3-027,k3-028,k3-029','sells its models in its apps') for c in(K,Z,MM,Q)},**{(Q,c):(0,1,1,'k3-033,k3-034,k3-035,k3-036,k3-037','sells its models in its apps') for c in(K,Z,D,MM,ST)},**{(B,c):(0,1,1,'k3-038,k3-039,k3-040,k3-041','sells its models in its apps') for c in(K,Z,D,Q)},(XI,D):(0,0,1,'k3-049',''),(TC,B):(0,0,1,'k3-022,k3-023',''),(Q,B):(0,0,1,'k3-024',''),
**{(s,t):(0,1,2,'k3-046','a shop for its models') for s in(Z,K) for t in(TC,B)},(D,TC):(0,1,1,'k3-025','a shop for its models'),(D,B):(0,1,1,'k3-042','a shop for its models'),(D,Q):(0,1,1,'k3-035','a shop for its models'),(MM,TC):(0,1,1,'k3-026','a shop for its models'),(Q,TC):(0,1,1,'k3-029','a shop for its models'),(Q,B):(0,1,1,'k3-041','a shop for its models')}
RIVAL={}
def riv(a,b,*v): RIVAL[a,b]=v
for c in five:
    for w in(O,A,G): riv(c,w,2,2,3,'k4-026,k4-027,k4-030,k4-031,k4-033,k4-034,k4-037,k4-038,k4-039','both sell models to developers worldwide')
    riv(c,M,1,2,3,'k4-044,k4-045,k4-046','both offer open models'); riv(c,X,1,1,2,'','both sell models'); riv(c,MS,1,1,2,'','both sell models'); riv(c,AZ,1,2,2,'','both offer open models'); riv(c,N,1,1,2,'','both offer open models')
    for w in(MI,RE): riv(c,w,2,2,3,'k4-003,k4-004,k4-005,k4-006,k4-007,k4-008,k4-009','measured against each other')
    riv(c,T,1,2,2,'k4-145','both offer open models'); riv(c,C,1,1,2,'','both sell models')
riv(K,X,1,2,2,'k4-047','Musk set Grok against Kimi'); riv(Q,N,1,2,2,'k4-001','named in a filing for AI computing'); riv(MM,RE,1,2,2,'',''); riv(K,RE,1,2,2,'','both offer open models'); riv(MM,MI,1,2,2,'','')
for c in(ST,TC,B,XI,BA):
    for w in WEST: riv(c,w,0,1,2,'','both make general models, mostly for different customers')
for c in(Q,TC,B,XI): riv(BA,c,2,3,3,'k3-050,k3-051,k3-052,k3-053','named in its annual report as a rival in foundation models')
riv(BA,D,2,2,3,'k3-055','both offer assistants in China'); riv(BA,K,2,2,3,'k3-054','both offer assistants in China'); riv(BA,Z,2,2,3,'k3-058','ranked side by side in a prospectus')
for c in(MM,ST): riv(BA,c,1,2,3,'','both sell general models in China')
riv(BA,G,1,2,2,'k4-024','Gemini named in its annual report'); riv(BA,O,1,2,2,'k4-025','ChatGPT named in its annual report'); riv(BA,N,1,2,2,'k4-002','named in a filing for AI computing')
riv(XI,MI,1,2,2,'k4-010','measured against each other')
for a,b in itertools.combinations([D,K,MM,Z],2): riv(a,b,2,3,3,'k4-028,k4-029,k3-061','sell models to the same customers')
for c in(D,K,MM,Z): riv(Q,c,2,3,3,'h4-032,k3-057,k3-060,k3-068','sell models to the same customers')
for a,b in((Q,TC),(Q,B),(TC,B)): riv(a,b,3,3,3,'k3-064,k3-065,k3-066','rival assistants for the same customers')
riv(B,D,2,3,3,'k3-067','rival assistants'); riv(TC,D,2,2,3,'k3-025','')
for c in(K,MM,Z): riv(B,c,2,2,3,'k3-062,k3-070',''); riv(TC,c,2,2,3,'k3-026,k3-027,k3-028','')
for c in(D,K,MM,Z,Q,TC,B): riv(ST,c,2,2,3,'','both sell general models in China')
for c in(D,K,MM,Z,Q,TC,B,ST): riv(XI,c,1,2,2,'','both make general models in China')
FEUD={(O,D):(2,2,2,'h5-168,k4-050','accused it of copying'),(O,K):(2,2,2,'k4-048,k4-049','accused it of copying'),(O,Q):(1,2,2,'k4-051','cut off its access'),(O,Z):(0,0,1,'k4-012',''),(O,B):(0,0,1,'k4-074',''),
(A,D):(2,2,2,'h5-158,h5-163','accused it of copying'),(A,K):(2,2,2,'h5-159,h5-162,k4-066','accused it of copying'),(A,MM):(2,2,2,'h5-160,h5-166','accused it of copying'),(A,Q):(2,2,2,'h5-161,h5-167,k4-072','accused it of copying; banned in return'),(A,Z):(2,2,2,'h5-164','accused it of copying'),(A,XI):(2,2,2,'h5-165','accused it of copying'),
(A,B):(0,0,2,'h4-061,k4-073','shut out with every China-owned company'),(A,TC):(0,0,2,'h4-061','shut out with every China-owned company'),(A,ST):(0,0,2,'h4-061','shut out with every China-owned company'),(G,K):(0,0,1,'k4-056',''),(M,K):(0,0,1,'k4-057',''),
(TC,B):(2,2,2,'k3-071,k3-072,k3-073','blocked its phone agent'),(Q,B):(1,2,2,'k3-074,k3-075','blocked its phone agent'),(K,B):(0,1,2,'k3-076','refused its phone agent'),(TC,BA):(0,1,2,'k3-080','links blocked, briefly'),(BA,D):(1,1,1,'k3-083','its chief executive called it slow and expensive'),(O,BA):(1,2,2,'k4-052','had its models taken off Baidu’s shop'),(G,BA):(1,2,2,'k4-053','had its models taken off Baidu’s shop'),(A,BA):(0,0,2,'h4-061',''),(D,B):(0,1,2,'k3-077','refused its phone agent'),(TC,Q):(0,1,2,'k3-079','links blocked, briefly'),(Q,D):(0,1,1,'k3-081','dropped its model for three months'),(Q,Z):(0,1,1,'k3-082','dropped its model for three months')}
JOINT={(Q,MM):(0,0,1),(TC,ST):(0,0,1)}
SKILL={D:(1,2,3,'h6-035,k1-001,k1-002,k1-025,k1-026,k1-027','broad test of an older flagship and of rivals; none of the newest'),K:(1,2,3,'h6-032,k1-004,k1-005,k1-028,k1-029','just under the frontier line; broad test of an older flagship'),Q:(1,2,3,'h6-034,k1-006,k1-040,k1-041,k1-042,k1-044,k1-046','narrow test of its own; broad tests of rivals'),
MM:(0,2,3,'h6-033,k1-008,k1-009,k1-036,k1-037','one old in-house table'),Z:(1,2,3,'h6-036,k1-011,k1-012,k1-013,k1-030,k1-031,k1-034','multiple-choice tests of itself and rivals'),ST:(0,0,1,'h6-038,k1-014,k1-047','no published test found'),TC:(1,1,2,'h6-041,k1-015,k1-016,k1-048','82-page card of its own; no test of a rival found'),B:(0,1,3,'k1-017,k1-018,k1-019,k1-049','brief tests of older models; no index score'),XI:(0,1,2,'h6-044,k1-022,k1-051','one test; rivals unnamed'),BA:(0,0,1,'h6-042,k1-020,k1-021,k1-050','no published test found')}
def sym(d,i,j): return d.get((i,j)) or d.get((j,i))
rows=[]
def add(i,j,v,t,w='',f='none'): rows.append([i,j,v,*t[:3],t[4] if len(t)>4 else w,(t[3] if len(t)>3 and t[3] else f)])
for i in CH: add(i,'-','SKILL',SKILL[i])
rel={**{r['lab']:r['release'] for r in rd(R/'data/labs.tsv')},**{c:'open' if c in OPEN else 'closed' for c in CH}}
for i in WEST+CH:
    for j in WEST+CH:
        if i==j or (i in WEST and j in WEST): continue
        z=(0,0,0); add(i,j,'OWN',sym(OWN,i,j) or z); add(i,j,'PAID',PAID.get((i,j)) or ((0,0,1) if i==M else z)); add(i,j,'NEEDS',NEEDS.get((i,j)) or z)
        a=rel[i]==rel[j]; free=M in(i,j) or MM in(i,j) or ST in(i,j); la,ha=(0,1) if free else (int(a),int(a))
        b=i in PLEDGE and j in PLEDGE; maybe=i in CH and j in CH and not b; lb,hb=(0 if D in(i,j) else 1,1) if b else (0,int(maybe)); c=sym(JOINT,i,j) or z
        add(i,j,'FATE',(la+lb+c[0],int(a)+int(b)+c[1],ha+hb+c[2],'k1-062,k1-064,k1-065,h4-040 to h4-049','; '.join(x for x,y in(('same release',a),('same safety pledge',b)) if y)))
        add(i,j,'RIVAL',sym(RIVAL,i,j) or z); add(i,j,'FEUD',sym(FEUD,i,j) or z)
ids={r['fact_id'] for r in rd(R/'data/facts.tsv') if r['check'] in('FOUND','NEGATIVE')}; used={x for r in rows for x in r[7].replace(' to ',',').split(',') if x and x!='none'}; assert not used-ids,used-ids
for d in(OWN,RIVAL,FEUD,JOINT): assert not [k for k in d if (k[1],k[0]) in d],'pair given twice'
old=rd(R/'data/scores.tsv')
NV={O:(2,2,3,'h1-029,h1-030,s1-021'),A:(2,2,3,'s0-013'),G:(2,2,2,'h2-080'),X:(3,3,3,'h2-036,h2-037,h2-039'),M:(2,2,3,'h3-072,s1-020,s1-022'),MS:(2,2,3,'s1-008,s1-009'),AZ:(1,1,2,'h3-033'),MI:(2,3,3,'s0-042,h6-070'),C:(2,3,3,'s1-007'),T:(3,3,3,'s0-028,s0-027'),RE:(2,3,3,'s1-016,s0-025')}
for r in old:
    if r['var']=='NEEDS' and r['target']==N: v=NV[r['tester']]; r['lo'],r['base'],r['hi'],r['facts']=map(str,v)
H='tester target var lo base hi basis facts'.split()
with open(W/'scores_first.tsv','w') as f:
    f.write('\t'.join(H)+'\n'); [f.write('\t'.join(r[h] for h in H)+'\n') for r in old]; [f.write('\t'.join(map(str,r))+'\n') for r in rows]
home={MI:'France',C:'Canada'}
with open(W/'labs.tsv','w') as f:
    f.write('lab\trelease\trelease_alt\tround\tskill\thome\n')
    for r in rd(R/'data/labs.tsv'): f.write('\t'.join([r['lab'],r['release'],r['release_alt'],r['round'],r['skill'],home.get(r['lab'],'US')])+'\n')
    for c in CH: f.write('\t'.join([c,rel[c],ALT.get(c,rel[c]),'3',str(SKILL[c][1]),'China'])+'\n')
print(len(rows),'new scores,',len(old),'copied,',len(used),'facts used, all checked')
