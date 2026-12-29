# the lid of the can at 0.13 mm, so that the pressed lettering is cut as sharp as on a real one.
# reads the height map of the panel (geo/lid_h.npy, 2048 x 2048), leaves geo/panel_closed_hi.npz. python3 lid_fine.py <geo folder>
import sys, numpy as np, cv2
G=sys.argv[1].rstrip('/')+'/'; RP=22.7; N=2048; S=2*RP*1.02; px=S/N; H=np.load(G+'lid_h.npy').astype(np.float32)
st=.13; m=int(2*RP/st)+3; a=(np.arange(m)-(m-1)/2)*st; x,z=np.meshgrid(a,a); r=np.hypot(x,z); k=np.where(r>RP,RP/np.maximum(r,1e-6),1); vx,vz=x*k,z*k
at=lambda v:np.clip((v+S/2)/px-.5,0,N-1).astype(np.float32); h=cv2.remap(H,at(vx),at(vz),cv2.INTER_CUBIC)
i=np.arange(m*m).reshape(m,m); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); inside=lambda t:t<RP+st*.98; ok=inside(r[:-1,:-1])&inside(r[1:,1:])&inside(r[1:,:-1])&inside(r[:-1,1:]); q=q[ok.ravel()]
co=np.stack([vx,h,vz],-1).reshape(-1,3); used=np.unique(q); mp=-np.ones(m*m,int); mp[used]=np.arange(len(used)); tri=np.concatenate([mp[q][:,[0,1,2]],mp[q][:,[0,2,3]]])
np.savez_compressed(G+'panel_closed_hi.npz',co=co[used].astype(np.float32),tri=tri.astype(np.int32)); print(len(used),'points')
