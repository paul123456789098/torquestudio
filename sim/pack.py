import numpy as np, zlib
F=np.fromfile('a.bin',np.float32); gx,gy=56,151; n=len(F)//(gx*gy*3); P=F.reshape(n,gy,gx,3).copy(); Q=.00025
P[...,2]=np.clip(P[...,2],-.05,.6); I=np.clip(np.round(P/Q),-32000,32000).astype(np.int32); d=I.copy(); r=d.copy(); r[1:]=d[1:]-d[:-1]; r2=r.copy(); r2[2:]=r[2:]-r[1:-1]; s=r2.copy(); s[:,:,1:]=r2[:,:,1:]-r2[:,:,:-1]; s=s.astype(np.int16)
z=((s<<1)^(s>>15)).astype(np.uint16).transpose(3,0,1,2).ravel(); b=np.concatenate([(z&255).astype(np.uint8),(z>>8).astype(np.uint8)]).tobytes(); c=zlib.compress(b,9)[2:-4]; open('../web/data/yank.bin','wb').write(c); print(n,len(c)//1024,'KB')
