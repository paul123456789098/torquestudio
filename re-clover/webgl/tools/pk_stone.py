from pack import *
a=np.load('/mnt/user-data/uploads/claude-blend/out/re_clover/stone.npy',mmap_mode='r'); print(a.shape)
S=1536; A=np.asarray(a[...,:3],np.float32); al=np.asarray(a[...,7],np.float32); w=np.clip(al,0,1)
pm=lambda x:rs(x*w[...,None] if x.ndim==3 else x*w,S)/np.maximum(rs(w,S)[...,None] if x.ndim==3 else rs(w,S),1e-3)
alb=pm(A); N=pm(np.asarray(a[...,3:6],np.float32)*2-1); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-4); z=pm(np.asarray(a[...,6],np.float32)); ao=pm(np.asarray(a[...,8],np.float32)); ao2=pm(np.asarray(a[...,9],np.float32)); m=rs(w,S)
# fill outside so that lossy codecs do not bleed
from scipy.ndimage import distance_transform_edt as edt
idx=edt(m<.5,return_distances=False,return_indices=True); f=lambda x:x[idx[0],idx[1]]
alb,N,ao,ao2=f(alb),f(N),f(ao),f(ao2); zf=f(z)
print('z',z[m>.9].min(),z.max(),'alb',alb.mean((0,1)))
u8=lambda x:np.clip(np.round(x*255),0,255).astype(np.uint8)
t=0
t+=img('st_a.avif',u8(srgb(alb)),62); t+=img('st_n.avif',u8(np.dstack([N[...,0]*.5+.5,N[...,1]*.5+.5,ao*(.55+.45*ao2)])),66,'4:4:4')
zz=np.where(m>.5,z,-.36); t+=save('st_z.bin',deflate(plane16(u16(rs(zz,1024),-.40,.66)))); t+=img('st_m.webp',u8(m),80,fmt='WEBP')
print(t//1024)
np.concatenate([alb,rs(zz,S)[...,None]],-1).astype(np.float16).tofile('/home/claude/w/bake/st_ah.bin'); np.concatenate([N[...,:2],m[...,None],(ao*(.55+.45*ao2))[...,None]],-1).astype(np.float16).tofile('/home/claude/w/bake/st_n.bin')
