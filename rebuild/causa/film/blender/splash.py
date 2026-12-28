# the disc hits the water: sheets thrown to both sides like from under a wheel, drops torn off their edges, wet sand
import numpy as np
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smooth_noise(r,n,k,o=4): # 1d periodic-free noise
    x=np.linspace(0,1,n); y=np.zeros(n); a=1.; q=0
    for i in range(o): m=max(2,int(k*2**i)); y+=a*np.interp(x,np.linspace(0,1,m+1),r.normal(size=m+1)); q+=a; a*=.55
    return y/q
class Splash:
    def __init__(s,L,R=2.6,half=.46,v=4.9,seed=2):
        s.L=np.array(L,float); s.R=R; s.h=half; s.v=v; s.r=np.random.default_rng(seed); r=s.r; s.side={}
        N=900
        for sd in (-1,1): s.side[sd]=dict(u=smooth_noise(r,N,7,5),b=smooth_noise(r,N,5,4),f=smooth_noise(r,N,26,4),x=smooth_noise(r,N,6,3))
    def launch(s,sd,q,t): # q 0..1 along the contact, t moment of leaving -> start and speed
        Q=s.side[sd]; i=q*(len(Q['u'])-1); g=lambda k:np.interp(i,np.arange(len(Q['u'])),Q[k]); a=(q-.5)*2
        U=(11.2*np.exp(-t/.30)+1.0)*(1+.17*g('u')+.12*g('f'))*(1-.26*np.abs(a)**2.2); be=np.radians(53+9*g('b')-12*np.abs(a)); fan=1.42*a*np.abs(a)**.25+.14*g('x')
        x0=s.L[0]+s.v*t+a*1.35; y0=s.L[1]+sd*(s.h+.06); vz=U*np.sin(be); h=U*np.cos(be); vy=sd*h*np.cos(fan); vx=h*np.sin(fan)+s.v*.34
        return np.stack([x0,y0+0*x0,.02+0*x0],-1),np.stack([vx,vy,vz],-1)
    def sheets(s,T,nq=420,nt=170,tm=.34):
        out=[]
        for sd in (-1,1):
            q=np.linspace(.0,1.,nq); e=min(T,tm); t=np.linspace(0,e,nt); Q,Tt=np.meshgrid(q,t,indexing='ij'); p,v=s.launch(sd,Q.ravel(),Tt.ravel()); a=(T-Tt.ravel())[:,None]; k=.32; d=(1-np.exp(-k*a))/k; X=p+v*d; X[:,2]-=4.905*a[:,0]**2*.94; hole=np.clip(.10+1.05*(a[:,0]/max(T,.05))**2.6*min(1,T/.30)+.8*np.abs(Q.ravel()-.5)**3*4+.35*ss(.75,1.,Tt.ravel()/tm),0,1.4); X[:,2]=np.where(X[:,2]<-.02,-.02,X[:,2]); hole=np.where(X[:,2]<.0,1.4,hole); out.append((X,hole,(nq,nt)))
        return out
    def drops(s,T,n=420000,seed=9):
        r=np.random.default_rng(seed); sd=np.where(r.random(n)<.5,-1,1); q=np.clip(.5+.27*r.normal(size=n),0,1); t=np.minimum(r.exponential(.13,n),max(T-.004,.004)*r.random(n)**.35 if False else 10.); keep=(t<T*.97)&(t<.42); sd,q,t=sd[keep],q[keep],t[keep]; n=len(q); P=np.zeros((n,3)); V=np.zeros((n,3))
        for k in (-1,1): m=sd==k; P[m],V[m]=s.launch(k,q[m],t[m])
        a=T-t; born=r.random(n)**.45*a; j=r.normal(size=(n,3))*np.array([1.,1.,1.]); sc=(.35+1.5*r.random(n)**3)[:,None]; V2=V*(1+.10*r.normal(size=n))[:,None]; rad=np.minimum(.0034*np.exp(.62*r.normal(size=n)),.013); drag=np.clip(.0022/rad,.05,2.6); d=((1-np.exp(-drag*a))/drag)[:,None]; X=P+V2*d+j*sc*born[:,None]*.95; X[:,2]-=4.905*a**2*(1-.25*np.clip(drag*a,0,1)); ok=X[:,2]>.004; return X[ok],rad[ok],np.clip(.35+.6*r.random(ok.sum())-6*(rad[ok]-.004)*10,0,1)
    def mist(s,T,n=500000,seed=19):
        X,rad,air=s.drops(T,n,seed); r=np.random.default_rng(seed+1); X=X+r.normal(size=X.shape)*.10; return X[X[:,2]>.01],np.full((X[:,2]>.01).sum(),.0021),np.ones((X[:,2]>.01).sum())
    def grit(s,T,n=95000,seed=29):
        r=np.random.default_rng(seed); t=r.exponential(.05,n); t=np.minimum(t,T*.9); a=T-t; th=r.random(n)*2*np.pi; el=np.radians(38+22*r.normal(size=n)); U=(2.2+3.6*r.random(n)**1.5); sx=np.cos(th); sy=np.sin(th); P=np.stack([s.L[0]+s.v*t+r.normal(size=n)*.55,s.L[1]+np.sign(sy)*s.h*(.4+.9*r.random(n)),0*t],1); V=np.stack([U*np.cos(el)*sx+s.v*.35,U*np.cos(el)*sy,U*np.sin(np.abs(el))],1); X=P+V*a[:,None]; X[:,2]-=4.905*a*a; rad=.004*np.exp(.75*r.normal(size=n)); ok=X[:,2]>.002; return X[ok],np.clip(rad[ok]*.8,.002,.013)

class Slam: # a flat slab comes down on wet ground: everything under it is squeezed out along the edges
    def __init__(s,x0,x1,y0,y1,z=0.,seed=3): s.b=(x0,x1,y0,y1); s.z=z; s.seed=seed
    def drops(s,T,n=300000,U0=11.,seed=0,mist=False):
        r=np.random.default_rng(s.seed+seed); x0,x1,y0,y1=s.b; w=x1-x0; d=y1-y0; e=r.random(n)*(d+2*w*.8); t=np.minimum(r.exponential(.07,n),.5); keep=t<T; e,t=e[keep],t[keep]; n=len(e); a=T-t
        far=e<d; sd=np.where((e-d)<w*.8,-1.,1.); q=np.where(far,(e/d-.5)*2,0.); lx=x1-((e-d)%(w*.8))*(.0+1.) ; P=np.stack([np.where(far,x1,lx),np.where(far,y0+e,np.where(sd<0,y0,y1)),np.full(n,s.z+.03)],1); str_=np.where(far,1.,np.clip(1-(x1-lx)/(w*.95),.12,1.)); fing=1+.22*np.sin(e*2.1+np.sin(e*.7)*3)+.16*np.sin(e*7.3+1.)
        el=np.radians(24+15*r.normal(size=n)*.8+20*r.random(n)**3); U=U0*str_*fing*(.35+.75*r.random(n)**.6)*np.exp(-t/.22); vx=np.where(far,np.cos(el)*np.cos(q*.45),np.cos(el)*.30); vy=np.where(far,np.cos(el)*np.sin(q*.45),sd*np.cos(el)*.95); V=np.stack([U*vx,U*vy,U*np.sin(np.abs(el))+.4],1); V*=(1+.12*r.normal(size=(n,1))); rad=np.full(n,.0024) if mist else np.minimum(.0036*np.exp(.65*r.normal(size=n)),.016); drag=np.clip(.0026/rad,.05,2.4); dd=((1-np.exp(-drag*a))/drag)[:,None]; X=P+V*dd+r.normal(size=(n,3))*(.10+.45*a[:,None])*(.35 if not mist else .8); X[:,2]-=4.905*a*a*(1-.3*np.clip(drag*a,0,1)); ok=X[:,2]>.006; return X[ok],rad[ok],np.clip(.4+.6*r.random(ok.sum()),0,1) if not mist else np.ones(ok.sum())
