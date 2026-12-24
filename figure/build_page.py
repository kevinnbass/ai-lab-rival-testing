"""page/index.html from the two cards and the data tables. python3 -I figure/build_page.py"""
import csv,html,json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; rd=lambda p:list(csv.DictReader(open(R/p,newline=''),delimiter='\t',quoting=csv.QUOTE_NONE)); e=html.escape
pairs={(r['tester'],r['target']):r for r in rd('data/pairs.tsv')}; labs=rd('data/labs.tsv'); BIG=[l['lab'] for l in labs if l['round']=='1']; TEST=[l['lab'] for l in labs]
sc={(r['tester'],r['target'],r['var']):r for r in rd('data/scores.tsv')}; rob=json.load(open(R/'data/robustness.json')); F={r['fact_id']:r for r in rd('data/facts.tsv')}
arcs=lambda p:{(x,r['target']) for r in rd(p) if r['round']=='1' for x in(r['lead'],r['second'])}
base=arcs('data/assignment.tsv'); tests=[('Another random draw','data/assignment_seed7.tsv'),('Every value in a range equally likely','data/assignment_flat.tsv'),('First scorer alone, without the two blind ones','data/assignment_first.tsv'),('Anthropic’s ties scored one step stronger','data/assignment_anth_up.tsv'),('Meta counted as an open-weight lab','data/tests/metaopen/assignment.tsv'),('Anthropic’s ties scored one step weaker','data/assignment_anth_down.tsv'),('Older rule: at least one outsider, no rival required','data/assignment_oldrule4.tsv')]
def cell(i,j):
    if i==j: return '<td class="self"></td>'
    r=pairs[i,j]; why='; '.join(f"{n}: {sc[i,j,v]['basis']}" for v,n in(('OWN','stake'),('PAID','is paid'),('NEEDS','needs it')) if int(r[v]) and sc[i,j,v]['basis'])
    why=re.sub(r' \(ruling 1\.2\)','',why)
    if r['role']!='-': k,t='yes',f"Tests, {float(r['share_of_runs']):.0%}"
    elif r['verdict']=='BARRED': k,t='bar','Barred'
    elif int(r['SKILL'])<2: k,t='skill','Not ready'
    else: k,t='ok','Could'
    return f'<td class="{k}" tabindex="0" data-tip="{e(i+" testing "+j+". "+(why[0].upper()+why[1:]+"." if why else "No money tie found."))}">{t}</td>'
grid='<table class="grid"><thead><tr><th scope="col">Tester</th>'+''.join(f'<th scope="col">{j}</th>' for j in BIG)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row" class="name">{i}</th>'+''.join(cell(i,j) for j in BIG)+'</tr>' for i in TEST)+'</tbody></table>'
small='<table class="stack"><thead><tr><th>Lab</th><th>Best two testers</th><th>Off limits</th></tr></thead><tbody>'+''.join(f"<tr><td><b>{r['target']}</b></td><td>{r['lead']} and {r['second']}</td><td>{', '.join(i for i in TEST if i!=r['target'] and 'BARRED' in (pairs[i,r['target']]['verdict'],pairs[r['target'],i]['verdict'])) or 'None'}</td></tr>" for r in rd('data/assignment.tsv') if r['round']=='2')+'</tbody></table>'
SH=sorted((float(pairs[a]['share_of_runs']),a) for a in base); soft=', '.join(f'{i} testing {j} ({s:.0%})' for s,(i,j) in SH[:3]); OPEN=[l['lab'] for l in labs if l['release']=='open' and int(l['skill'])>1]; jobs=sum(i in OPEN for i,_ in base); r2=[r for r in rd('data/assignment.tsv') if r['round']=='2']; load={}
for i,_ in base: load[i]=load.get(i,0)+1
for r in r2:
    for i in(r['lead'],r['second']): load[i]=load.get(i,0)+1
assert max(load.values())<=3,load
TI=json.load(open(R/'data/ties.json')); two=[x.split(': ')[1] for x in rob['notes'] if x.startswith('round 2') and 'rule 4' in x]; op='; '.join(f"{j} ({', '.join(v)})" for j,v in TI['open_seats'].items()); hold=sum({tuple(x) for x in TI['fixed_seats']}<=arcs(p) for _,p in tests)
def tr(n,p):
    a=arcs(p); gone=base-a; new=a-base
    return f"<tr><td>{n}</td><td><b>{len(base&a)} of 16</b></td><td>{'; '.join(f'{j}: {x} replaces {next((i for i,k in sorted(gone) if k==j),'none')}' for x,j in sorted(new,key=lambda z:z[1])) or 'Nothing'}</td></tr>"
stress='<table class="stack"><thead><tr><th>What was changed</th><th>Pairings kept</th><th>What moved</th></tr></thead><tbody>'+''.join(tr(*t) for t in tests)+'</tbody></table>'
VARS=[('Owns','Share of the target the tester owns, or the reverse','10% or more'),('Is paid','What the target pays, as a share of the tester’s revenue','10% or more'),('Needs','Chips, computing, cloud, models or a shop it depends on','A named key supplier, or a third of its computing'),('Shared fate','Same release style, same safety forum, joint model work','All three'),('Rivalry','How directly the two compete','Named as a competitor in a filing, or both sell top models'),('Feud','Open conflict in the last 24 months','A lawsuit'),('Skill','Near the frontier; has tested its own model; has tested a rival’s','All three')]
vt='<table class="stack"><thead><tr><th>Score</th><th>What it measures</th><th>Top mark, 3</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in VARS)+'</tbody></table>'
def ids(s):
    out=[]
    for part in s.split(','):
        m=re.fullmatch(r'\s*(\w\d-)(\d+) to \1(\d+)\s*',part)
        out+=[f'{m[1]}{n:03d}' for n in range(int(m[2]),int(m[3])+1)] if m else re.findall(r'\b[a-z]\d-\d{3}\b',part)
    return out
src=''
for c in rd('figure/claims.tsv')+rd('figure/claims_wide.tsv')[:12]:
    seen=[]; 
    for f in ids(c['facts_or_data'].split(';')[0]):
        r=F.get(f)
        if r and r['url'].startswith('http') and r['url'] not in [u for u,_ in seen]: seen.append((r['url'],r['source_title']))
    if seen: src+=f"<li><b>{e(c['claim'])}.</b> "+'; '.join(f'<a href="{e(u)}">{e(t[:90])}</a>' for u,t in seen[:5])+'</li>'
c1,c2=((R/f'figure/{n}.svg').read_text() for n in('card1','card2')); c2=c2.replace('url(#m','url(#m')
WD='data/wide/'; wl=rd(WD+'labs.tsv'); WT=json.load(open(R/'figure/wide_text.json')); WR={m:json.load(open(R/f'{WD}{m}_run.json')) for m in('full','west','tested')}
WP={m:{(r['tester'],r['target']):r for r in rd(f'{WD}{m}_pairs.tsv')} for m in WR}; WS={m:rd(f'{WD}{m}_seats.tsv') for m in WR}; wsc={(r['tester'],r['target'],r['var']):r for r in rd(WD+'scores.tsv')}
def svgw(m):
    s=(R/f'figure/wide_{m}.svg').read_text()
    for i in('map','mbp','ma','mb'): s=s.replace(f'id="{i}"',f'id="{m[0]}{i}"').replace(f'url(#{i})',f'url(#{m[0]}{i})')
    return s
def wcell(m,i,j):
    if i==j: return '<td class="self"></td>'
    r=WP[m][i,j]; why='; '.join(f"{n}: {wsc[i,j,v]['basis']}" for v,n in(('OWN','stake'),('PAID','is paid'),('NEEDS','needs it')) if int(r[v]) and wsc[i,j,v]['basis']); why=re.sub(r' \(ruling 1\.2\)','',why)
    k,t={'rival':('yes','Rival'),'outsider':('out','Outsider'),'barred':('bar','Barred'),'not ready':('skill','·')}.get(r['role']) or('ok',r['bench_rank'] if r['bench_note']=='-' else '('+r['bench_rank']+')')
    x={'bench':f"Substitute number {r['bench_rank']}."+('' if r['bench_note']=='-' else ' Ruled out here: '+r['bench_note'].replace('swap: ','')+'.'),'not ready':'Too little published testing.','barred':'Barred by money.'}.get(r['role'],f"Tests it; in {float(r['share_of_runs']):.0%} of the re-runs.")
    return f'<td class="{k}" tabindex="0" data-tip="{e(i+" testing "+j+". "+x+" "+(why[0].upper()+why[1:]+"." if why else "No money tie found."))}">{t}</td>'
def wgrid(m):
    N=[l['lab'] for l in wl if m=='full' or l['home']!='China']; Q=[i for i in N if int(WP[m][i,next(j for j in N if j!=i)]['SKILL'])>=2]
    return '<table class="grid wide"><thead><tr><th scope="col">Tester</th>'+''.join(f'<th scope="col"><span>{j}</span></th>' for j in N)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row" class="name">{i}</th>'+''.join(wcell(m,i,j) for j in N)+'</tr>' for i in Q)+'</tbody></table>'
def tested():
    rel={l['lab']:l['release'] for l in wl}; o=''
    for j in [l['lab'] for l in wl if l['home']=='China']:
        q=[r['tester'] for r in WS['tested'] if r['target']==j]; b=[r['tester'] for r in sorted((r for (i,k),r in WP['tested'].items() if k==j and r['role']=='bench' and r['bench_note']=='-'),key=lambda r:int(r['bench_rank']))][:3]
        o+=f"<tr><td><b>{j}</b></td><td>{' and '.join(q)}</td><td>{', '.join(b)}</td><td>{'Yes, but its license limits large cloud sellers' if j=='Tencent' else 'Yes, its weights are public' if rel[j]=='open' else 'Only with its permission'}</td></tr>"
    return '<table class="stack"><thead><tr><th>Lab tested</th><th>Two testers</th><th>Substitutes</th><th>Possible today?</th></tr></thead><tbody>'+o+'</tbody></table>'
WTEST=[('Another random draw','seed7'),('Every value in a range equally likely','flat'),('First scorer alone, without the two blind ones','first'),('Anthropic’s ties scored one step stronger','anth_up'),('Anthropic’s ties scored one step weaker','anth_down'),('Labs under one government go easier on each other','home')]
def wstress(m):
    b={(r['tester'],r['target']) for r in WS[m]}; fx={(r['tester'],r['target']) for r in WS[m] if r['fixed']=='yes'}; o=''
    for n,g in WTEST:
        a={(r['tester'],r['target']) for r in rd(f'{WD}{m}_seats_{g}.tsv')}; c={k for k,r in {(r['tester'],r['target']):r for r in rd(f'{WD}{m}_pairs_{g}.tsv')}.items() if r['role']=='barred' and k in b}
        o+=f'<tr><td>{n}</td><td><b>{len(a&b)} of {len(b)}</b></td><td>{len(a&fx)} of {len(fx)}</td><td>{len(c)}</td></tr>'
    return '<table class="stack"><thead><tr><th>What was changed</th><th>Pairings kept</th><th>Fixed seats kept</th><th>Pairings that became barred</th></tr></thead><tbody>'+o+'</tbody></table>'
two=lambda f:f'<div class="with">{f("full")}</div><div class="without">{f("west")}</div>'
SW='<div class="sw" role="group" aria-label="China’s labs"><button type="button" data-set="with" aria-pressed="true">With China’s labs</button><button type="button" data-set="without" aria-pressed="false">Without them</button></div>'
r1={(x,r['target']) for r in rd('data/assignment.tsv') if r['round']=='1' for x in(r['lead'],r['second'])}; same8=len(r1&{(s['tester'],s['target']) for s in WS['west']}); nch=['','','','','','','','','eight','nine','ten'][sum(l['home']=='China' for l in wl)]; nopen=['zero','one','two','three','four','Five','Six'][sum(l['home']=='China' and l['release']=='open' for l in wl)]
LD=json.load(open(R/WD/'leaders.json')); G3=('OpenAI','Google','Anthropic'); lo={x:min([LD[x]['least_chinese_testers_in_a_top_lineup'],*LD[x]['chinese_testers_in_each_test'].values()]) for x in G3}; assert lo=={'OpenAI':1,'Google':2,'Anthropic':1},lo
gap={x:LD['best_total']-LD[x]['best_total_without_a_chinese_tester'] for x in G3}; assert gap=={'OpenAI':.5,'Google':1.0,'Anthropic':.5},gap
pac=f"With China’s labs in, Google gets two Chinese testers in every top-scoring line-up, and OpenAI and Anthropic get at least one each. All six stress tests below give the same. The lead is thin, though: a line-up without a Chinese tester for OpenAI, or for Anthropic, scores only half a point less out of {LD['best_total']}."
o2=[j for j in dict.fromkeys(s['target'] for s in WS['tested']) if len({s['kind'] for s in WS['tested'] if s['target']==j})==1]; one2=f" {' and '.join(o2)} {'gets' if len(o2)==1 else 'get'} two outsiders, because the open-weight testers are full." if o2 else ''
def wtext(m):
    r=WR[m]; return f"The map was solved again {r['runs']:,} times with every weight and every uncertain score varied; {r['solved']:,} of those had an answer. Many line-ups tie for the top score: {r['fixed']} of the {r['seats']} seats are the same in all of them, the pale ones could go to another lab. Changing one assumption at a time gives this. Ties move seats too, so a low count doesn’t always mean the change mattered:"
nb=sum(r['verdict']=='BARRED' for (i,j),r in pairs.items() if i in BIG and j in BIG)
P=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rival testing map</title>
<meta name="claude:search" content="A two-card infographic and reference page on which AI labs should test each other's models. A flowchart shows the best two testers for each of eight labs, a network shows ten pairings that business ties rule out, and tables give every pair's verdict, stress tests, the scoring method and sources.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,600;6..72,700&display=swap">
<style>:root{{color-scheme:light dark;--bg:light-dark(#faf9f5,#171614);--ink:light-dark(#141413,#f1eee6);--ink2:light-dark(#4a4843,#bdb8ab);--line:light-dark(#e1dcd0,#3a3730);--soft:light-dark(#eeebe2,#24221e);--acc:light-dark(#9a3e20,#e98d6b);--blue:light-dark(#1f66a8,#7db4e8)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,Arial,sans-serif;overflow-x:clip}}main{{max-width:1080px;margin:auto;padding:clamp(20px,4vw,48px) max(16px,3vw)}}
h1,h2{{font-family:Newsreader,Georgia,serif;font-weight:650;line-height:1.08;letter-spacing:-.02em;margin:0}}h1{{font-size:clamp(32px,5vw,50px)}}h3{{font-size:19px;margin:34px 0 0}}h2{{font-size:30px;margin:64px 0 10px}}p{{max-width:68ch;margin:10px 0;color:var(--ink2)}}p b,li b{{color:var(--ink)}}
.sw{{display:inline-flex;border:1px solid var(--line);border-radius:9px;overflow:hidden;margin:18px 0 4px}}.sw button{{font:600 15px Inter,Arial,sans-serif;padding:9px 16px;border:0;background:transparent;color:var(--ink2);cursor:pointer}}.sw button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}.sw button:focus-visible{{outline:2px solid var(--blue);outline-offset:-3px}}
main[data-set=with] .without,main[data-set=without] .with{{display:none}}.grid td.out{{font-weight:700;color:var(--blue)}}.grid.wide td.yes{{color:var(--acc)}}.grid.wide td.bar{{color:var(--ink2);background:var(--soft)}}.grid.wide th span{{display:inline-block;writing-mode:vertical-rl;transform:rotate(180deg)}}.grid.wide thead th{{vertical-align:bottom}}.grid.wide td{{text-align:center;padding:7px 4px;font-size:12.5px}}
.scroll{{overflow-x:auto}}figure{{margin:28px 0 0}}figure svg{{display:block;width:100%;min-width:820px;height:auto;border:1px solid var(--line);border-radius:10px}}.node{{cursor:pointer}}.dim{{opacity:.13}}.edge,.node{{transition:opacity .15s}}@media(prefers-reduced-motion:reduce){{.edge,.node{{transition:none}}}}
table{{border-collapse:collapse;width:100%;margin-top:14px;font-size:14.5px}}th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}thead th{{font-weight:600;color:var(--ink2)}}
.grid{{min-width:860px;font-size:13.5px}}.grid td.yes{{font-weight:700;color:var(--blue)}}.grid td.bar{{color:var(--acc)}}.grid td.skill,.grid td.ok{{color:var(--ink2)}}.grid td.self{{background:var(--soft)}}.grid td[data-tip]{{cursor:help}}.grid td:focus-visible,.node:focus-visible{{outline:2px solid var(--blue);outline-offset:-2px}}
#tip{{position:fixed;z-index:9;max-width:300px;background:var(--ink);color:var(--bg);font-size:13.5px;line-height:1.4;padding:9px 12px;border-radius:8px;pointer-events:none;display:none}}li{{margin:9px 0;color:var(--ink2);overflow-wrap:anywhere}}a{{color:var(--blue)}}ol,ul{{padding-left:20px;max-width:86ch}}details summary{{cursor:pointer;padding:10px 0;font-weight:600}}
@media(max-width:600px){{table{{font-size:13px}}.scroll .name{{position:sticky;inset-inline-start:0;background:var(--bg)}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;color:var(--ink2)}}}}
</style></head><body><main data-set="with"><h1>Which AI labs should test each other</h1>
<p>Rivals know where to look, but many of them own, supply or bill each other. This map scores every pairing, throws out the ones money compromises, and solves for two testers for each lab, with substitutes behind them. Facts are as of December 23, 2026.</p>
{SW}<figure><div class="with"><div class="scroll pick">{svgw('full')}</div></div><div class="without"><div class="scroll pick">{svgw('west')}</div></div></figure><p>Select a lab to see only its arrows. The switch puts China’s labs in or takes them out; the whole map is solved again either way.</p>
<div class="with"><p>{pac}</p></div>
<h2>Every pairing</h2><p>Read across: may this lab test that one? <b>Rival</b> and <b>Outsider</b> are the two testers drawn. A number is the lab’s place among the substitutes; in brackets, it can’t step in as the map stands, because of a swap or a money tie to the testers. Hover or tap for the money tie. Labs with too little published testing aren’t listed as testers.</p>{two(lambda m:'<div class="scroll">'+wgrid(m)+'</div>')}
<div class="with"><h2>If China’s labs are tested but don’t test</h2><p>This version needs no deal between governments. {nopen} of the {nch} publish the weights of their strongest model, so those tests could run today.{one2}</p>{tested()}</div>
<h2>The eight signers on their own</h2><p>This is the first version of the map. It places testers for the eight labs that signed the White House Accord before any other lab, so some seats differ from the map above without China’s labs: {same8} of the 16 are the same. It keeps the scores it was solved on; later re-scoring changed none of its barred pairs.</p>
<figure><div class="scroll pick" id="c1">{c1}</div></figure><figure><div class="scroll">{c2}</div></figure>
<h2>What would change the map</h2>{two(lambda m:'<p>'+wtext(m)+'</p>'+wstress(m))}<h3>The eight signers on their own</h3><p>The assignment was solved again {rob["runs"]:,} times with every weight and every uncertain score varied; {rob["solved_round1"]:,} of those had an answer. The softest arrows are {soft}. {TI['ties']} answers tie for the top score. {len(TI['fixed_seats'])} of the 16 seats are the same in all of them; the rest, drawn pale, could go to any of these labs: {op}. Those {len(TI['fixed_seats'])} fixed seats all hold in {hold} of the {len(tests)} tests below. Changing one assumption at a time gives this:</p>{stress}
<h2>How pairs were scored</h2><p>Each score runs from 0 to 3. <b>Owns, Is paid and Needs</b> decide who is barred: any 3, or two scores of 2 or more. For the rest, value is the average of rivalry and feud, plus skill, minus shared fate, minus the largest money score. A script then picks the pairings with the highest total, with no swaps, one tester from each side (open and closed) where one is free, and at most three targets per tester, or four with China’s labs in, when three would leave seats empty.</p>{vt}
<h2>Limits</h2><ul><li><b>The scorers are Claude models, made by Anthropic.</b> Two scored the judgment calls blind and agreed closely, but no other company’s model has checked them. On the Chinese labs, every score by the three scorers was within one step of the others. Two of those scores, on Moonshot’s and MiniMax’s need for Nvidia, were lowered afterwards on facts the blind scorers hadn’t seen. Without that, money would rule out 3 of the 120 pairs, not 1.</li><li><b>We found no study of AI labs as inspectors.</b> The rules borrow from auditing. In a field experiment in India, auditors picked by lot, paid from a common pool, re-checked and rewarded for accuracy were 80% less likely to file a false pass. The evidence for two testers is weaker.</li><li><b>The outsider bench is thin.</b> {' and '.join([', '.join(OPEN[:-1]),OPEN[-1]])} carry {jobs} of the 16 jobs and only just qualify on skill.</li><li><b>One rule changed after results were seen.</b> At first a lab needed only one outsider. An independent check then found that Reflection’s skill had been scored too low, and with that fixed, small outsiders filled whole panels. The rule became one rival and one outsider. The last row of the table above shows the result without it.</li><li><b>A swap may be coming.</b> OpenAI and Anthropic tested each other in 2025 and were reported in September to be negotiating a binding pact to do it again. No signing was found. This map’s second rule would forbid it.</li><li><b>Rivals can exaggerate too.</b> They should hand over findings others can repeat, not issue the verdict.</li><li><b>China’s labs can’t be ordered to take part.</b> A US rule can’t make them open unreleased models, and testing closed US models would need the US labs’ consent. Anthropic bars companies owned from China, and OpenAI doesn’t list China as served. The full map shows who has the motive, not what the law allows.</li><li><b>Money in China is harder to see.</b> Moonshot and StepFun have no public prospectus, and most payments and some stakes there carry no figure.</li><li><b>Anthropic is a party.</b> It has publicly accused six of the {nch} Chinese labs of copying its models. That counts here as a feud, never as proof. Moonshot says its Kimi K3 is no such copy.</li><li><b>Some stakes are undisclosed</b>, including Nvidia’s in Mistral, Cohere and Thinking Machines. Those scores carry a range.</li></ul>
<h2>Sources</h2><details><summary>Show the source for each statement on the cards</summary><ul>{src}</ul></details></main><div id="tip" role="status"></div>
<script>{{const tip=document.getElementById('tip'),show=(t,x,y)=>{{tip.textContent=t;tip.style.display='block';const r=tip.getBoundingClientRect();tip.style.left=Math.max(8,Math.min(x+14,innerWidth-r.width-8))+'px';tip.style.top=(y+r.height+24>innerHeight?y-r.height-12:y+16)+'px'}},hide=()=>tip.style.display='none';
document.querySelectorAll('[data-tip]').forEach(c=>{{c.addEventListener('pointermove',v=>show(c.dataset.tip,v.clientX,v.clientY));c.addEventListener('pointerleave',hide);c.addEventListener('focus',()=>{{const r=c.getBoundingClientRect();show(c.dataset.tip,r.left,r.bottom)}});c.addEventListener('blur',hide)}});
document.querySelectorAll('.pick svg').forEach(S=>{{const E=[...S.querySelectorAll('.edge')],N=[...S.querySelectorAll('.node')];let on='';const pick=l=>{{on=on===l?'':l;const near=new Set([on]);E.forEach(g=>{{const hit=!on||g.dataset.from===on||g.dataset.to===on;g.classList.toggle('dim',!hit);if(on&&hit){{near.add(g.dataset.from);near.add(g.dataset.to)}}}});N.forEach(n=>n.classList.toggle('dim',!!on&&!near.has(n.dataset.lab)))}};
N.forEach(n=>{{n.setAttribute('tabindex','0');n.setAttribute('role','button');n.setAttribute('aria-label','Show only the arrows of '+n.dataset.lab);n.addEventListener('click',()=>pick(n.dataset.lab));n.addEventListener('keydown',v=>{{if(v.key==='Enter'||v.key===' '){{v.preventDefault();pick(n.dataset.lab)}}}})}})}});
const main=document.querySelector('main');document.querySelectorAll('.sw button').forEach(b=>b.addEventListener('click',()=>{{main.dataset.set=b.dataset.set;document.querySelectorAll('.sw button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.set===b.dataset.set))}}));
for(const c of document.querySelectorAll('.stack td'))c.dataset.l=c.closest('table').rows[0].cells[c.cellIndex].textContent}}</script></body></html>'''
(R/'page/index.html').write_text(P); print(len(P)//1024,'KB;',len(re.findall('<li><b>',src)),'sourced statements'); print(re.sub('<[^>]+>',' | ',stress)[:1500])
