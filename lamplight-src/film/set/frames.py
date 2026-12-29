# where along every move the frames stand: closer together where near things pass by
import sys,json,math; sys.path.insert(0,'/home/claude/film'); import numpy as np
import film as FI,moves as MV; from film import *
Z=json.load(open('/home/claude/film/near.json')); Z['HV']=[(0,[4.1]*4),(1,[4.15]*4)]; Z['VC']=[(0,[4.17]*4),(1,[4.37]*4)]
STEP=dict(HV=.055,VC=.0455,CG=.047,GR=.060,RM=.064,MT=.071,TF=.086,FX=.086); MIN=dict(CG=45); o={}; tot=0
for k in ('HV','VC','CG','GR','RM','MT','TF','FX'):
    S=np.linspace(0,1,1601); C=[MV.at(k[0],k[1],float(x))['cam'] for x in S]; P=np.array([c['p'] for c in C]); f=np.array([c['mm']/36 for c in C]); A=np.array([(c['yaw'],c['pit']) for c in C]); dp=np.linalg.norm(np.diff(P,axis=0),axis=1); da=np.radians(np.hypot(np.diff(A[:,0])*np.cos(np.radians(A[1:,1])),np.diff(A[:,1]))); sm=(S[1:]+S[:-1])/2
    z=np.exp(np.interp(sm,[q[0] for q in Z[k]],[math.log(q[1][1]) for q in Z[k]])); m=dp/z*f[1:]+da*f[1:]*.42; c=np.concatenate([[0],np.cumsum(m)])
    n=max(MIN.get(k,0),int(math.ceil(c[-1]/STEP[k]))+1,17); w=np.concatenate([[0],np.cumsum(m+c[-1]*np.diff(S)*(.55 if k=='CG' else .15))]); u=np.interp(np.linspace(0,w[-1],n),w,S); u[0]=0;u[-1]=1; o[k]=[round(float(v),5) for v in u]; tot+=n; print(k,n,'total %.2f'%c[-1],'turn %.0f'%math.degrees(da.sum()),'steps',[round(float(v),3) for v in np.diff(u)][::max(1,n//8)])
json.dump(o,open('/home/claude/film/frames.json','w')); print(tot,'frames')
