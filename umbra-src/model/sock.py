# the fabric that carries on under the foot: a thin closed liner between the insole and the upper, inside everything that sticks through the foam cup
import numpy as np, json, cv2
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d, minimum_filter1d, maximum_filter1d
R='../out/raw/'; rd=lambda k,e,t,c: np.fromfile(R+k+e,t).reshape(-1,c)
iv=rd('insole','.v',np.float32,3); inf=rd('insole','.f',np.uint32,3)
S=8; ox,oy=-10,-70; m=np.zeros((int(140*S),int(320*S)),np.uint8)
P=((iv[:,:2]-[ox,oy])*S).astype(np.int32)
for t in inf: cv2.fillConvexPoly(m,P[t],255)
c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float)/S+[ox,oy]
def even(c,n):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[c,c[:1]],axis=0),axis=1))]; q=np.r_[c,c[:1]]; s=np.linspace(0,d[-1],n,endpoint=False); return np.c_[np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])],d[-1]
M=480; c,L=even(c,M); c=np.c_[gaussian_filter1d(c[:,0],3,mode='wrap'),gaussian_filter1d(c[:,1],3,mode='wrap')]
T=np.roll(c,-1,0)-np.roll(c,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[T[:,1],-T[:,0]]
if ((c-c.mean(0))*N).sum()<0: N=-N
top=cKDTree(iv[:,:2]); zb=np.array([iv[top.query_ball_point(p,3.0),2].max() for p in c]); zb=gaussian_filter1d(zb,4,mode='wrap')
sv=rd('shell','.v',np.float32,3); sa=rd('shell','.a',np.uint8,4); sv=sv[sa[:,3]>127]; sa=sa[sa[:,3]>127]
ob=np.concatenate([rd(k,'.v',np.float32,3) for k in ('upper','trim','plate','lower')])
LV=np.arange(-3,42,1.5); K=len(LV)
def nearest(V,r=2.3):
    out=np.full((M,K),np.nan); zt=cKDTree(V)
    for i in range(M):
        q=zt.query_ball_point(np.r_[c[i],zb[i]+18],34); W=V[q]; d=W[:,:2]-c[i]; t=d@N[i]; u=np.abs(d@T[i]); h=W[:,2]-zb[i]; ok=(u<r)&(t>-15)&(t<16); t=t[ok]; h=h[ok]
        for k,l in enumerate(LV):
            a=np.abs(h-l)<1.1
            if a.any(): out[i,k]=t[a].min()
    return out
A=nearest(sv,1.6); B=nearest(ob)
low=np.array([LV[np.where(np.isfinite(A[i]))[0]].min() if np.isfinite(A[i]).any() else 99 for i in range(M)])
over=np.where(np.isfinite(A)&np.isfinite(B)&(B<A+.6),LV[None],-9).max(1)
print('L',L,'zb',zb.min(),zb.max(),'shell starts',low.min(),low.max(),'cup pokes up to',over.min(),over.max())
hi=np.maximum(over,low)+4.5; hi=np.minimum(gaussian_filter1d(maximum_filter1d(hi,13,mode='wrap'),5,mode='wrap'),39.)
C=np.fmin(A,B); 
for i in range(M):   # below the fabric and where nothing is near: straight down to the insole
    g=np.isfinite(C[i]); C[i]=np.interp(LV,LV[g],C[i][g]) if g.any() else 0.
k2=int(np.argmin(abs(LV-3.0))); C[:,:k2]=C[:,k2:k2+1]; C=np.minimum(C,1.2+LV[None]*.25)
C=minimum_filter1d(minimum_filter1d(C,11,axis=0,mode='wrap'),3,axis=1,mode='nearest'); C=gaussian_filter1d(gaussian_filter1d(C,2.2,axis=0,mode='wrap'),1.0,axis=1,mode='nearest')-.9
RW=16; V=[];U=[];TH=[]; s=np.arange(M)*L/M
for r in range(RW):
    f=r/(RW-1); h=-2.6+(hi+2.6)*f; t=np.array([np.interp(h[i],LV,C[i]) for i in range(M)]); sh=np.array([np.interp(h[i],LV[np.isfinite(A[i])],A[i][np.isfinite(A[i])]) if np.isfinite(A[i]).any() else t[i] for i in range(M)]); w=np.clip((f-.72)/.28,0,1); w=w*w*(3-2*w); t=t*(1-w)+np.maximum(np.minimum(sh,t+3)-.12,t)*w
    V.append(np.c_[c+N*t[:,None],zb+h]); U.append(np.c_[s,h]); TH.append(1.3-1.0*np.clip((h-low+3.0)/2.5,0,1))
I=np.stack(V); th=1.3
def nrm(G):
    a=np.roll(G,-1,1)-np.roll(G,1,1); b=np.gradient(G,axis=0); n=np.cross(a,b); n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-6); 
    if (n[...,:2]*N[None]).sum()>0: n=-n
    return n
ni=nrm(I); O=I-ni*np.stack(TH)[...,None]; no=-ni
v=np.concatenate([I.reshape(-1,3),O.reshape(-1,3)]); n=np.concatenate([ni.reshape(-1,3),no.reshape(-1,3)]); uv=np.concatenate([np.stack(U).reshape(-1,2)]*2)
F=[]; k=RW*M; idx=lambda r,i,o: o*k+r*M+(i%M)
for r in range(RW-1):
    for i in range(M):
        a,b,d,e=idx(r,i,0),idx(r,i+1,0),idx(r+1,i,0),idx(r+1,i+1,0); F+=[[a,d,b],[b,d,e]]; a,b,d,e=(x+k for x in (a,b,d,e)); F+=[[a,b,d],[b,e,d]]
for r in (0,RW-1):
    for i in range(M):
        a,b,d,e=idx(r,i,0),idx(r,i+1,0),idx(r,i,1),idx(r,i+1,1); q=[[a,b,d],[b,e,d]]; F+=q if r==0 else [x[::-1] for x in q]
F=np.array(F,np.uint32); vol=(np.einsum('ij,ij->i',v[F[:,0]],np.cross(v[F[:,1]],v[F[:,2]]))/6).sum()
if vol<0: F=F[:,::-1]
fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]); print('vol cm3',abs(vol)/1000,'normals agree',(np.einsum('ij,ij->i',fn,n[F[:,0]])>0).mean())
ks=cKDTree(sv); _,j=ks.query(v,k=6); ao=sa[j].mean(1)[:,:2]; f=np.tile(np.repeat(np.linspace(0,1,RW),M),2); ao=ao*(.62+.38*np.clip(f*2.2,0,1))[:,None]
a=np.c_[np.clip(ao,8,255).astype(np.uint8),np.full(len(v),255,np.uint8),np.full(len(v),255,np.uint8)]
v.astype(np.float32).tofile(R+'sock.v'); n.astype(np.float32).tofile(R+'sock.n'); F.astype(np.uint32).tofile(R+'sock.f'); a.astype(np.uint8).tofile(R+'sock.a'); uv.astype(np.float32).tofile(R+'sock.uv')
J=json.load(open(R+'meta.json')); J['sock']={'nv':len(v),'nf':len(F),'uv':True,'uv2':False,'cm3':None}; json.dump(J,open(R+'meta.json','w'),indent=1); print(len(v),len(F),v.min(0),v.max(0))
