"""First scorer's scores -> data/scores_first.tsv. OWN and PAID come from numbers by the printed cut-offs; the rest is judged, with fact ids.
Everything not listed is 0 with no fact found. Rows: (lo, base, hi, fact ids, reason)."""
import csv,itertools
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O,A,G,X,M,MS,AZ,N,MI,C,T,RE='OpenAI Anthropic Google SpaceX Meta Microsoft Amazon Nvidia Mistral Cohere|Thinking Machines|Reflection'.replace('|','\t').split('\t')[0].split()+['Thinking Machines','Reflection']
L=[O,A,G,X,M,MS,AZ,N,MI,C,T,RE]
def cut(p): return 3 if p>=10 else 2 if p>=1 else 1 if p>0 else 0
OWN={ # unordered: percent, or explicit (lo,base,hi) where undisclosed
(MS,O):(24,'h1-001'),(AZ,A):(14.6,'h3-008,s0-001'),(G,A):(13.4,'h2-047,s0-002'),(G,X):(4.1,'h2-001,h2-002'),
(N,X):((1,1,2),'h2-005','0.96% of all shares, 1.6% of Class A'),(N,A):((1,2,2),'s0-003,h1-068','0.91% from the IPO purchase alone, earlier shares on top'),
(MS,A):((1,2,2),'s0-004,h1-068,h1-069','up to $5 billion of 2025 at a $350 billion valuation plus 0.09%; percent not printed'),
(AZ,O):(5,'h1-005,h1-006,h3-015','$50.0 billion paid; about 5% in press'),(N,O):(3.47,'h1-007'),(N,M):((0,1,1),'h3-073,h3-075','$3 billion announced, about 0.2%'),
(MS,MI):((1,1,1),'s0-035,h1-075','below 1% by the regulator'),(N,MI):((1,2,3),'s0-034','undisclosed'),(N,C):((1,2,3),'s0-036','undisclosed'),
(N,RE):((2,2,3),'s0-025','$800 million of a $2 billion round'),(N,T):((1,2,3),'s0-027','undisclosed, "significant"')}
rev={MS:92.279*4,AZ:201.944*4,G:127.577*4,X:14.575*4,M:64.601*4,N:115.844*4}
PAID={ # (tester who is paid, target who pays)
(MS,O):((2,3,3),'h1-015,h1-016','10.8% of the latest quarter, 7.3% of fiscal 2026'),(MS,A):(7.2/rev[MS]*100,'s0-009,h1-072'),(MS,M):((1,1,1),'h1-078,h3-059','hundreds of millions a year'),
(AZ,A):(11/rev[AZ]*100,'s0-008,h3-007'),(AZ,O):(17/rev[AZ]*100,'h1-022,h3-005'),(AZ,M):((1,1,2),'h3-056','multibillion over years, undisclosed'),(AZ,N):((1,1,2),'h3-036','undisclosed'),
(G,A):(16.5/rev[G]*100,'s0-007,h2-056'),(G,O):((1,1,2),'h1-026,h2-069','undisclosed'),(G,M):((1,1,2),'h2-064,h2-065,h2-066','about 0.3% known; larger deals unsigned'),(G,MI):((0,1,1),'s0-048','a cloud customer in 2025, size undisclosed'),(G,RE):((1,1,2),'s0-047','a cloud customer, size undisclosed'),(G,T):((1,1,1),'h2-074','single-digit billions in all'),
(X,A):(34.5,'h2-011,h2-012,h2-013'),(X,G):((2,3,3),'h2-017,h2-018','19% of the latest quarter annualised, about 8% at guidance'),(X,RE):(1.8/rev[X]*100,'h2-022,s0-024'),(X,AZ):((1,1,2),'h3-037','13 launches, price undisclosed'),
(O,X):((1,1,2),'h2-087,h2-089','terms undisclosed'),(O,M):((0,1,1),'h3-060','model use through Azure, being restricted'),(O,AZ):((0,1,1),'h3-016,h3-023','staff use of Codex; custom models'),
(A,M):((2,2,2),'h3-062,h3-063,h3-064','hundreds of millions a month against a $17.0 billion quarter, under 10%'),(A,MS):((1,1,2),'h1-063,h1-064','"a lot of money", undisclosed, being cut'),(A,AZ):((1,1,2),'h3-022,h3-021,h3-023','undisclosed'),
(N,O):((1,3,3),'h1-032,h1-033','about $600 billion through 2030 by a press relay of Huang'),(N,X):((1,2,3),'h2-036,h2-037,h2-038','$51.3 billion of leased equipment'),(N,M):((1,1,2),'h3-072','millions of GPUs planned, price undisclosed'),(N,AZ):((1,1,2),'h3-033,h3-034','more than 1 million GPUs, price undisclosed'),
(N,G):((1,1,2),'h2-080','undisclosed'),(N,MS):((1,1,2),'h1-085','undisclosed'),(N,A):((1,1,2),'s0-012','mostly through clouds'),(N,T):((1,1,2),'s0-028','one gigawatt from 2027'),(N,MI):((1,1,2),'s0-034,s0-042','undisclosed'),(N,RE):((0,1,1),'s0-024','through SpaceX'),(N,C):((0,1,1),'s0-036','small'),
(MI,MS):((2,3,3),'h1-077,s0-045','a multibillion contract against about $1 billion of yearly revenue')}
NEEDS={ # (tester who needs, target who supplies)
(A,AZ):(3,3,3,'s0-010,h3-018','named in its prospectus'),(A,G):(3,3,3,'s0-011','named in its prospectus'),(A,MS):(3,3,3,'s0-012','named in its prospectus'),
(A,X):(2,3,3,'s0-005,h2-013,h2-058','largest monthly computing bill it prints, over a third per year; cancellable'),(A,N):(2,2,3,'s0-013','one of four chip families'),
(O,MS):(3,3,3,'h1-045,h1-046','its primary cloud'),(O,N):(3,3,3,'h1-029,h1-030','training fleet runs on Nvidia'),(O,AZ):(2,2,3,'h1-022,h1-024','$138 billion, with alternatives'),(O,G):(1,1,2,'h1-026,h1-028','one of five clouds, and a new shop'),(O,X):(0,1,1,'h2-087','a sales channel'),
(G,X):(2,2,2,'h2-017,h2-019','$11 billion a year, with alternatives'),(G,N):(2,2,2,'h2-080','own chips in use'),(G,A):(0,1,1,'h2-047','sells Claude in its cloud'),
(M,N):(2,2,3,'h3-072,h3-048,h3-076','millions of GPUs; AMD and Google as alternatives'),(M,G):(2,2,2,'h2-065,h3-052,h3-054','multibillion chip rental'),(M,AZ):(2,2,2,'h3-055,h3-056','multibillion processor deal'),(M,MS):(1,1,1,'h3-059','model access'),(M,A):(1,1,2,'h3-062,h3-066,h3-067','coding tools, cut back'),(M,O):(0,1,1,'h3-060,h3-067','model access, restricted'),
(X,N):(3,3,3,'h2-036,h2-037,h2-039','builds only on Nvidia by its own account'),(X,O):(1,1,2,'h2-087,h2-085','OpenAI models inside Grok Build'),(X,MS):(1,1,1,'h1-080','a shop for Grok'),(X,AZ):(1,1,1,'h3-041','a shop for Grok'),(X,G):(0,1,1,'h2-018','a shop for Grok'),(X,A):(0,0,1,'h5-189','access was cut in Jan. 2026'),
(MS,O):(2,3,3,'h1-044,h1-059,h1-060,h1-061','rights to its models run through its products'),(MS,A):(1,2,2,'h1-059,h1-062,h1-063','Copilot choice, being cut'),(MS,N):(1,2,3,'s0-012,s0-013','runs Nvidia computing for others; no figure'),(MS,MI):(1,2,2,'h1-077','rents its capacity in Europe'),
(AZ,A):(1,2,2,'h3-021,h3-022,h3-023','Alexa and coding, falling'),(AZ,O):(1,1,2,'h3-016,h3-017','custom models promised'),(AZ,N):(2,2,2,'h3-033','own chips in use'),(AZ,X):(1,1,2,'h3-037','launches'),
(N,AZ):(1,1,1,'h3-036','a cloud customer'),
(MI,G):(0,1,1,'s0-048,s0-042','a cloud customer in 2025, size undisclosed; now has its own data centers'),(MI,N):(2,3,3,'s0-034,h5-094,h6-070','trained on Nvidia, models built with Nvidia'),(MI,MS):(0,1,1,'h1-077','a customer and a shop'),
(T,N):(3,3,3,'s0-028,s0-027','one gigawatt of Nvidia systems'),(T,G):(2,2,3,'h2-074,s0-029','cloud contract in single-digit billions'),
(RE,G):(1,1,2,'s0-047','a cloud customer, size undisclosed'),(RE,X):(3,3,3,'h2-022,h2-023','first and largest computing contract'),(RE,N):(2,3,3,'s0-025,s0-024','all of its known chips'),(C,N):(1,2,3,'s0-036','no figure read')}
RIVAL={(O,A):(3,3,3,'s0-015',''),(O,G):(3,3,3,'h1-066,h2-035',''),(A,G):(3,3,3,'s0-014',''),(X,O):(3,3,3,'h2-030',''),(X,A):(3,3,3,'h2-031',''),(X,G):(3,3,3,'h2-032',''),(X,M):(3,3,3,'h2-033',''),(X,MS):(3,3,3,'h2-034',''),
(MS,O):(2,3,3,'h1-066','named in 2024, not in 2026'),(MS,G):(2,3,3,'h1-066,h1-067','named in 2024, not in 2026'),(MS,A):(3,3,3,'h1-074',''),(MS,M):(2,2,3,'h1-066',''),(MS,AZ):(2,2,3,'h1-066',''),(AZ,A):(2,3,3,'h3-019',''),(AZ,G):(2,2,3,'h1-066,s0-046','cloud'),(AZ,O):(2,2,3,'h3-026','both sell coding models'),(AZ,M):(1,2,2,'h3-057','shopping agents; open models'),(AZ,X):(1,1,2,'h3-040','satellites'),
(M,O):(2,3,3,'h3-049,h5-193','assistants for the same public'),(M,G):(2,3,3,'h3-049',''),(M,A):(2,2,3,'h3-049',''),
(N,G):(2,2,2,'s0-021','chips'),(N,AZ):(2,2,2,'s0-022','chips'),(N,MS):(1,2,2,'s0-023','chips'),(N,O):(1,1,2,'',''),(N,A):(1,1,2,'',''),(N,X):(1,1,1,'',''),(N,M):(1,1,2,'','open models'),(N,MI):(1,1,2,'',''),(N,C):(1,1,2,'',''),(N,T):(1,1,2,'',''),(N,RE):(1,1,2,'','')}
small=[MI,C,T,RE]
for s in small:
    for b in (O,A,G,M): RIVAL[s,b]=(1,2,2,'','both sell general models')
    for b in (X,MS): RIVAL[s,b]=(1,1,2,'','')
    RIVAL[s,AZ]=(1,2,2,'h6-066','open-weight models')
for a,b in itertools.combinations(small,2): RIVAL[a,b]=(1,2,2,'','open-weight models')
FEUD={(X,O):(3,3,3,'h5-145,h5-148,h5-142,h2-085','two suits pending, one lost'),(X,MS):(1,3,3,'h5-143,h1-087','co-defendant, won May 2026'),(O,A):(2,2,2,'h5-187,h5-212,h5-213,h5-233','cut-off; money on opposite sides'),(M,A):(1,2,2,'h5-235,h3-067,h5-207','money on opposite sides'),(M,O):(1,2,2,'h5-193,h5-195','shut out of WhatsApp'),(M,MS):(1,2,2,'h5-194','shut out of WhatsApp'),
(AZ,M):(2,2,2,'h3-057,h3-058','agent blocked and accused'),(AZ,X):(2,2,2,'h3-038,h3-039','petition to the regulator'),(X,A):(0,2,2,'h5-189,h5-216,h5-217,h2-096','cut-off in Jan. 2026, since cooled'),(N,A):(1,1,2,'h5-206,h5-209,h5-211,h5-201','chief executives; export controls'),
(MS,O):(0,1,1,'h5-155,h5-157','considered a suit; settled'),(MS,AZ):(0,1,1,'h5-156,h5-157','same'),(MS,A):(0,1,1,'h5-208,h5-224',''),(G,O):(0,1,1,'h5-219','mild'),(MI,A):(0,1,1,'h5-203,h5-204',''),(MI,O):(0,1,1,'h5-205',''),(AZ,A):(0,0,1,'h3-020','one unnamed source')}
FMF={O,A,G,X,M,MS,AZ,N}; NEW={N,X}; CLOSED={O,A,G,X,MS,M}
JOINT={frozenset((N,MI)):(1,1,1),frozenset((N,T)):(0,1,1),frozenset((N,RE)):(0,1,1),frozenset((MI,T)):(0,1,1),frozenset((MI,RE)):(0,1,1),frozenset((T,RE)):(0,1,1),frozenset((N,X)):(0,0,1),frozenset((X,MI)):(0,0,1),frozenset((X,T)):(0,0,1),frozenset((X,RE)):(0,0,1),frozenset((O,AZ)):(0,1,1),frozenset((MS,O)):(0,0,1),frozenset((N,M)):(0,0,1)}
SKILL={O:(3,3,3,'h6-029,h6-092,h6-107,h6-110',''),A:(3,3,3,'h6-028,h6-093,h6-111,h6-120',''),G:(3,3,3,'h6-030,h6-094,h6-123',''),M:(2,3,3,'h6-031,h6-096,h6-126,h6-127','full report on the newest model still to come'),
X:(1,2,3,'h6-040,h6-095,h6-139,h6-140','half the top score; narrow tests of rivals'),MS:(1,2,3,'h6-048,h6-097,h6-131','no index score; narrow test of a rival'),MI:(0,2,3,'h6-037,h6-100,h6-135','refusal charts only'),T:(0,2,2,'h6-043,h6-103,h6-133','narrow tests'),
AZ:(0,1,2,'h6-039,h6-098,h6-141','service card; no test of a rival'),N:(0,1,1,'h6-046,h6-099,h6-138','2024 tool, old models'),RE:(2,2,2,'h6-045,h6-104,h6-137,s0-043,s0-044','full safety report; tests of rivals’ open models'),C:(0,1,1,'h6-047,h6-102,h6-132','2025 test only')}
def tri(v): return v if isinstance(v,tuple) else (cut(v),)*3
def sym(D,i,j): return D.get((i,j)) or D.get((j,i))
rows=[]
def add(i,j,v,t,f,why): rows.append([i,j,v,*t,why,f])
for i in L:
    s=SKILL[i]; add(i,'-','SKILL',s[:3],s[3],s[4])
    for j in L:
        if i==j: continue
        o=sym(OWN,i,j); add(i,j,'OWN',tri(o[0]) if o else (0,0,0),o[1] if o else 'none',(o[2] if len(o)>2 else f'{o[0]}%') if o else '')
        p=PAID.get((i,j)); add(i,j,'PAID',tri(p[0]) if p else (0,0,1) if i==M else (0,0,0),p[1] if p else 'none',(p[2] if len(p)>2 else f'{p[0]:.1f}% of its yearly revenue') if p else ('advertising not researched' if i==M else ''))
        n=NEEDS.get((i,j)); add(i,j,'NEEDS',n[:3] if n else (0,0,0),n[3] if n else 'none',n[4] if n else '')
        a=(i in CLOSED)==(j in CLOSED); la,ba,ha=(int(a),)*3
        if M in (i,j): la,ha=0,1
        b=i in FMF and j in FMF; lb,bb,hb=(0 if b and NEW&{i,j} else int(b)),int(b),int(b)
        c=JOINT.get(frozenset((i,j)),(0,0,0)); add(i,j,'FATE',(la+lb+c[0],ba+bb+c[1],ha+hb+c[2]),'h6-056 to h6-073,h5-058 to h5-065'+(',h5-094 to h5-105' if c[2] else ''),'same release' *a+'; same safety body'*b+'; joint programme'*c[1])
        r=sym(RIVAL,i,j) or (0,0,0,'',''); add(i,j,'RIVAL',r[:3],r[3] or 'none',r[4])
        f=sym(FEUD,i,j) or (0,0,0,'',''); add(i,j,'FEUD',f[:3],f[3] or 'none',f[4])
ids={r['fact_id'] for r in csv.DictReader(open(R/'data/facts.tsv',newline=''),delimiter='\t',quoting=csv.QUOTE_NONE) if r['check'] in('FOUND','NEGATIVE')}
used={x for r in rows for x in r[7].replace(' to ',',').split(',') if x and x!='none'}
assert not used-ids,f'unknown or unchecked fact ids {used-ids}'
with open(R/'data/scores_first.tsv','w') as f:
    f.write('tester\ttarget\tvar\tlo\tbase\thi\tbasis\tfacts\n'); [f.write('\t'.join(map(str,r))+'\n') for r in rows]
rel={l:'closed' if l in CLOSED else 'open' for l in L}
with open(R/'data/labs.tsv','w') as f:
    f.write('lab\trelease\trelease_alt\tround\tskill\n')
    for l in L: f.write(f"{l}\t{rel[l]}\t{'open' if l==M else rel[l]}\t{1 if l in FMF else 2}\t{SKILL[l][1]}\n")
print(len(rows),'scores,',len(used),'facts used, all checked')
