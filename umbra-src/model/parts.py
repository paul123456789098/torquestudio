import numpy as np, time, sys
from wrap import *
from PIL import Image
H=.45
# ---------- tongue
_tc=np.array([(240,71.5),(228,76.5),(214,81.5),(198,87.0),(181,93.5),(164,101.4),(148,110.4),(134,120.0),(125,128.6),(118,135.2),(111,140.2),(103,143.4),(94,144.8),(84,144.6)],float)
_tl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_tc,axis=0),axis=1))]; _tx=CubicSpline(_tl,_tc[:,0]); _tz=CubicSpline(_tl,_tc[:,1])
def tongue_map(p,q,t):
    x=_tx(p); z=_tz(p); dx=_tx(p,1); dz=_tz(p,1); l=np.hypot(dx,dz); nx,nz=dz/l,-dx/l; s=np.sign(nz); nx,nz=nx*s,nz*s
    R=np.interp(p,[0,60,110,135,160,200],[78,64,48,39,34,31]); a=q/R; r=R+t
    off=-R+r*np.cos(a); return np.stack([x+nx*off,r*np.sin(a),z+nz*off],-1)
def tongue_top(p,q):  # height of the padded face
    w=np.interp(p,[0,40,100,140,175],[25,24.5,26.5,29.5,30.5]); pe=157+13*np.clip(np.abs(q)/30,0,1.2)**2.1
    edge=-smax(-(w-np.abs(q)),-(pe-p)*.95,9.0)
    th=2.0+4.9*sstep(104,130,p); groove=.75*np.exp(-((edge-6.2)/1.0)**2)+.6*np.exp(-((edge-10.4)/.9)**2); return th,edge,groove*sstep(112,126,p)
def tongue(h=H):
    p=np.arange(-2,190,h); q=np.arange(-36,36+h,h); t=np.arange(-2.2,8.4,.3); Pp,Q=np.meshgrid(p,q,indexing='ij'); th,edge,gr=tongue_top(Pp,Q)
    T=t[None,None,:]; d=smax(-edge[...,None],T-(th-gr)[...,None],3.0); d=smax(d,-T-.6,.9)
    # breathing holes
    k=np.arange(24,112,7.2)
    for i,pp in enumerate(k):
        for qq in ((-10.5,10.5) if i%2 else (-13.5,0,13.5)):
            if abs(qq)<1 and 84<pp<106: continue
            d=smax(d,-(np.hypot(Pp-pp,Q-qq)[...,None]-1.05),.35)
    # lace keeper
    st=smax(smax(np.abs(Pp-95)-4.6,np.abs(Q)-9.5,1.6)[...,None],np.abs(T-(3.35+.35*np.cos(Q*.17)[...,None]))-.55,.5); d=smin(d,st,.25)
    v,f=to_mesh(d.astype(np.float32),(p[0],q[0],t[0]),(h,h,.3)); w=tongue_map(v[:,0],v[:,1],v[:,2]); return w,f,v[:,:2].copy(),v
_gx=np.linspace(-3,190,500); _gq=np.linspace(-36,36,160); _gp,_gg=np.meshgrid(_gx,_gq,indexing='ij'); _th,_e,_g=tongue_top(_gp,_gg); _tw=tongue_map(_gp.ravel(),_gg.ravel(),(_th-.2).ravel()); _tt=cKDTree(_tw[:,:2])
def tongue_z(xy): d,i=_tt.query(xy,k=6); w=1/(d+.05); return (_tw[i,2]*w).sum(1)/w.sum(1)
# ---------- cage
CAGE=[(4.5,17.0),(2.2,13.4),(11.5,3.4),(14.5,2.2),(27.0,2.2),(29.6,3.6),(33.2,9.6),(36.0,10.9),(40.2,9.9),(44.4,3.7),(47.0,2.4),(55.8,2.4),(58.4,3.7),(61.8,9.9),(64.4,11.1),(68.4,10.2),(72.4,4.0),(75.0,2.8),(82.6,3.2),(85.2,5.0),(88.8,15.4),(86.6,18.8),(82,19.6),(40,18.6),(8,17.8)]
def cage(side,h=.32,base=.15):
    c=np.arange(-2,94,h); e=np.arange(-2,24,h); t=np.arange(-1.6,3.6,.16); Cg,Eg=np.meshgrid(c,e,indexing='ij')
    pts=np.array(CAGE,float); dens=np.concatenate([np.linspace(pts[i],pts[(i+1)%len(pts)],14,endpoint=False) for i in range(len(pts))]); D=sd_poly(dens,Cg,Eg)
    D=gaussian_filter(D,1.5/h*.62); T=t[None,None,:]
    pan=.5*sstep(-2.5,-3.3,D); mk=np.full(D.shape,9.)
    for i in range(5):
        for j in range(2):
            cc,ee=70.5+i*2.7+j*.9,13.0+j*2.5; mk=np.minimum(mk,np.maximum(np.abs(Cg-cc+.35*(Eg-ee))-.85,np.abs(Eg-ee)-.62))
    topz=2.35-pan+.42*sstep(.12,-.25,mk); d=smax(D[...,None],T-topz[...,None],1.25); d=smax(d,-.9-T,.2)
    v,f=to_mesh(d.astype(np.float32),(c[0],e[0],t[0]),(h,h,.16)); w,u,vv=on_skin(side,v[:,0],np.maximum(v[:,1],-.5),v[:,2]+base); w[:,2]+=0
    if side<0: f=f[:,::-1]
    return w,f,v[:,:2].copy(),v
# ---------- ribbon sweep
def ribbon(path,nrm,w=5.3,h=1.3,nr=16,wprof=None,caps=True):
    n=len(path); T=np.gradient(path,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); B=np.cross(T,nrm); B/=np.linalg.norm(B,axis=1,keepdims=True); Nn=np.cross(B,T)
    a=np.linspace(0,2*np.pi,nr,endpoint=False); ex=.62; cx=np.sign(np.cos(a))*np.abs(np.cos(a))**ex; sy=np.sign(np.sin(a))*np.abs(np.sin(a))**ex; wp=np.ones(n) if wprof is None else wprof
    V=path[:,None]+B[:,None]*(cx*w/2)[None,:,None]*wp[:,None,None]+Nn[:,None]*(sy*h/2)[None,:,None]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    i=np.arange(n-1); j=np.arange(nr); I,J=np.meshgrid(i,j,indexing='ij'); q=np.stack([I*nr+J,I*nr+(J+1)%nr,(I+1)*nr+(J+1)%nr,(I+1)*nr+J],-1).reshape(-1,4)
    f=np.r_[q[:,[0,1,2]],q[:,[0,2,3]]]
    ar=np.arange(nr); c=np.r_[[[0,ar[k+1],ar[k]] for k in range(1,nr-1)],[[(n-1)*nr,(n-1)*nr+k,(n-1)*nr+k+1] for k in range(1,nr-1)]]; 
    per=np.r_[0,np.cumsum(np.hypot(np.diff(np.r_[cx,cx[0]])*w/2,np.diff(np.r_[sy,sy[0]])*h/2))][:-1]
    uv=np.stack([np.repeat(l[:,None],nr,1),np.repeat((cx*w/2)[None],n,0)],-1).reshape(-1,2); return V.reshape(-1,3),np.r_[f,c],uv
XEY=[215.2,204.5,184.0,160.6,141.5,125.5]
def eyelet(side,k,e): 
    c=EDGE[side][1](XEY[k]); return float(c),e
def lace_path(sa,ka,sb,kb,over,n=90):
    ca=float(EDGE[sa][1](XEY[ka])); cb=float(EDGE[sb][1](XEY[kb])); ea=np.array([8.6,7.0,4.6,1.4]); ta=np.array([-1.2,1.1,1.7,1.9]); 
    A,_,_=on_skin(sa,np.full(4,ca),ea,ta); B,_,_=on_skin(sb,np.full(4,cb),ea,ta); B=B[::-1]
    a,b=A[-1],B[0]; m=9; s=np.linspace(0,1,m+2)[1:-1]; mid=a[None]*(1-s[:,None])+b[None]*s[:,None]; tz=tongue_z(mid[:,:2]); clr=.85+(1.55 if over else .1)*np.exp(-((s-.5)/.22)**2); ln=mid[:,2]; mid[:,2]=np.maximum(tz+clr,.35*ln+.65*(tz+clr))
    pts=np.r_[A,mid,B]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; sp=make_interp(l,pts); q=np.linspace(0,l[-1],n); P=sp(q)
    # normals: from the skin at both ends, up in between
    _,ua,va=on_skin(sa,np.array([ca]),np.array([4.]),np.array([0.])); na=K.samp(K.N,ua,va)[0]; _,ub,vb=on_skin(sb,np.array([cb]),np.array([4.]),np.array([0.])); nb=K.samp(K.N,ub,vb)[0]
    top=np.array([.42,0,.9]); w=q/l[-1]; N=np.stack([np.interp(w,[0,.18,.5,.82,1],[na[i],na[i]*.6+top[i]*.4,top[i],nb[i]*.6+top[i]*.4,nb[i]]) for i in range(3)],-1); return P,N
def make_interp(l,p):
    from scipy.interpolate import make_interp_spline; return make_interp_spline(l,p,k=3)
def laces():
    V=[];F=[];UV=[];o=0;L=0
    segs=[(-1,0,1,0,False)]
    for k in range(5): segs+=[(-1,k,1,k+1,k%2==0),(1,k,-1,k+1,k%2==1)]
    for sa,ka,sb,kb,ov in segs:
        P,N=lace_path(sa,ka,sb,kb,ov); v,f,uv=ribbon(P,N); uv[:,0]+=L; L+=37.3; V.append(v);F.append(f+o);UV.append(uv);o+=len(v)
    return np.concatenate(V),np.concatenate(F),np.concatenate(UV),segs
def heel_tab():
    p=np.array([(20.2,0,104),(21.6,0,112),(24.0,0,121),(27.0,0,130),(30.4,0,138.2),(35.6,0,141.0),(38.6,0,136.0),(37.8,0,127.5),(36.0,0,119.0)],float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; q=np.linspace(0,l[-1],110); P=make_interp(l,p)(q); T=np.gradient(P,axis=0); N=np.stack([-T[:,2],0*T[:,0],T[:,0]],-1); N/=np.linalg.norm(N,axis=1,keepdims=True); P[:,0]-=1.0*np.interp(q/l[-1],[0,.4,.6,1],[1,1,0,0])
    return ribbon(P,N,w=10.5,h=1.25,nr=18)
def plate(h=.5):
    x=np.arange(8,284,h); y=np.arange(-46,48,h); t=np.arange(-.95,1.0,.11); X,Y=np.meshgrid(x,y,indexing='ij'); D=sd_poly(C.plate_outline(),X,Y); T=t[None,None,:]
    d=smax(D[...,None],np.abs(T)-C.PLT/2,.28); v,f=to_mesh(d.astype(np.float32),(x[0],y[0],t[0]),(h,h,.11))
    dz=(C.PLATE(v[:,0]+.5)-C.PLATE(v[:,0]-.5)); w=v.copy(); w[:,2]=C.PLATE(v[:,0])+plate_camber(v[:,0],v[:,1])+v[:,2]*np.sqrt(1+dz**2); return w,f,v[:,:2].copy()
def plate_camber(x,y): return np.interp(x,[10,60,120,200,280],[.0021,.0012,.0006,.0014,.0020])*y**2*.9
if __name__=='__main__':
    t0=time.time(); d=dict(np.load('/home/claude/umbra/out/sole.npz')); s=shell(); d['shell_v']=s['v']; f=s['f']; d['shell_f']=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]]
    w,f,_,_=tongue(); d['tongue_v'],d['tongue_f']=w,f
    for sd,n in((-1,'cage_l'),(1,'cage_m')): w,f,_,_=cage(sd); d[n+'_v'],d[n+'_f']=w,f
    w,f,uv,_=laces(); d['lace_v'],d['lace_f']=w,f; w,f,uv=heel_tab(); d['cage_tab_v'],d['cage_tab_f']=w,f
    w,f,_=plate(); d['plate_v'],d['plate_f']=w,f
    np.savez('/home/claude/umbra/out/b.npz',**d); print({k[:-2]:len(d[k]) for k in d if k.endswith('_f')},'%.1fs'%(time.time()-t0))
