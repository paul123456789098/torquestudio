import json,sys; sys.path.insert(0,'/home/claude/film')
N=dict(HV=36,VC=36,CG=44,GR=36,RM=36,MT=36,TF=48,FX=48); T=[['p',k] for k in 'HVMTCGRFX']; E=[['c',m,i] for m,n in N.items() for i in range(n)]; a=[x for x in E if x[2]%2==0 or x[2]==N[x[1]]-1]; b=[x for x in E if x not in a]
T+=[['b','T'],['k','T']]+[['a',k,j] for k in 'HVCGR' for j in range(9)]
json.dump(dict(takes=T+a+b,plate=[2880,1620,192],frame=[1920,1080,64]),open('/home/claude/film/plan.json','w')); print(len(T),len(a),len(b))
