import PyOpenColorIO as ocio,numpy as np,zlib,json
c=ocio.Config.CreateFromFile('/usr/local/lib/python3.13/dist-packages/bpy/5.3/datafiles/colormanagement/config.ocio')
print([d for d in c.getDisplays()][:6],c.getRoleColorSpace('scene_linear') if hasattr(c,'getRoleColorSpace') else '',[v for v in c.getViews('sRGB')])
lin=[s for s in('Linear Rec.709','Linear') if c.getColorSpace(s)][0]; disp='sRGB'; view=[v for v in c.getViews(disp) if v=='AgX'][0]
t=ocio.DisplayViewTransform(src=lin,display=disp,view=view); p=c.getProcessor(t).getDefaultCPUProcessor()
N=40; LO,HI=-11.,6.5
x=np.concatenate([[0.],2.**np.linspace(LO,HI,N-1)]).astype(np.float32) if False else (2.**np.linspace(LO,HI,N)).astype(np.float32); x[0]=0.
b,g,r=np.meshgrid(x,x,x,indexing='ij'); a=np.stack([r,g,b],-1).reshape(-1,3).astype(np.float32).copy(); p.applyRGB(a); a=np.clip(a,0,1)
v=np.round(a*1023).astype(np.uint32); u=(3<<30)|(v[:,2]<<20)|(v[:,1]<<10)|v[:,0]; raw=u.astype('<u4').tobytes(); z=zlib.compressobj(9,zlib.DEFLATED,-15); d=z.compress(raw)+z.flush(); open('assets/lut.bin','wb').write(d); print('lut',len(raw),len(d))
# error of trilinear lookup against the real curve, and of three's polynomial
rng=np.random.default_rng(1); q=(2.**rng.uniform(-9,4,(20000,3))).astype(np.float32); q[:7000]*=np.array([1,.05,.02],np.float32); e=q.copy(); p.applyRGB(e); e=e.clip(0,1)
L=np.clip((np.log2(np.maximum(q,1e-9))-LO)/(HI-LO),0,1)*(N-1); i=np.minimum(L.astype(int),N-2); f=L-i; G=a.reshape(N,N,N,3); o=np.zeros_like(q)
for k in range(8):
    dr,dg,db=k&1,(k>>1)&1,k>>2; w=(f[:,0] if dr else 1-f[:,0])*(f[:,1] if dg else 1-f[:,1])*(f[:,2] if db else 1-f[:,2]); o+=w[:,None]*G[i[:,2]+db,i[:,1]+dg,i[:,0]+dr]
print('lut error mean/max',np.abs(o-e).mean()*255,np.abs(o-e).max()*255)
for t in([1,.01,.004],[2.6*1.1,.0286,.0114],[.2,.004,.003],[.7,.01,.01],[.05,.05,.05],[.18,.18,.18]):
    s=np.array([t],np.float32); p.applyRGB(s); print(t,(s[0]*255).round())
