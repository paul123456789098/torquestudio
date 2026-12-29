import json,sys; sys.path.insert(0,'/home/claude/film'); import film
from moves import N; T=[['p',k] for k in 'HVMTCGRFX']; E=[['c',m,i] for m,n in N.items() for i in range(n)]; a=[x for x in E if x[2]%2==0 or x[2]==N[x[1]]-1]; b=[x for x in E if x not in a]
T+=[['b','T'],['k','T']]+[['a',k,j] for k in 'HVCGR' for j in range(9)]
json.dump(dict(takes=T+a+b,plate=[2880,1620,192],frame=[2304,1296,64],small=['MT','TF','FX']),open('/home/claude/film/plan.json','w')); print(len(T),len(a),len(b))
