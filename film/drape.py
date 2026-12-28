import numpy as np,ctypes,time,cv2,sys
L=ctypes.CDLL('/home/claude/film/c/libdrape.so'); fp=ctypes.POINTER(ctypes.c_float); cf=ctypes.c_float
def run(P,h,steps,iters,g,bend,fric,bx,by,book0,target,tk,damp):
    P=np.ascontiguousarray(P,np.float32); ny,nx=P.shape[:2]; t=None if target is None else np.ascontiguousarray(target,np.float32).ctypes.data_as(fp); L.drape(P.ctypes.data_as(fp),nx,ny,cf(h),steps,iters,cf(g),cf(bend),cf(fric),cf(bx),cf(by),cf(book0),t,cf(tk),cf(damp)); return P
def view(P,name,s=1040):
    Z=P[...,2]; gy,gx=np.gradient(Z); dx=np.gradient(P[...,0],axis=1); dy=np.gradient(P[...,1],axis=0); n=np.stack([-gx/dx,-gy/dy,np.ones_like(Z)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); l=np.array([-.7,.35,.45]); l=l/np.linalg.norm(l); sh=np.clip((n*l).sum(-1),0,1); cv2.imwrite(name,cv2.resize((sh*255).astype(np.uint8)[::-1],(s,int(s*P.shape[0]/P.shape[1])),interpolation=cv2.INTER_CUBIC))
def make(seed=5,SX=96,SY=78,squeeze=(.955,.95),bx=10.7,by=7.7):
    rng=np.random.default_rng(seed); t=time.time(); h=1.2; nx,ny=int(SX/h)+1,int(SY/h)+1; X,Y=np.meshgrid((np.arange(nx)-(nx-1)/2)*h,(np.arange(ny)-(ny-1)/2)*h)
    Z=np.zeros_like(X)
    for k in range(26): a=rng.uniform(0,np.pi); f=rng.uniform(.10,.42); Z+=rng.normal()*.55*np.sin((X*np.cos(a)+Y*np.sin(a))*f+rng.uniform(0,6.3)+1.2*np.sin((X*np.sin(a)-Y*np.cos(a))*.09+rng.uniform(0,6)))/(.6+f*4)
    Z=Z-Z.min()+.2; P=np.stack([X*squeeze[0],Y*squeeze[1],Z],-1)
    T=np.full(P.shape,-99.); e=np.zeros(X.shape,bool); e[0]=e[-1]=True; e[:,0]=e[:,-1]=True; T[e]=np.stack([X*squeeze[0],Y*squeeze[1],X*0],-1)[e]
    P=run(P,h,260,14,.012,.5,.35,bx,by,3.,T,.6,.97); print('coarse',P[...,2].max(),'%.1fs'%(time.time()-t))
    for lev,(st,it,bd) in enumerate(((160,16,.4),(90,20,.3))):
        ny,nx=P.shape[:2]; P=np.stack([cv2.resize(P[...,k],(2*nx,2*ny),interpolation=cv2.INTER_CUBIC) for k in range(3)],-1)
        # exact midpoint refinement
        gx=np.linspace(0,nx-1,2*nx-1,dtype=np.float32); gy=np.linspace(0,ny-1,2*ny-1,dtype=np.float32); GX,GY=np.meshgrid(gx,gy); Q=np.stack([cv2.resize(P[...,k],(nx,ny),interpolation=cv2.INTER_AREA) for k in range(3)],-1).astype(np.float32); P=np.stack([cv2.remap(Q[...,k],GX,GY,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for k in range(3)],-1); h/=2; P[...,2]=np.maximum(P[...,2],0)
        T=np.full(P.shape,-99.); e=np.zeros(P.shape[:2],bool); e[0]=e[-1]=True; e[:,0]=e[:,-1]=True; T[e]=P[e]; P=run(P,h,st,it,.006,bd,.5,bx,by,0,T,.5,.95); print('fine',h,P.shape,P[...,2].max(),'%.1fs'%(time.time()-t))
    return P
if __name__=='__main__':
    P=make(); np.save('geo/drape.npy',P); view(P,'look/drape.jpg')
