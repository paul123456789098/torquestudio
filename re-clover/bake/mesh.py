import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
A=np.fromfile('leafA.bin',np.float16).reshape(1134,1024,4).astype(np.float64); Bt=np.fromfile('leafB.bin',np.float16).reshape(1134,1024,2).astype(np.float64)
LB=(-.04,1.08,-.62,.62); K1,K2=.010,.012
def samp(T,x,y):
    u=(x-LB[0])/(LB[1]-LB[0])*1024-.5; v=(y-LB[2])/(LB[3]-LB[2])*1134-.5
    return map_coordinates(T,[np.clip(v,0,1133),np.clip(u,0,1023)],order=1,mode='nearest')
def smg(a,b,k):
    h=np.maximum(k-np.abs(a[0]-b[0]),0)/k; w=np.clip(.5+.5*(a[0]-b[0])/k,0,1); return [np.maximum(a[0],b[0])+h*h*k*.25]+[b[i]*(1-w)+a[i]*w for i in(1,2,3)]
def sd(p,T,Hd,c0,c1):
    x,y,z=p; d=samp(A[...,0],x,y); gx=samp(A[...,1],x,y); gy=samp(A[...,2],x,y); u=samp(A[...,3],x,y); ux=samp(Bt[...,0],x,y); uy=samp(Bt[...,1],x,y)
    n=np.hypot(gx,gy)+1e-9; o=np.zeros_like(x); one=o+1
    a=[d,gx/n,gy/n,o]; b=[z-(T+Hd*u),-Hd*ux,-Hd*uy,one]; c=[-z,o,o,-one]; s2=.70710678
    s=smg(a,b,K1); s=smg(s,[(a[0]+b[0]+c0)*s2]+[(a[i]+b[i])*s2 for i in(1,2,3)],K2); s=smg(s,c,K1); return smg(s,[(a[0]+c[0]+c1)*s2]+[(a[i]+c[i])*s2 for i in(1,2,3)],K2)
def leaf(T=.30,Hd=.13,c0=.045,c1=.02,h=.0042):
    xs=np.arange(.05,1.04,h); ys=np.arange(-.57,.57,h); zs=np.arange(-.02,T+Hd+.02,h); X,Y,Z=np.meshgrid(xs,ys,zs,indexing='ij')
    V=np.stack([sd((X[...,k],Y[...,k],Z[...,k]),T,Hd,c0,c1)[0] for k in range(len(zs))],-1)
    v,f,_,_=marching_cubes(V,0.); v=v*h+[xs[0],ys[0],zs[0]]
    for _ in range(4):
        s=sd(v.T,T,Hd,c0,c1); g=np.stack(s[1:],1); v=v-g*(s[0]/np.maximum((g*g).sum(1),.2))[:,None]
    s=sd(v.T,T,Hd,c0,c1); n=np.stack(s[1:],1); n/=np.linalg.norm(n,axis=1,keepdims=True)
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); 
    if (fn*n[f[:,0]]).sum()<0: f=f[:,::-1]
    return v.astype(np.float32),f.astype(np.int32),n.astype(np.float32)
if __name__=='__main__':
    v,f,n=leaf(); print(v.shape,f.shape,v.min(0),v.max(0)); np.savez_compressed('leafmesh.npz',v=v,f=f,n=n)
    # stem mesh
    R,HA=1.92,.70; s=np.linspace(.03,HA,260); t=np.linspace(0,2*np.pi,65)[:-1]; ss=(s/HA)**2*(3-2*s/HA); rad=.020+.032*ss
    C=np.stack([np.sin(s)*R,R-np.cos(s)*R,0*s+.075],1); Tn=np.stack([np.cos(s),np.sin(s),0*s],1); N1=np.stack([-np.sin(s),np.cos(s),0*s],1); up=np.array([0,0,1.])
    rings=[C[:,None]+rad[:,None,None]*(np.cos(t)[None,:,None]*N1[:,None]+np.sin(t)[None,:,None]*up)]
    P=rings[0]; caps=[]
    k=16; e=np.linspace(0,np.pi/2,k)[1:]
    c1=[C[-1]+Tn[-1]*rad[-1]*np.sin(a)+rad[-1]*np.cos(a)*(np.cos(t)[:,None]*N1[-1]+np.sin(t)[:,None]*up) for a in e]; c0=[C[0]-Tn[0]*rad[0]*np.sin(a)+rad[0]*np.cos(a)*(np.cos(t)[:,None]*N1[0]+np.sin(t)[:,None]*up) for a in e[::-1]]
    P=np.concatenate([np.array(c0),P,np.array(c1)],0); m,l,_=P.shape; idx=np.arange(m*l).reshape(m,l); a=idx[:-1];b=idx[1:]; q=np.stack([a,np.roll(a,-1,1),np.roll(b,-1,1),b],-1).reshape(-1,4)
    np.savez_compressed('stemmesh.npz',v=P.reshape(-1,3).astype(np.float32),q=q.astype(np.int32)); print(P.shape)
