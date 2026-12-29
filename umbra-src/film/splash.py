# water thrown out from under the sole: a sheet that tears into threads and drops. millimetres and milliseconds
import numpy as np, os
try: import cv2; from scipy.ndimage import gaussian_filter
except ImportError: cv2=None; from plain import gaussian_filter
KEPT=os.environ.get('UMBRA_ROOT','/home/claude/umbra/')+'out/outline.npz'
def field(shape,sig,seed): r=np.random.default_rng(seed); a=gaussian_filter(r.standard_normal(shape),sig,mode=('wrap','nearest')); return a/(a.std()+1e-9)
def outline(P,z=7.):
    """contour of everything lower than z, counter-clockwise, evenly spaced: points, outward normals"""
    if cv2 is None: D=np.load(KEPT); return D['c'],D['N'],D['t'],float(D['L'])
    q=P[P[:,2]<z][:,:2]; S=2; o=q.min(0)-20; W,H=((q.max(0)+20-o)*S).astype(int); m=np.zeros((H,W),np.uint8); c=((q-o)*S).astype(int); m[c[:,1],c[:,0]]=255; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((23,23),np.uint8)); k=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(float)/S+o
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[k,k[:1]],axis=0),axis=1))]; n=720; s=np.linspace(0,d[-1],n,endpoint=False); kk=np.r_[k,k[:1]]; c=np.c_[np.interp(s,d,kk[:,0]),np.interp(s,d,kk[:,1])]
    for i in (0,1): f=np.fft.rfft(c[:,i]); f[15:]=0; c[:,i]=np.fft.irfft(f,n)
    t=np.roll(c,-1,0)-np.roll(c,1,0); t/=np.linalg.norm(t,axis=1,keepdims=True); N=np.c_[t[:,1],-t[:,0]]
    if ((c-c.mean(0))*N).sum()<0: N=-N
    return c,N,t,d[-1]
CACHE={}
def splash(c,N,T,t,seed=1,V0=9.6,power=1.,forward=.18,gravity=9.81,dur=17.,rise=31.,late=None,breakup=44.,fine=0.,few=.26,least=.60,lace=.30):
    """state of the water t ms after the first touch -> (points of the connected water, radii), (drops, radii, velocities m/s).
    the same seed gives the same splash at every t; late: ms by which each point of the outline touches later"""
    n=len(c); K=250; tau=np.linspace(0,dur,K); up=3; S=n*up; key=(S,K,seed)
    if key not in CACHE:
        r=np.random.default_rng(seed); CACHE.clear(); CACHE[key]=dict(A=field((S,K),(64,44),seed+3),a=field((S,K),(27,26),seed+1),b=field((S,K),(12,17),seed+2),g=field((S,K),(4.5,11),seed+4),mod=np.clip(.42+.55*field((S,K),(95,34),seed+5),0,1.25),side=field((S,1),(90,1),seed+6)[:,0],u=r.random((S,K)),q=r.random((S,K)),z=r.standard_normal((S,K)),j=r.standard_normal((S,K,3)),
            th=field((S,K),(2.1,34),seed+7),th2=field((S,K),(3.4,60),seed+8),bd=field((S,K),(2.2,3.2),seed+9),cap=field((S,K),(6,6),seed+10),w=r.random((S,K)),k=r.random((S,K)),e=r.standard_normal((S,K)))
    F=CACHE[key]; A,a,b,g,mod=(F[k] for k in ('A','a','b','g','mod'))
    f=np.arange(S)/up; i0=f.astype(int)%n; w=(f%1)[:,None]; C=c[i0]*(1-w)+c[(i0+1)%n]*w; Nn=N[i0]*(1-w)+N[(i0+1)%n]*w; Tt=T[i0]*(1-w)+T[(i0+1)%n]*w; lt=0 if late is None else (late[i0]*(1-w[:,0])+late[(i0+1)%n]*w[:,0])[:,None]
    amp=np.clip(1+.40*F['side'],.22,1.95)[:,None]; V=V0*power*np.exp(-tau/7.0)[None]*amp*np.clip(1+.21*a+.12*b*mod+.030*lace*g*mod+.020*lace*F['th'],.15,2.4); el=np.radians(np.clip(rise+13*A+7*a+4*b*mod+1.4*lace*F['cap']+1.1*tau[None],5,72)); hor=V*np.cos(el); ver=V*np.sin(el)
    dirx=Nn[:,None]*(1+0*tau[None,:,None])+Tt[:,None]*(.17*A+.18*a+.10*b*mod+.02*g*mod)[...,None]; dirx/=np.linalg.norm(dirx,axis=2,keepdims=True); age=t-tau[None]-lt; live=age>0; age=np.maximum(age,0)
    drag=1/(1+age*.0035*V); X=C[:,None]+dirx*(hor*age*drag)[...,None]; X[...,0]+=forward*V*age*drag; Z=.4+ver*age*drag-.5*gravity*age**2*1e-3
    dist=np.hypot(hor*age,ver*age); thin=(1.35*np.exp(-dist/70)+.50)*(1+.16*F['cap']); tear=.38*A+.80*a+.52*b*mod+.44*lace*g*mod-1.55+dist/breakup; rad=np.where(tear<0,thin*(1+.85*np.exp(-(tear/.14)**2)),0)
    # where the sheet has gone, threads are left along the flight; they thin out, bead and part
    lig=np.maximum(F['th']-1.25-.55*(1-lace),F['th2']-1.55-.25*(1-lace)); thr=np.where((tear>=0)&(lig>0),np.clip(.62+.55*np.minimum(lig,1)+.34*F['bd']-.20*tear,0,1.5),0); rad=np.maximum(rad,np.where(thr>.47,thr,0))
    gap=np.maximum(np.hypot(np.linalg.norm(np.roll(X,-1,0)-X,axis=2),np.roll(Z,-1,0)-Z),np.hypot(np.linalg.norm(np.roll(X,1,0)-X,axis=2),np.roll(Z,1,0)-Z)); rad=np.where((gap<2.6)&(tear<0),np.maximum(rad,np.where(rad>0,.60*gap,0)),rad); rad=np.where((gap>=2.6)&(tear<0),0,rad); torn=(tear>=0)|((gap>=2.6)&(dist>14)) # stretched too thin: it breaks
    rad=np.where(live&(Z>-.5),rad,0); m=rad>.42; body=np.c_[X[m],Z[m]]; br=rad[m]
    q=np.where(live&(Z>.3)&torn&(F['u']<(.020+.060*F['q']**3)*few)); D=np.c_[X[q],Z[q]]; R=np.clip(np.exp(-.18+.62*F['z'][q]),least,3.4); D=D+F['j'][q]*np.clip(dist[q]*.045,.4,8)[:,None]; ag=np.broadcast_to(age,(S,K))[q]; vv=np.c_[dirx[q]*hor[q][:,None],(ver[q]-gravity*ag*1e-3)[:,None]]
    if fine: # the dust of it: far finer, a little faster, spread wider
        p=np.where(live&(dist>9)&(F['w']<.045*fine*np.clip(dist/60,.15,1))); e=F['e'][p]; k=1+.38*F['k'][p]; P2=np.c_[C[p[0]]+(X[p]-C[p[0]])*k[:,None],Z[p]*k]+F['j'][p]*np.clip(dist[p]*.10,1.,14)[:,None]; R2=np.clip(np.exp(-2.05+.38*e),.07,.30); a2=np.broadcast_to(age,(S,K))[p]; v2=np.c_[dirx[p]*hor[p][:,None],(ver[p]-gravity*a2*1e-3)[:,None]]*k[:,None]; D=np.r_[D,P2]; R=np.r_[R,R2]; vv=np.r_[vv,v2]
    ok=D[:,2]>.3
    return (body,br),(D[ok],R[ok],vv[ok])
def drops_mesh(P,R,V=None,smear=0.,seg=(12,8)):
    """a ball for every drop, stretched along its flight; smear: exposure in ms"""
    a,b=seg; th=np.linspace(0,2*np.pi,a,endpoint=False); ph=np.linspace(0,np.pi,b+1)[1:-1]; u=np.stack([np.outer(np.sin(ph),np.cos(th)),np.outer(np.sin(ph),np.sin(th)),np.outer(np.cos(ph),np.ones(a))],-1).reshape(-1,3); u=np.r_[u,[[0,0,1],[0,0,-1]]]; m=len(u); f=[]
    for j in range(b-2):
        for i in range(a): f+=[(j*a+i,(j+1)*a+i,(j+1)*a+(i+1)%a),(j*a+i,(j+1)*a+(i+1)%a,j*a+(i+1)%a)]
    for i in range(a): f+=[(m-2,i,(i+1)%a),(m-1,(b-2)*a+(i+1)%a,(b-2)*a+i)]
    f=np.array(f); k=len(P); r=np.random.default_rng(3); X=u[None]*R[:,None,None]*(1+r.normal(0,.10,(k,1,3)))
    if V is not None and smear>0: s=np.linalg.norm(V,axis=1); d=V/(s[:,None]+1e-9); al=(X*d[:,None]).sum(-1,keepdims=True); X=X+d[:,None]*al*(s*smear/2/R)[:,None,None]
    return (X+P[:,None]).reshape(-1,3),(f[None]+np.arange(k)[:,None,None]*m).reshape(-1,3)
