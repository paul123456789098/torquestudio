from pack import *
import cv2
L=np.fromfile('/home/claude/w/bake/leafA.bin',np.float16).reshape(1134,1024,4).astype(np.float32); V=np.fromfile('/home/claude/w/bake/leafC.bin',np.float16).reshape(1134,1024,2).astype(np.float32)
save('leaf_d.bin',deflate(plane16(u16(rs(L[...,0],512,567),-.62,.62)))); save('leaf_u.bin',deflate(plane16(u16(rs(L[...,3],512,567),0,1)))); save('leaf_v.bin',deflate(np.clip(np.round(V*255),0,255).astype(np.uint8).tobytes()))
e=np.load('/mnt/user-data/uploads/claude-blend/out/re_clover/pano.npy').astype(np.float32); print(e.shape,e.max(),np.isnan(e).sum()); e=np.minimum(e,400); h=cv2.resize(e,(1024,512),interpolation=cv2.INTER_AREA); q=np.log2(1+h*24)/13.5; print(q.max())
save('env.bin',deflate(b''.join(plane16(u16(q[...,c],0,1)) for c in range(3))))
save('agate.bin',deflate(open('/home/claude/w/bake/agate.bin','rb').read()))
