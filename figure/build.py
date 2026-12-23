"""Draws card 1 (who should test whom) and card 2 (off limits) from data/pairs.tsv and data/robustness.json; words checked in figure/claims.tsv.
python3 -I figure/build.py  -> figure/card1.svg, card2.svg, *.html ; render with figure/render.sh"""
import base64,csv,html,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; F=R/'figure'; FONT=F/'fonts'
rows=list(csv.DictReader(open(R/'data/pairs.tsv',newline=''),delimiter='\t')); G={(r['tester'],r['target']):r for r in rows}
labs={r['lab']:r for r in csv.DictReader(open(R/'data/labs.tsv',newline=''),delimiter='\t')}
BIG=[l for l in labs if labs[l]['round']=='1']; RUNS=json.load(open(R/'data/robustness.json')); TIES_=json.load(open(R/'data/ties.json')); FIX={tuple(x) for x in TIES_['fixed_seats']}
PAPER,INK,INK2,MUTE,LINE,SOFT,ACC,BLUE='#faf9f5','#141413','#4a4843','#6b675f','#e1dcd0','#eeebe2','#c96442','#1f66a8'
ARR=[(i,j) for (i,j),r in G.items() if j in BIG and r['role']!='-']
def barred(a,b): return 'BARRED' in (G[a,b]['verdict'],G[b,a]['verdict'])
OFF={l:[m for m in BIG if m!=l and barred(l,m)] for l in BIG}; PAIRS=[(a,b) for k,a in enumerate(BIG) for b in BIG[k+1:] if barred(a,b)]
assert len(ARR)==16 and not any((j,i) in ARR for i,j in ARR) and not any(barred(i,j) and G[i,j]['verdict']=='BARRED' for i,j in ARR)
# what the drawing's fixed words assume; the build stops when the data no longer say so
assert len(PAIRS)==10 and sum('Anthropic' in p for p in PAIRS)==5 and OFF['Meta']==[] and not [1 for i,_ in ARR if i=='Anthropic']
assert all(G[i,'Nvidia']['verdict']=='BARRED' and int(G[i,'Nvidia']['OWN']) and int(G[i,'Nvidia']['NEEDS']) for i in('Mistral','Thinking Machines','Reflection')) and [l for l in labs if labs[l]['release']=='open' and int(labs[l]['skill'])>1]==['Mistral','Thinking Machines','Reflection']
assert {i for i,j in ARR if j=='Nvidia'}=={'Google','Meta'} and {(i,j) for i,j in ARR if G[i,j]['verdict']=='FLAGGED'}=={('Google','Nvidia'),('Meta','Nvidia')}
esc=html.escape
def T(x,y,s,size=24,w=400,fill=INK,anchor='start',fam='Inter',ls=0,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{fam}, {"Georgia, serif" if fam=="Newsreader" else "Arial, sans-serif"}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{f" letter-spacing=\"{ls}\"" if ls else ""} {extra}>{esc(s)}</text>'
def TL(x,y,lines,size=24,lh=1.32,**k): return ''.join(T(x,y+i*size*lh,l,size,**k) for i,l in enumerate(lines))
def head(kicker,title,sub,W,n):
    return T(72,66,kicker,22,600,MUTE,ls=1.6)+T(W-72,66,n,22,600,MUTE,'end')+f'<path d="M72 88H{W-72}" stroke="{LINE}" stroke-width="2"/>'+T(72,164,title,60,650,INK,fam='Newsreader',ls=-1)+TL(72,212,sub,27,fill=INK2)
def defs():
    m=''.join(f'<marker id="{n}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="26" markerHeight="26" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0.6 L10 5 L0 9.4 Z" fill="{c}"/></marker>' for n,c in(('ma',ACC),('mb',BLUE),('map','#e4b9aa'),('mbp','#9fbdd6')))
    return f'<defs>{m}</defs>'
W,H=1600,1980; CW,CH=300,140
POS={'Anthropic':(222,410),'Mistral':(800,410),'OpenAI':(222,690),'Google':(1378,690),'Meta':(600,880),'Nvidia':(1010,880),'Thinking Machines':(400,1092),'Reflection':(740,1092),'Amazon':(1172,1092),'SpaceX':(222,1304),'Microsoft':(1378,1304)}
def wrap(items,width=25):
    out=['']; 
    for k,s in enumerate(items):
        s+=',' if k<len(items)-1 else ''
        if len(out[-1])+len(s)+1>width and out[-1]: out.append(s)
        else: out[-1]=(out[-1]+' '+s).strip()
    return out
def card(l):
    x,y=POS[l]; closed=labs[l]['release']=='closed'; x0,y0=x-CW/2,y-CH/2
    fg,sub=('#ffffff','#cfcbc0') if closed else (INK,INK2)
    s=f'<g class="node" data-lab="{l}"><rect x="{x0}" y="{y0}" width="{CW}" height="{CH}" rx="14" fill="{INK if closed else PAPER}" stroke="{INK}" stroke-width="3"/>'+T(x0+20,y0+44,l,30 if len(l)<14 else 28,700,fg,ls=-.4 if len(l)>13 else 0)
    if l in OFF: ln=wrap(['Off limits: '+OFF[l][0]]+OFF[l][1:]) if OFF[l] else ['No lab is off limits']
    else:
        tied=[j for i,j in ARR if i==l and any(int(G[i,j][v]) for v in('OWN','PAID','NEEDS'))]; n=sum(i==l for i,_ in ARR)
        assert tied==(['Google'] if l=='Reflection' else []) and G['Reflection','Google']['NEEDS']=='1' and G['Reflection','Google']['OWN']==G['Reflection','Google']['PAID']=='0',(l,tied)
        ln=['Has used Google Cloud;','no tie found to the others'] if tied else ['No money tie found to','the '+{1:'lab',2:'two labs',3:'three labs'}[n]+' it tests']
    return s+TL(x0+20,y0+(72 if len(ln)>2 else 78),ln,20,1.26,fill=sub)+'</g>'
def edge(i,j,d,label=None,lx=0,ly=0,anchor='middle'):
    r=G[i,j]; same=labs[i]['release']==labs[j]['release']; c,m=(ACC,'ma') if same else (BLUE,'mb'); sh=float(r['share_of_runs']); w=2.5+7*sh
    dash=' stroke-dasharray="14 9"' if r['verdict']=='FLAGGED' else ''
    s=f'<g class="edge" data-from="{i}" data-to="{j}"{"" if (i,j) in FIX else " data-tie=\"1\""}><path d="{d}" fill="none" stroke-opacity="{1 if (i,j) in FIX else .42}" stroke="{c}" stroke-width="{w:.1f}"{dash} marker-end="url(#{m}{"" if (i,j) in FIX else "p"})"/>'
    if label: s+=TL(lx,ly,label,20,1.22,w=500,fill=INK2,anchor=anchor)
    DRAWN.add((i,j)); return s+'</g>'
DRAWN=set(); E=''
E+=edge('OpenAI','Anthropic','M152 620V485',['Direct rivals,','no money tie found'],170,544,'start')
E+=edge('Mistral','Anthropic','M650 410H377')
E+=edge('Mistral','OpenAI','M700 480C660 560 460 560 300 615')
E+=edge('OpenAI','Google','M372 700H1223',['Top rivals, though OpenAI rents some Google cloud'],800,684)
E+=edge('OpenAI','Meta','M300 760C300 850 350 890 445 890',['Shut out of','WhatsApp'],318,930,'start')
E+=edge('SpaceX','OpenAI','M152 1234V765',['Two lawsuits','still open'],170,872,'start')
E+=edge('Microsoft','SpaceX','M1228 1320H377',['Musk sued Microsoft, lost at trial'],800,1350)
E+=edge('Google','Microsoft','M1462 760V1229',['Rivals in','search','and cloud'],1448,1062,'end')
E+=edge('Google','Nvidia','M1262 760L1166 838',['Rival chips, but','also a customer'],1186,776,'end')
E+=edge('Google','Amazon','M1392 760L1302 1016',['Cloud','rivals'],1374,872,'start')
E+=edge('Meta','Nvidia','M750 880H855',['Deploys','its chips'],802,838)
E+=edge('Reflection','Google','M850 1022C880 972 1140 1010 1215 950C1270 905 1296 850 1300 767')
E+=edge('Reflection','Amazon','M890 1092H1017',['Fellow','open lab'],952,1050)
E+=edge('Reflection','Microsoft','M830 1162C900 1240 1060 1270 1223 1280')
E+=edge('Thinking Machines','SpaceX','M330 1162L292 1228')
E+=edge('Thinking Machines','Meta','M486 1022L530 956')
assert DRAWN==set(ARR),set(ARR)^DRAWN
def legend(y):
    s=f'<rect x="72" y="{y-20}" width="34" height="26" rx="6" fill="{INK}"/>'+T(116,y,'Closed lab',21,fill=INK2)+f'<rect x="240" y="{y-20}" width="34" height="26" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'+T(284,y,'Open-weight lab',21,fill=INK2)
    x=466
    for c,m,d,o,l,w in((ACC,'ma','',1,'Rival: same kind',240),(BLUE,'mb','',1,'Outsider: other kind',280),(BLUE,'mb',' stroke-dasharray="14 9"',1,'Also a customer',236),(BLUE,'mbp','',.42,'Pale: seat could swap',0)):
        s+=f'<path d="M{x} {y-7}H{x+48}" stroke="{c}" stroke-opacity="{o}" stroke-width="6"{d} marker-end="url(#{m})"/>'+T(x+62,y,l,21,fill=INK2); x+=w+12
    return s
sh=[float(G[a]['share_of_runs']) for a in ARR]
def block(x,y,t,lines): return T(x,y,t,26,700)+TL(x,y+36,lines,22,1.36,fill=INK2)
y1=1470
note=f'<path d="M72 {y1-52}H{W-72}" stroke="{LINE}" stroke-width="2"/>'
note+=block(72,y1,'Anthropic tests none of the eight',['Money rules out five of the other','seven. OpenAI is its best rival tester,','so it can’t test OpenAI back.'])
note+=block(585,y1,'Meta is the least tied',['No disqualifying money tie was','found with any of the other seven,','so money keeps it from none of them.'])
note+=block(1098,y1,'Nvidia has no clean tester',['The three qualified open-weight labs','all take its money and use its chips.','Its two testers are both customers.'])
y2=y1+190
rules=f'<rect x="72" y="{y2-52}" width="{W-144}" height="214" rx="14" fill="{SOFT}"/>'
for k,(t,l) in enumerate([('1. Money disqualifies',['A big stake, a tenth of','revenue or a key supplier','bars a pair. So do two','middling ties.']),('2. No swaps',['If A tests B, B never tests','A. US accounting firms','reviewed rivals under the','same ban.']),('3. One rival, one outsider',['One tester releases models','the same way, open or','closed; one the other way.','Nvidia’s peers are barred.']),('4. Motive and skill rank',['Among those left, prefer','direct rivals, open feuds','and labs that have tested','rivals’ models before.'])]):
    rules+=T(100+k*358,y2-6,t,25,700)+TL(100+k*358,y2+30,l,21,1.36,fill=INK2)
y3=y2+202
foot=TL(72,y3,[f'Thicker arrows held up in more of {RUNS["solved_round1"]:,} re-runs with weights and scores varied ({min(sh):.0%} to {max(sh):.0%}). Off limits means in at least one direction.',f'{TIES_["ties"]} answers tie for the top score; {len(FIX)} of 16 seats are the same in all. Closed means the strongest model’s weights are not public.','The EU ordered Meta in June to reopen WhatsApp to rivals. Sources: filings, court records, labs’ reports, press to Dec. 23, 2026. Made with Claude, by Anthropic.'],19,1.5,fill=MUTE)
aria='Flowchart of which AI labs should test each other. '+' '.join(f'{i} tests {j}.' for i,j in ARR)
svg1=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{defs()}'+head('RIVAL TESTING','Let rivals test the AI labs, once money is ruled out',['A top-scoring pair of testers for each of the eight labs that signed the White House Accord on Super','Intelligence. Business ties rule out 10 of their 28 possible pairings.'],W,'1 / 2')+legend(300)+E+''.join(card(l) for l in POS)+note+rules+foot+'</svg>'
(F/'card1.svg').write_text(svg1)
import math
W2,H2=1600,1900
XY={'Google':(290,372),'SpaceX':(600,372),'Anthropic':(440,560),'Amazon':(168,650),'Nvidia':(712,650),'Microsoft':(440,742),'OpenAI':(440,920),'Meta':(712,920)}
net=''
for a,b in PAIRS:
    (x1,y1_),(x2,y2_)=XY[a],XY[b]; net+=f'<path d="M{x1:.0f} {y1_:.0f}L{x2:.0f} {y2_:.0f}" stroke="{ACC if "Anthropic" in (a,b) else INK}" stroke-width="{5 if "Anthropic" in (a,b) else 3.5}" stroke-opacity="{1 if "Anthropic" in (a,b) else .55}"/>'
for l,(x,y) in XY.items():
    n=len(OFF[l]); w=172; net+=f'<rect x="{x-w/2:.0f}" y="{y-34:.0f}" width="{w}" height="68" rx="12" fill="{PAPER if labs[l]["release"]=="open" else INK}" stroke="{INK}" stroke-width="3"/>'+T(round(x),round(y)+9,l,26,700,INK if labs[l]['release']=='open' else '#ffffff','middle')
def camp(y,t,l): return T(860,y,t,28,700)+TL(860,y+38,l,23,1.36,fill=INK2)
join=lambda L:(', '.join(L[:-1])+' and '+L[-1])
camps=camp(352,'Anthropic’s circle',[join(OFF['Anthropic'])+'.','Five of ten barred pairs run through it.'])+camp(482,'OpenAI’s circle',[join(OFF['OpenAI'])+'.'])+camp(580,'SpaceX’s circle',[join(OFF['SpaceX'])+'.'])
camps+=camp(672,'On its own',['Meta. Its largest ties, such as buying','chips and cloud, fall short of the bar.'])+f'<path d="M860 786H{W2-72}" stroke="{LINE}" stroke-width="2"/>'
camps+=camp(836,'Softer grouping: shared embarrassment',['Closed labs share one safety argument, and','open-weight labs another. That bars no pair, but','every lab gets a tester from the other side.'])
TIES={('OpenAI','Microsoft'):('Microsoft owns about 24% of OpenAI,','which brought in about 11% of its latest revenue.'),('OpenAI','Amazon'):('Amazon invested $50 billion in OpenAI, which','has committed $138 billion to Amazon’s cloud.'),('OpenAI','Nvidia'):('Nvidia is a shareholder of OpenAI','and its main chip supplier.'),
('Anthropic','Google'):('Google owns 13.4% of Anthropic, which has','committed at least $121 billion to its cloud.'),('Anthropic','SpaceX'):('Anthropic agreed to pay SpaceX up to $120.5 billion:','reportedly 34.5% of its last quarter’s revenue.'),('Anthropic','Microsoft'):('Microsoft is a shareholder of Anthropic, which has','committed at least $47 billion to its cloud.'),
('Anthropic','Amazon'):('Amazon owns 14.6% of Anthropic, which has','committed at least $110 billion to its cloud.'),('Anthropic','Nvidia'):('Nvidia bought $10 billion of Anthropic stock at its','IPO; its chips run part of Anthropic’s computing.'),('Google','SpaceX'):('Google owns about 4% of SpaceX and pays it','$920 million a month for computing.'),('SpaceX','Nvidia'):('SpaceX chose to build only on Nvidia chips, by','Musk’s account; Nvidia owns about 1% of it.')}
assert {p for p in PAIRS if (G[p]['verdict']=='BARRED')!=(G[p[1],p[0]]['verdict']=='BARRED')}=={('Anthropic','Nvidia'),('SpaceX','Nvidia')} and G['Anthropic','Nvidia']['verdict']==G['SpaceX','Nvidia']['verdict']=='BARRED'
assert set(TIES)==set(PAIRS),set(TIES)^set(PAIRS)
order=[p for p in PAIRS if 'Anthropic' in p]+[p for p in PAIRS if 'Anthropic' not in p]; ty=1052
tab=f'<path d="M72 {ty-52}H{W2-72}" stroke="{LINE}" stroke-width="2"/>'+T(72,ty,'The tie behind each barred pair',30,700)
for k,p in enumerate(order):
    x=72+(k//5)*748; y=ty+62+(k%5)*126; q=[p[0],p[1]]
    if 'Anthropic' in p: q=['Anthropic',[z for z in p if z!='Anthropic'][0]]
    tab+=f'<rect x="{x}" y="{y-22}" width="6" height="86" rx="3" fill="{ACC if "Anthropic" in p else MUTE}"/>'+T(x+24,y,f'{q[0]} and {q[1]}',25,700)+TL(x+24,y+33,TIES[p],22,1.36,fill=INK2)
fy=H2-112
foot2=TL(72,fy,['A pair is barred by a 10% stake, 10% of revenue or a named key supplier, or by two smaller ties together (a 1% stake or more, 1% of revenue or more,','a billion-dollar contract). Contract sums cover several years; SpaceX’s can end early from 2027. In the Nvidia pairs with Anthropic and SpaceX, only testing Nvidia is barred.','Sources: company filings and press to Dec. 2026; the 34.5% is one unnamed customer in SpaceX’s filing, named as Anthropic by Bloomberg’s source. Made with Claude.'],19,1.5,fill=MUTE)
svg2=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" role="img" aria-label="{esc("Pairs of labs that money keeps apart: "+"; ".join(a+" and "+b for a,b in PAIRS))}"><rect width="{W2}" height="{H2}" fill="{PAPER}"/>'+head('RIVAL TESTING','Money spoils ten of the 28 possible pairings',['Lines join labs where an honest report could cost the tester a stake, a customer or a supplier.','Anthropic is tied to five of the other seven, Meta to none.'],W2,'2 / 2')+net+camps+tab+foot2+'</svg>'
(F/'card2.svg').write_text(svg2)
css=''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode((FONT/f).read_bytes()).decode()}) format('woff2');font-weight:100 900}}" for n,f in(('Newsreader','newsreader.woff2'),('Inter','inter.woff2')))
def page(svg): return f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{margin:0;background:{PAPER}}}svg{{display:block;width:100vw}}</style>{svg}'
(F/'card1.html').write_text(page(svg1)); (F/'card2.html').write_text(page(svg2)); print('card1 written',len(ARR),'arrows',len(PAIRS),'pairs off limits')
