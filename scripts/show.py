import csv,sys
r=list(csv.DictReader(open(sys.argv[1]),delimiter='\t')); L=[]
[L.append(x['tester']) for x in r if x['tester'] not in L]; g={(x['tester'],x['target']):x for x in r}
print('%-18s'%'tester\\target',*['%6s'%x[:6] for x in L])
for i in L: print('%-18s'%(i+' s'+next(x['SKILL'] for x in r if x['tester']==i)),*['%6s'%('-' if i==j else {'BARRED':'X','FLAGGED':'f','CLEAR':''}[g[i,j]['verdict']]+g[i,j]['value']+{'lead':'*','second':"'",'-':''}[g[i,j]['role']]) for j in L])
