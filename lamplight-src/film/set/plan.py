import json,sys; sys.path.insert(0,'/home/claude/film'); import film
from moves import N; T=[[q,k] for k in 'HVCGRMT' for q in 'uo']+[['p','F'],['p','X']]; E=[['c',m,i] for m,n in N.items() for i in range(n)]; a=[x for q in ('HV','VC','CG','GR','RM','MT','TF','FX') for x in E if x[1]==q]; b=[]   # move by move: a finished one can be packed for the page at once
T+=[['m','F'],['m','X']]+[['b','T'],['k','T']]+[['a',k,j] for k in 'HVCGR' for j in range(9)]
json.dump(dict(takes=T+a+b,plate=[2880,1620,192],frame=[2304,1296,64],small=['MT','TF','FX']),open('/home/claude/film/plan.json','w')); print(len(T),len(a),len(b))
