# where every ball of the pour is at every frame of the film: the page moves them itself, so time can stand anywhere between two frames
import numpy as np, json, zlib, base64
F='/home/claude/work/film/'; Z=np.load(F+'simB.npz'); P=Z['BPF'].astype('f')*.002; F0=226; A,B=232,448; Q_=.005
cam=json.load(open(F+'out/cam_b.json')); C=np.array([cam['cam'][q-cam['f0']][:3] for q in range(286,400,2)]); N=np.array([P[min(max(q-F0,0),len(P)-1)] for q in range(286,400,2)]); near=np.linalg.norm(N-C[:,None],axis=2).min(0)
X=P[A-F0:B-F0+1].copy(); X[:,near<1.05]=[0,0,-60]; al=X[...,2]>-10; use=al.any(0); X=X[:,use]; al=al[:,use]; I=np.round(X/Q_).astype('i4'); n=I.shape[1]; born=np.zeros(n,int); dead=np.zeros(n,int); gaps=0
for k in range(n):
    w=np.where(al[:,k])[0]; born[k],dead[k]=w[0],w[-1]; gaps+=(len(w)!=w[-1]-w[0]+1); I[:w[0],k]=I[w[0],k]; I[w[-1]+1:,k]=I[w[-1],k]
d=np.diff(I,axis=0,prepend=0).astype('<i2'); assert (np.cumsum(d.astype('i4'),0)==I).all(); u=d.view('u1').reshape(*d.shape,2); raw=np.concatenate([u[...,1].ravel(),u[...,0].ravel(),born.astype('u1'),dead.astype('u1')]).tobytes()
c=zlib.compressobj(9,zlib.DEFLATED,-15); b=c.compress(raw)+c.flush(); json.dump(dict(f0=A,m=len(I),n=n,q=Q_,b=base64.b64encode(b).decode()),open('/home/claude/work/site/a/pour.json','w'),separators=(',',':')); print('balls',n,'frames',len(I),'with gaps',gaps,'KB',len(b)//1000)
