"""The close calls printed in METHOD.md 2.6, 2.8, 2.10, 2.14 and 2.15, each read the other way: does the drawn line-up keep the top score, and if not, by how much does another lead it? -> DIR/close_calls.tsv. .venv/bin/python -I scripts/close_calls.py [DIR]"""
import argparse,csv,sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import wide,flow,solve as s
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/all'
APP={'Anthropic','SpaceX','Meta','MiniMax','JD.com'}   # METHOD.md 2.2: name both stores in a filing; Xiaomi names Google's
V=[('as drawn',{},{}),
 ('IBM’s software rivals (Google, Amazon, Microsoft) at RIVAL 3',{(a,b,'RIVAL'):3 for x in('Google','Amazon','Microsoft') for a,b in(('IBM',x),(x,'IBM'))},{}),
 ('app stores named in a filing at NEEDS 3',{**{(l,o,'NEEDS'):3 for l in APP for o in('Apple','Google')},('Xiaomi','Google','NEEDS'):3},{}),
 ('Amazon not fit to test',{},{'Amazon':1}),('Tencent not fit to test',{},{'Tencent':1}),('China Mobile not fit to test',{},{'China Mobile':1}),
 ('Huawei and iFlytek fit to test',{},{'Huawei':2,'iFlytek':2}),
 ('Nvidia needs Mistral at 2 (joint base model)',{('Nvidia','Mistral','NEEDS'):2},{}),
 ('Tencent pays 2 to four Chinese labs it holds shares in (DeepSeek, Moonshot, MiniMax, Z.ai)',{(l,'Tencent','PAID'):2 for l in('DeepSeek','Moonshot','MiniMax','Z.ai')},{}),
 ('Anthropic’s accusations of seven Chinese labs not counted (FEUD 0)',{(x,y,'FEUD'):0 for l in('DeepSeek','Moonshot','MiniMax','Alibaba','Z.ai','Xiaomi','SenseTime') for x,y in(('Anthropic',l),(l,'Anthropic'))},{}),
 ('Baidu / Xiaomi lawsuit ended (FEUD 1)',{('Baidu','Xiaomi','FEUD'):1,('Xiaomi','Baidu','FEUD'):1},{}),
 ('Alibaba / Meituan complaint not counted (FEUD 0)',{('Alibaba','Meituan','FEUD'):0,('Meituan','Alibaba','FEUD'):0},{}),
 ('SKILL of Anthropic at its low, 2',{},{'Anthropic':2}),('SKILL of OpenAI at its low, 2',{},{'OpenAI':2}),
 ('SenseTime and iFlytek at RIVAL 3 with every Chinese lab where 3 is in range','RIVALS',{}),
 ('Meta’s strongest model read as open, shared fate moved with it',{},{},'Meta')]
def one(x):
    m,name,sc,sk=x[:4]; flip=x[4] if len(x)>4 else ''; N,T,E,rel,alt,B,K=wide.load(argparse.Namespace(mode=m,data=str(W),scores='scores.tsv',shift='',flat=False,home=False)); 
    if sc=='RIVALS': two=('SenseTime','iFlytek'); CHN={l['lab'] for l in s.read(W/'labs.tsv') if l['home']=='China'}; sc={q:3 for q in B if q[2]=='RIVAL' and {q[0],q[1]}&set(two) and {q[0],q[1]}<=CHN and B[q][2]==3}
    if flip:   # release style is part of FATE: one step up with labs of the new style, one down with labs of the old
        new=alt[flip]; assert new!=rel[flip]; sc={q:min(3,max(0,B[q][1]+(rel[o]==new)-(rel[o]==rel[flip]))) for q in B if q[2]=='FATE' and flip in q[:2] for o in [q[1] if q[0]==flip else q[0]]}; assert all(B[q][0]<=v<=B[q][2] for q,v in sc.items()); rel={**rel,flip:new}
    Q0={q for q in sc if q[0] in N and q[1] in N}; k={i:sk.get(i,K[i][1]) for i in N}
    if name!='as drawn' and not Q0 and not any(i in N for i in sk): return None
    S={(i,j):{v:sc.get((i,j,v),B[i,j,v][1]) for v in s.PAIRVARS} for i in N for j in N if i!=j}; moved=sum(B[q][1]!=sc[q] for q in Q0)+sum(k[i]!=K[i][1] for i in N); Q=[i for i in E if k[i]>=2]
    D=[(r['tester'],r['target']) for r in csv.DictReader(open(W/f'{m}_seats.tsv',newline=''),delimiter='\t')]; tot=lambda A,v:round(sum(v[i,j] for j,p in A.items() for i in p),2)
    A,n,_,v=flow.solve(T,Q,rel,S,k); best=tot(A,v); lost=[f'{i} testing {j}' for i,j in D if i not in Q or s.verdict(S[i,j])=='BARRED']
    if lost: return [m,name,moved,best,'-','drawn line-up not allowed: '+', '.join(lost),'; '.join(n)]
    A2,n2,_,v2=flow.solve(T,Q,rel,S,k,force=D)
    if not A2: return [m,name,moved,best,'-','drawn line-up breaks a rule: '+'; '.join(n2),'; '.join(n)]
    one=[j for j in T if len({rel[i] for i,k2 in D if k2==j})==1]; bent=[j for j in T if A[j] and len({rel[i] for i in A[j]})==1]   # labs with two testers of one kind: drawn, best
    d=tot(A2,v2); return [m,name,moved,best,d,('keeps the top score' if best-d<1e-6 and len(one)<=len(bent) else f'another line-up leads by {best-d:g}')+(f'; drawn, {len(one)} labs have two testers of one kind ('+', '.join(one)+')' if len(one)>len(bent) else ''),'; '.join(n)]
if __name__=='__main__':
    with Pool(4) as p: R=[r for r in p.map(one,[(m,*x) for m in('west','full') for x in V],chunksize=1) if r]
    assert all(r[5]=='keeps the top score' for r in R if r[1]=='as drawn'),'control failed: the drawn line-up is not on top of its own scores'
    (W/'close_calls.tsv').write_text('map\tread_the_other_way\tscores_moved\tbest_total\tdrawn_total\tresult\tnotes\n'+''.join('\t'.join(map(str,r))+'\n' for r in R)); [print(*r,sep=' | ') for r in R]
