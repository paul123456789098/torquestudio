"""Dust: specks and lint lying on whatever is under them. Points are given with normals, so it can sit on the coin as well as on the table."""
from fb import *
def speck(rng,n=1):
    V=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); F=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)])
    v=V*rng.uniform(.45,1.,(6,1)); v=v@np.linalg.qr(rng.normal(size=(3,3)))[0]; return v,F
def dust(name,P,N,size,mat,seed=1,parent=None):
    rng=np.random.default_rng(seed); VV=[];FF=[];k=0
    for p,n in zip(P,N):
        v,f=speck(rng); s=size*rng.lognormal(0,.55); s=min(s,size*3.2); VV.append(v*s*np.array([1,1,.7])+p+n*s*.35); FF.append(f+k); k+=len(v)
    return mesh(name,np.concatenate(VV),np.concatenate(FF),None,mat,parent)
def lint(name,P,N,length,rad,mat,seed=2,parent=None):
    """curled textile fibres that touch the surface and lift off it"""
    rng=np.random.default_rng(seed); VV=[];FF=[];k=0; S=26; R=5
    for p,n in zip(P,N):
        n=np.array(n,float); a=np.cross(n,rng.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(n,a); L=length*rng.uniform(.35,1.6); th=0.; c=np.zeros(3); C=[c.copy()]; curv=rng.normal(0,2.6); dc=rng.normal(0,3.)
        for i in range(S-1):
            u=i/(S-1); th+=(curv+dc*(u-.5)*2+rng.normal(0,.9))/S; c=c+(a*math.cos(th)+b*math.sin(th))*L/S; h=max(0,math.sin(u*math.pi*rng.uniform(.96,1.04)))*L*.10; C.append(c+n*h)
        C=np.array(C)+p+n*rad; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); U=np.cross(T,n); U/=np.maximum(np.linalg.norm(U,axis=1,keepdims=True),1e-9); W=np.cross(U,T); q=np.arange(R)*2*np.pi/R; r=rad*rng.uniform(.7,1.3)
        v=(C[:,None]+(U[:,None]*np.cos(q)[None,:,None]+W[:,None]*np.sin(q)[None,:,None])*r).reshape(-1,3)
        i=np.arange(S-1)[:,None]*R; j=np.arange(R)[None]; j2=(np.arange(R)+1)%R; A=(i+j).ravel(); B=(i+j2[None]).ravel(); VV.append(v); FF.append(np.concatenate([np.stack([A,B,B+R],1),np.stack([A,B+R,A+R],1)])+k); k+=len(v)
    return mesh(name,np.concatenate(VV),np.concatenate(FF),None,mat,parent)
def disc(rng,n,r0,r1,z,c=(0,0)):
    r=np.sqrt(rng.uniform(r0*r0,r1*r1,n)); a=rng.uniform(0,2*np.pi,n); return np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a),np.full(n,z)],1),np.tile([0,0,1.],(n,1))
def rimpts(rng,n,R=1.,z0=-.1,z1=.1):
    a=rng.uniform(0,2*np.pi,n); N=np.stack([np.cos(a),np.sin(a),np.zeros(n)],1); return N*R+np.stack([np.zeros(n),np.zeros(n),rng.uniform(z0,z1,n)],1),N
