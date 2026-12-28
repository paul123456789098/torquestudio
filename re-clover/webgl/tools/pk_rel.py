# relief packs: python3 pk_rel.py srcdir size name:zmax:kind ...
from pack import *
from scipy.ndimage import distance_transform_edt as edt
import os
src=sys.argv[1]; S=int(sys.argv[2]); tot=0
for it in sys.argv[3:]:
    k,top=it.split(':')[:2]; top=float(top); f=f'{src}/sw_{k}.npy'
    if not os.path.exists(f): print('missing',k); continue
    a=np.load(f).astype(np.float32); n=min(S,a.shape[0]); w=np.clip(a[...,7],0,1); W=rs(w,n)
    pm=lambda x:rs(x*(w[...,None] if x.ndim==3 else w),n)/np.maximum(W[...,None] if x.ndim==3 else W,1e-3)
    alb=pm(a[...,:3]); N=pm(a[...,3:6]*2-1); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-4); z=pm(a[...,6]); ao=pm(a[...,8])*(.55+.45*pm(a[...,9])); g=pm(a[...,10]) if a.shape[-1]>10 else np.zeros_like(z)
    idx=edt(W<.5,return_distances=False,return_indices=True); ff=lambda x:x[idx[0],idx[1]]; alb,N,ao,g=map(ff,(alb,N,ao,g)); u8=lambda x:np.clip(np.round(x*255),0,255).astype(np.uint8)
    print(k,n,'z',round(float(z[W>.9].min()),3),round(float(z[W>.9].max()),3)); zz=np.where(W>.5,z,0)
    tot+=img(f'r_{k}_a.avif',u8(srgb(alb)),62); tot+=img(f'r_{k}_n.avif',u8(np.dstack([N[...,0]*.5+.5,N[...,1]*.5+.5,ao])),64,'4:4:4'); tot+=img(f'r_{k}_h.avif',u8(np.dstack([zz/top,W,g])),72,'4:4:4')
print(tot//1024,'KB total')
