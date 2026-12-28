"""the carbon plate on its own: flat sheet with rounded edge, laid on a smooth curve, exact normals"""
import numpy as np, json, os
import fast_simplification as fs
from scipy.ndimage import gaussian_filter1d, map_coordinates
from sole import smax, sd_poly, to_mesh
import curves as C
from parts import plate_camber
gx=np.arange(-20,330,.25); gz=gaussian_filter1d(C.PLATE(gx),9/.25); gd=np.gradient(gz,.25); Z=lambda x:np.interp(x,gx,gz); DZ=lambda x:np.interp(x,gx,gd)
h=.5; x=np.arange(8,284,h); y=np.arange(-46,48,h); t=np.arange(-.95,1.0,.11); X,Y=np.meshgrid(x,y,indexing='ij'); D=sd_poly(C.plate_outline(),X,Y); T=t[None,None,:]
d=smax(D[...,None],np.abs(T)-C.PLT/2,.32).astype(np.float32); v,f=to_mesh(d,(x[0],y[0],t[0]),(h,h,.11)); print(len(f))
s=v*np.array([1,1,3.],np.float32); s,f=fs.simplify(s,f,target_count=56000,agg=4); v=s/np.array([1,1,3.],np.float32)
g=np.gradient(d,h,h,.11); q=[(v[:,0]-x[0])/h,(v[:,1]-y[0])/h,(v[:,2]-t[0])/.11]; n=np.stack([map_coordinates(a,q,order=1,mode='nearest') for a in g],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
flat=np.abs(n[:,2])>.97; n[flat]=np.stack([0*n[flat,2],0*n[flat,2],np.sign(n[flat,2])],1)
cam=lambda x,y:plate_camber(x,y); e=.5; dzx=DZ(v[:,0])+(cam(v[:,0]+e,v[:,1])-cam(v[:,0]-e,v[:,1]))/(2*e); dzy=(cam(v[:,0],v[:,1]+e)-cam(v[:,0],v[:,1]-e))/(2*e); sc=np.sqrt(1+dzx**2)
w=v.copy(); w[:,2]=Z(v[:,0])+cam(v[:,0],v[:,1])+v[:,2]*sc
N=np.stack([n[:,0]-n[:,2]/sc*dzx,n[:,1]-n[:,2]/sc*dzy,n[:,2]/sc],1); N/=np.linalg.norm(N,axis=1,keepdims=True)
fn=np.cross(w[f[:,1]]-w[f[:,0]],w[f[:,2]]-w[f[:,0]]); s0=(fn*N[f[:,0]]).sum(1); print('winding',(s0>0).mean()); f=f if (s0>0).mean()>.5 else f[:,::-1].copy()
o='../out/raw_p/'; os.makedirs(o,exist_ok=True); w.astype(np.float32).tofile(o+'plate.v'); N.astype(np.float32).tofile(o+'plate.n'); f.astype(np.uint32).tofile(o+'plate.f'); a=np.full((len(w),4),254,np.uint8); a[:,3]=0; a.tofile(o+'plate.a'); v[:,:2].astype(np.float32).tofile(o+'plate.uv')
json.dump({'plate':dict(nv=len(w),nf=len(f),uv=True,uv2=False)},open(o+'meta.json','w')); print(len(w),len(f),w.min(0),w.max(0))
