"""The map of card 1 with larger words and no fine print, as "a first proposal". Same data, same arrows, same checks: it runs the first part of build.py.
python3 -I figure/build_proposal.py  -> figure/proposal.svg, proposal.html ; bash figure/render.sh proposal 1600 1820"""
from pathlib import Path
import base64
F=Path(__file__).resolve().parent; src=(F/'build.py').read_text().split("W,H=1600,1980;")[0]; g={'__file__':str(F/'build.py'),'__name__':'x'}; exec(compile(src,'build.py','exec'),g); globals().update({k:v for k,v in g.items() if not k.startswith('__')})
W,H=1600,1820; CW,CH=330,148
POS={'Anthropic':(237,440),'Mistral':(800,440),'OpenAI':(237,750),'Google':(1363,750),'Meta':(610,985),'Nvidia':(1020,985),'Thinking Machines':(420,1230),'Reflection':(785,1230),'Amazon':(1190,1230),'SpaceX':(237,1470),'Microsoft':(1363,1470)}
def card(l):
    x,y=POS[l]; closed=labs[l]['release']=='closed'; x0,y0=x-CW/2,y-CH/2; fg,sub=('#ffffff','#d8d4c9') if closed else (INK,INK2)
    n=sum(i==l for i,_ in ARR); say='tests nobody here' if n==0 else 'tests '+{1:'one lab',2:'two labs',3:'three labs'}[n]
    size=36 if len(l)<14 else 32
    return f'<g class="node"><rect x="{x0}" y="{y0}" width="{CW}" height="{CH}" rx="16" fill="{INK if closed else PAPER}" stroke="{INK}" stroke-width="3.5"/>'+T(x,y+2,l,size,700,fg,'middle',ls=-.6 if len(l)>13 else 0)+T(x,y+40,say,25,450,sub,'middle')+'</g>'
def edge(i,j,d,label=None,lx=0,ly=0,anchor='middle'):
    same=labs[i]['release']==labs[j]['release']; c,m=(ACC,'ma') if same else (BLUE,'mb'); dash=' stroke-dasharray="16 10"' if G[i,j]['verdict']=='FLAGGED' else ''
    DRAWN.add((i,j)); return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="6.5"{dash} marker-end="url(#{m})"/>'+(TL(lx,ly,label,26,1.2,w=550,fill=INK,anchor=anchor) if label else '')
DRAWN=set(); E=''
E+=edge('OpenAI','Anthropic','M140 676V519',['Direct rivals'],162,606,'start')
E+=edge('Mistral','Anthropic','M635 440H407')
E+=edge('Mistral','OpenAI','M720 514C690 640 520 610 340 670')
E+=edge('OpenAI','Google','M402 740H1193',['Top rivals'],800,722)
E+=edge('OpenAI','Meta','M310 824C310 930 350 985 440 985',['Meta shut ChatGPT','out of WhatsApp'],445,858,'start')
E+=edge('SpaceX','OpenAI','M140 1396V829',['Two','lawsuits','still open'],162,985,'start')
E+=edge('Microsoft','SpaceX','M1198 1490H407',['Musk sued Microsoft'],800,1528)
E+=edge('Google','Microsoft','M1470 824V1391',['Search','rivals'],1452,960,'end')
E+=edge('Google','Nvidia','M1215 824L1110 906',['Rival chips'],1128,862,'end')
E+=edge('Google','Amazon','M1370 824L1270 1151',['Cloud rivals'],1312,1090,'start')
E+=edge('Meta','Nvidia','M775 985H850',)
E+=edge('Reflection','Google','M860 1156C880 1090 1060 1112 1170 1092C1255 1076 1288 960 1292 829')
E+=edge('Reflection','Amazon','M950 1230H1020')
E+=edge('Reflection','Microsoft','M850 1304C890 1390 1050 1420 1193 1440')
E+=edge('Thinking Machines','SpaceX','M350 1304L290 1391')
E+=edge('Thinking Machines','Meta','M490 1156L545 1064')
assert DRAWN==set(ARR),set(ARR)^DRAWN
def legend(y):
    s=''; x=72
    for c,m,d,l,w in((ACC,'ma','','A rival tests it',290),(BLUE,'mb','','An outsider tests it',340),(BLUE,'mb',' stroke-dasharray="16 10"','Outsider and customer',0)):
        s+=f'<path d="M{x} {y-9}H{x+52}" stroke="{c}" stroke-width="6.5"{d} marker-end="url(#{m})"/>'+T(x+70,y,l,26,fill=INK2); x+=w+24
    return s
y=1628; rules=''
for k,(t,l) in enumerate([('1. No big money tie',['Money gets in the way','in 10 of the 28 pairs.']),('2. No swaps',['If you test a lab, it','never tests you.']),('3. One outsider',['Open labs check closed','ones, closed check open.'])]):
    rules+=T(72+k*510,y,t,32,700)+TL(72+k*510,y+38,l,26,1.3,fill=INK2)
foot=TL(72,1746,['Black: its strongest model is closed. White: anybody can download it. 42 line-ups score the same, this is one of them.','Sources: filings, court records, the labs’ reports and press to Dec. 23, 2026. Made with Claude, by Anthropic.'],21,1.45,fill=MUTE)
top=T(72,130,'Who should test whom? A first proposal',72,650,INK,fam='Newsreader',ls=-1.4)+TL(72,186,['Two testers for each of the eight AI labs that signed the White House accord.'],32,fill=INK2)
aria='A first proposal for which AI labs should test each other. '+' '.join(f'{i} tests {j}.' for i,j in ARR)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{defs()}'+top+legend(272)+E+''.join(card(l) for l in POS)+f'<path d="M72 1574H{W-72}" stroke="{LINE}" stroke-width="2"/>'+rules+foot+'</svg>'
(F/'proposal.svg').write_text(svg)
h=(F/'build.py').read_text(); css=''.join(f'@font-face{{font-family:"{n}";src:url(data:font/woff2;base64,{base64.b64encode((FONT/f).read_bytes()).decode()}) format("woff2");font-weight:100 900}}' for n,f in(('Inter','inter.woff2'),('Newsreader','newsreader.woff2')))
(F/'proposal.html').write_text(f'<!doctype html><meta charset="utf-8"><title>Who should test whom? A first proposal</title><style>{css}body{{margin:0;background:{PAPER}}}svg{{display:block;width:{W}px;height:{H}px}}</style>{svg}')
