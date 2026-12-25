"""Who tests OpenAI, Google and Anthropic in EVERY top-scoring line-up of the full map, and in the drawn line-up of each stress test -> DIR/leaders.json. .venv/bin/python -I scripts/leaders.py [DIR]"""
import argparse,csv,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import wide,flow,solve as s
W=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/wide'; rd=lambda p:list(csv.DictReader(open(W/p,newline=''),delimiter='\t')); CH={l['lab'] for l in rd('labs.tsv') if l['home']=='China'}
N,T,E,rel,alt,B,K=wide.load(argparse.Namespace(mode='full',data=str(W),scores='scores.tsv',shift='',flat=False,home=False))
S={(i,j):{v:B[i,j,v][1] for v in s.PAIRVARS} for i in N for j in N if i!=j}; k={i:K[i][1] for i in N}; Q=[i for i in E if k[i]>=2]
ACC={'DeepSeek','Moonshot','MiniMax','Alibaba','Z.ai','Xiaomi','SenseTime'}
def best(**kw): A,n,_,v=flow.solve(T,Q,rel,S,k,**kw); return round(sum(v[i,j] for j,p in A.items() for i in p),2),n
b=best(); out={}
for j in('OpenAI','Google','Anthropic'):
    west=[i for i in Q if i not in CH and i!=j and s.verdict(S[i,j])!='BARRED']; can=[i for i in west if best(force=[(i,j)])==b]; none=best(forbid=[(i,j) for i in CH])
    t={g:sum(r['tester'] in CH for r in rd(f'full_seats_{g}.tsv') if r['target']==j) for g in('seed7','flat','first','b7','b8','b9','anth_up','anth_down','home') if (W/f'full_seats_{g}.tsv').is_file()}
    out[j]=dict(western_labs_that_can_sit_in_a_top_lineup=can,least_chinese_testers_in_a_top_lineup=0 if none==b else 1 if can else 2,best_total_without_a_chinese_tester=none[0],chinese_testers_in_each_test=t)
out['best_total']=b[0]
# the same without Anthropic's own accusations of seven Chinese labs (METHOD.md 2.15 (3)): FEUD at 0 both ways
if ACC<=set(N):
    for l in ACC: S['Anthropic',l]['FEUD']=S[l,'Anthropic']['FEUD']=0
    b0=best(); u={}
    for j in('OpenAI','Google','Anthropic'):
        can=any(best(force=[(i,j)])==b0 for i in Q if i not in CH and i!=j and s.verdict(S[i,j])!='BARRED'); none=best(forbid=[(i,j) for i in CH]); u[j]=dict(least_chinese_testers_in_a_top_lineup=0 if none==b0 else 1 if can else 2,best_total_without_a_chinese_tester=none[0])
    out['without_anthropics_accusations']=dict(u,best_total=b0[0])
json.dump(out,open(W/'leaders.json','w'),indent=1); print(json.dumps(out))
