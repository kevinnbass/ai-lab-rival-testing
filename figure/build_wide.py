"""The wide map: testers on the left, tested labs on the right, substitutes and labs kept out by money beside each. Data: DIR/<mode>_pairs.tsv, _seats.tsv, _run.json.
python3 -I figure/build_wide.py MODE [DIR] [NAME] [west|china]  (the last draws only the seats whose tested lab is from there: half of the same map)  -> figure/NAME.svg, NAME.html ; prints the size for figure/render.sh"""
import base64,csv,json,sys
from pathlib import Path
F=Path(__file__).resolve().parent; src=(F/'build.py').read_text().split("W,H=1600,1980;")[0]; g={'__file__':str(F/'build.py'),'__name__':'x'}; exec(compile(src,'build.py','exec'),g)
T,TL,esc,defs,PAPER,INK,INK2,MUTE,LINE,SOFT,ACC,BLUE,FONT=(g[k] for k in 'T TL esc defs PAPER INK INK2 MUTE LINE SOFT ACC BLUE FONT'.split())
mode=sys.argv[1]; D=Path(sys.argv[2]) if len(sys.argv)>2 else F.parent/'data/wide'; NAME=sys.argv[3] if len(sys.argv)>3 else f'wide_{mode}'
rd=lambda p:list(csv.DictReader(open(p,newline=''),delimiter='\t')); labs={l['lab']:l for l in rd(D/'labs.tsv')}; P={(r['tester'],r['target']):r for r in rd(D/f'{mode}_pairs.tsv')}; ST=rd(D/f'{mode}_seats.tsv'); RUN=json.load(open(D/f'{mode}_run.json'))
NEW=NAME.startswith('all')   # the comprehensive maps: clearer legend
PART=sys.argv[4] if len(sys.argv)>4 else ''; assert PART in('','west','china')
if PART: ST=[s for s in ST if (labs[s['target']]['home']=='China')==(PART=='china')]
BIG=bool(PART) or len({s['target'] for s in ST})>24   # more than 24 rows: smaller rows, China's labs in two groups
def grp(l):
    h,c=labs[l]['home'],labs[l]['release']=='closed'
    return ('China' if not BIG else 'China, closed models' if c else 'China, open models') if h=='China' else 'Europe and Canada' if h!='US' else 'US, closed models' if c else 'US, open models'
ORDER=['US, closed models','US, open models','Europe and Canada','China','China, closed models','China, open models']; seq=list(labs)
targets=[l for q in ORDER for l in seq if grp(l)==q and any(s['target']==l for s in ST)]; testers=[l for q in ORDER for l in seq if grp(l)==q and any(s['tester']==l for s in ST)]
idle=[l for l in RUN['testers'] if l not in testers]
W=1600; TOP=360; RH=60 if PART=='china' else 64 if PART else 56 if BIG else 60 if mode=="full" else 65; GG=42; BW=204; BH=44 if BIG else 46; XL=72; XR=596; XS=822; XB=1046; XM=1314
def rows(L,rh,gap):
    y=TOP; pos={}; heads=[]; last=None
    for l in L:
        if grp(l)!=last:
            y+=gap if last is None else gap+8; heads.append((grp(l),y-BH/2-14)); last=grp(l)
        pos[l]=y; y+=rh
    return pos,heads,y-rh/2
py,ph,bot=rows(targets,RH,GG); n=len(testers); ng=len({grp(l) for l in testers}); testers.sort(key=lambda i:(ORDER.index(grp(i)),sum(py[s['target']] for s in ST if s['tester']==i)/sum(s['tester']==i for s in ST))); rh=(bot-TOP-GG-(ng-1)*(GG+8)-RH/2)/max(n-1,1); ty,th,_=rows(testers,rh,GG); TBH=min(BH,rh-6) if PART else BH   # testers may stand closer than the labs they test
def box(x,y,l,sub='',BH=BH):
    c=labs[l]['release']=='closed'; return f'<g class="node" data-lab="{esc(l)}"><rect x="{x}" y="{y-BH/2:.1f}" width="{BW}" height="{BH}" rx="11" fill="{INK if c else PAPER}" stroke="{INK}" stroke-width="3"/>'+T(x+16,round(y+8.5,1),l,24 if len(l)<14 else 19.5,700,'#ffffff' if c else INK)+(T(x+BW-14,round(y+8,1),sub,20,600,'#cfcbc0' if c else MUTE,'end') if sub else '')+'</g>'
E=''; out={i:sorted([s['target'] for s in ST if s['tester']==i],key=lambda j:py[j]) for i in testers}
draw=sorted(ST,key=lambda s:s['fixed']=='yes')
for s in draw:
    i,j=s['tester'],s['target']; k=out[i].index(j); a=ty[i]+(k-(len(out[i])-1)/2)*min(13,44/max(len(out[i]),1)); two=[x for x in ST if x['target']==j]; b=py[j]+(-12 if two.index(s)==0 else 12)
    c,m=(ACC,'ma') if s['kind']=='rival' else (BLUE,'mb'); fx=s['fixed']=='yes'; dash=' stroke-dasharray="13 8"' if P[i,j]['verdict']=='FLAGGED' else ''; x1,x2=XL+BW+3,XR-5; dx=(x2-x1)*.5
    E+=f'<g class="edge" data-from="{esc(i)}" data-to="{esc(j)}"><path d="M{x1} {a:.1f}C{x1+dx:.0f} {a:.1f} {x2-dx:.0f} {b:.1f} {x2} {b:.1f}" fill="none" stroke="{c}" stroke-width="4.6" stroke-opacity="{1 if fx else .5}"{dash} marker-end="url(#{m}{"" if fx else "p"})"/></g>'
def wide(s): return sum(.86 if c in 'mwMW' else .29 if c in 'iljI.,: ' else .38 if c in 'tfr' else .68 if c.isupper() else .575 for c in s)   # rough width in ems
def fit(names,width,lines=2):
    o=['']
    for k,x in enumerate(names):
        w=x+(',' if k<len(names)-1 else '')
        if wide(o[-1]+' '+w)>width and o[-1]: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    assert len(o)<=lines,(names,o); return o
side=''
seated={j:[s for s in ST if s['target']==j] for j in targets}
for j in targets:
    b=[r['tester'] for r in sorted((r for (i,k),r in P.items() if k==j and r['role']=='bench' and r['bench_note']=='-'),key=lambda r:int(r['bench_rank']))][:3]
    m=[i for (i,k),r in P.items() if k==j and r['role']=='barred' and int(r['SKILL'])>=2]
    rest=[i for i in RUN['testers'] if i!=j and i not in m]
    if not NEW and (len(m)>5 or len(', '.join(m))>46): m=['All but '+rest[0]]+rest[1:] if len(rest)<len(m) and (len(rest)<5 or RH>62) else m
    for x,names,none in((XB,b,'Nobody'),(XM,m,'Nobody')):
        px=(XM-XB if x==XB else W-72-XM)-14; fs=19.5; w=px/fs
        try: L=fit(names or [none],w)
        except AssertionError:
            try: fs=17; L=fit(names,px/fs,3 if RH>62 else 2)
            except AssertionError: fs=19.5; L=[f'{len(names)} labs, {names[0]} and',f'{names[1]} among them']   # the page's table lists them all
        side+=TL(x,round(py[j]+{1:7,2:-5,3:-14}[len(L)],1),L,fs,1.26,fill=INK2 if names else MUTE)
    for k,s in enumerate(seated[j]):
        yy=py[j]+(-12 if k==0 else 14); side+=f'<rect x="{XS}" y="{yy-7:.1f}" width="13" height="13" rx="3" fill="{ACC if s["kind"]=="rival" else BLUE}"/>'+T(XS+22,round(yy+6,1),s['tester'],19.5,650)
    side+=f'<path d="M{XR} {py[j]+RH/2:.1f}H{W-72}" stroke="{LINE}" stroke-width="1.5"/>'
hd=lambda x,t:T(x,TOP-44,t,21,700); heads=hd(XL,'These labs test')+hd(XR,'these labs')+hd(XS,'Its two testers')+hd(XB,'Substitutes, in order')+hd(XM,'Barred by money')
for (t,y) in th: heads+=T(XL,round(y,1),t,18,600,MUTE)
for (t,y) in ph: heads+=T(XR,round(y,1),t,18,600,MUTE)
boxes=''.join(box(XL,ty[l],l,BH=TBH) for l in testers)+''.join(box(XR,py[l],l) for l in targets)
def legend(y):
    s=''; x=XL
    for c,m,d,o,l,w in((ACC,'ma','',1,*(('Rival: same release style',368) if NEW else ('Rival: same kind of lab',330))),(BLUE,'mb','',1,*(('Outsider: the other style',368) if NEW else ('Outsider: other kind',300))),*([(BLUE,'mb',' stroke-dasharray="13 8"',1,'Money tie short of the bar',376 if NEW else 330)] if any(P[s['tester'],s['target']]['verdict']=='FLAGGED' for s in ST) else []),(BLUE,'mbp','',.5,'Pale, either color: seat could swap',0)):
        s+=f'<path d="M{x} {y-7}H{x+48}" stroke="{c}" stroke-opacity="{o}" stroke-width="5"{d} marker-end="url(#{m})"/>'+T(x+62,y,l,21,fill=INK2); x+=w
    return s
CFG={k:v for f in('wide_text.json','all_text.json') if (F/f).is_file() for k,v in json.load(open(F/f)).items()}.get(NAME,{})
title=CFG.get('title','DRAFT'); sub=CFG.get('sub',['draft']); foot=CFG.get('foot',['draft']); H=int(bot+66+len(foot)*26+34)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title+". "+" ".join(s["tester"]+" tests "+s["target"]+"." for s in ST))}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{defs()}'+T(72,112,title,56,650,INK,fam='Newsreader',ls=-1.1)+TL(72,164,sub,27,fill=INK2)+legend(266)+heads+E+boxes+side+TL(72,round(bot+58,1),foot,17,1.5,fill=MUTE)+'</svg>'
css=''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode((FONT/f).read_bytes()).decode()}) format('woff2');font-weight:100 900}}" for n,f in(('Newsreader','newsreader.woff2'),('Inter','inter.woff2')))
(F/f'{NAME}.svg').write_text(svg); (F/f'{NAME}.html').write_text(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{margin:0;background:{PAPER}}}svg{{display:block;width:100vw}}</style>{svg}')
print(NAME,W,H,'| testers',len(testers),'targets',len(targets),'seats',len(ST),'| qualified but idle:',idle)
