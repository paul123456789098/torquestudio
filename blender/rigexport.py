import numpy as np, json, zlib, sys, cv2
S='/home/claude/w/out/'; z=np.load(S+'rig.npz'); v,n,m,li,uv=z['v'],z['n'],z['m'],z['li'],z['uv']
k=np.concatenate([li[:,None].astype(np.int64),np.round(uv*4096).astype(np.int64)],1); u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); V=v[li[ix]]; N=n[li[ix]]; M=m[li[ix]]; U=uv[ix]; F=inv.reshape(-1,3)
lo,hi=V.min(0),V.max(0); q=np.round((V-lo)/(hi-lo)*65535).astype(np.uint16); nn=np.round(N*127).astype(np.int8); uu=np.round(np.clip(U,0,1)*65535).astype(np.uint16); print(len(V),'verts',len(F),'tris',lo,hi)
# order vertices by first use, delta-code
o=np.full(len(V),-1); c=0
for a in F.ravel():
    if o[a]<0: o[a]=c; c+=1
r=np.argsort(o); q=q[r];nn=nn[r];uu=uu[r];M=M[r]; F=o[F].astype(np.uint32)
def d(a): b=a.astype(np.int64).copy(); b[1:]=a[1:].astype(np.int64)-a[:-1].astype(np.int64); b=((b+32768)&65535)-32768; w=((b<<1)^(b>>63))&65535; w=w.astype(np.uint16).T.ravel(); return np.concatenate([(w&255).astype(np.uint8),(w>>8).astype(np.uint8)]).tobytes()
fi=F.ravel().astype(np.int64); fd=np.diff(fi,prepend=0); fz=((fd<<1)^(fd>>63)).astype(np.uint32); fb=np.concatenate([((fz>>s)&255).astype(np.uint8) for s in (0,8,16)]).tobytes()
raw=d(q)+d(uu)+nn.T.astype(np.int8).tobytes()+M.astype(np.uint8).tobytes()+fb; co=zlib.compress(raw,9)[2:-4]; open('../web/data/rig.bin','wb').write(co)
json.dump(dict(nv=len(V),nf=len(F),lo=lo.tolist(),hi=hi.tolist(),mon=z['mon'].tolist(),rig=z['rig'].tolist()),open('../web/data/rig.json','w')); print(len(raw)//1024,'->',len(co)//1024,'KB')
E=np.load(S+'E_rig.npz')['a'].astype(np.float32); E=np.stack([cv2.medianBlur(E[...,c],3) for c in range(3)],-1); E=cv2.bilateralFilter(E,5,.25,1.6); cv2.imwrite('../web/data/tex/E_rig.webp',(np.sqrt(np.clip(E/4,0,1))[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88]); print(E.shape,E.max())
