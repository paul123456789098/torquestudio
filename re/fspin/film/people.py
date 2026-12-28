"""trousers and boots of the crew: seen only against the light, but the shape has to be right"""
import sys; sys.path.insert(0,'/home/claude/work/geo')
from sdfkit import *
import numpy as np
def cap(P,a,b,ra,rb):
    a=np.array(a,F); b=np.array(b,F); d=b-a; t=np.clip(((P-a)@d)/(d@d),0,1); return np.linalg.norm(P-(a+t[...,None]*d),axis=-1)-(ra+(rb-ra)*t)
def ell(P,c,r): q=(P-np.array(c,F))/np.array(r,F); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def leg(seed,h=5.):
    """one leg, millimetres, foot points to -y, hip side +x"""
    r=np.random.default_rng(seed); lo=(-110,-230,0); hi=(120,150,1080); X,Y,Z=[np.arange(l,u+h,h,dtype=F) for l,u in zip(lo,hi)]; out=np.empty((len(X),len(Y),len(Z)),F); yy,zz=np.meshgrid(Y,Z,indexing='ij'); ph=r.uniform(0,6.28,8); kn=r.normal(0,8)
    for i,x in enumerate(X):
        P=np.stack([np.full(yy.shape,x,F),yy,zz],-1)
        # boot: toe cap, instep, heel, ankle, a sole that sticks out a little
        d=ell(P,(0,-128,44),(47,92,44)); d=smin(d,ell(P,(0,-20,62),(40,80,56)),26); d=smin(d,ell(P,(0,48,46),(39,44,46)),20); d=smin(d,cap(P,(0,22,60),(2,30,215),46,50),22); d=np.maximum(d,14-zz)
        so=np.maximum(np.hypot(np.maximum(np.abs(x)-24,0),np.maximum(np.abs(yy+62)-126+18*np.clip(np.abs(x)/40,0,1),0))-22,np.abs(zz-11)-10)-1.5; so=np.maximum(so,-np.maximum(np.abs(yy-8)-14,zz-9)); d=np.minimum(d,so)
        # trouser: calf, knee, thigh, cloth piles up on the boot
        a=np.arctan2(yy-20,np.full(yy.shape,x,F)); q=zz/1000.; tr=smin(cap(P,(2,26,165),(6+kn,6,500),76,72),cap(P,(6+kn,6,500),(18,20,1060),73,98),30)
        fold=6.5*np.sin(zz/17.+2.2*np.sin(a+ph[0])+ph[1])*np.exp(-((zz-190)/85)**2)+4.*np.sin(zz/24.+1.7*np.sin(2*a+ph[2])+ph[3])*np.exp(-((zz-500)/90)**2)+3.2*np.sin(3*a+zz/140.+ph[4])+2.*np.sin(5*a-zz/90.+ph[5])
        tr=tr+fold*.9; tr=np.maximum(tr,128+10*np.sin(a*2+ph[6])-zz); d=np.minimum(d,tr); out[i]=np.minimum(d,60)
    return out,lo
if __name__=='__main__':
    P=[]
    for s in range(4):
        f,o=leg(s+3); v,fc,n,c=polygonise(f,o,5.); P.append((v,fc,n)); print(s,len(v),v.min(0),v.max(0))
    np.savez_compressed('legs.npz',**{f'{k}{i}':a for i,p in enumerate(P) for k,a in zip('vfn',p)})
