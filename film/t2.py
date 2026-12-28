# crops at full size: W spp s out show x0,x1,y0,y1 [cam json]
import exit as X; from exit import *; import sys,time,json
W=int(sys.argv[1]); spp=int(sys.argv[2]); s=float(sys.argv[3]); out=sys.argv[4]; show=[int(k) for k in sys.argv[5].split(',')]; bx=sys.argv[6]
b,T,bg,bl=build(show); ss=np.arange(-330,PITCH*5+140,11.75)
if os.path.exists('/tmp/q.npy') and '--sim' not in sys.argv: q=np.load('/tmp/q.npy')
else: q=simulate(ORDER,ss,.052); np.save('/tmp/q.npy',q)
i=min(int(np.argmin(np.abs(ss-s))),len(q)-1); o,move,verts,F3,UV=curtain_mesh(q[i],strip_rubber()); place(ss[i],T,b,bg)
c=dict(CAM); c.update(json.loads(sys.argv[7]) if len(sys.argv)>7 and sys.argv[7][0]=='{' else {}); camera(**c); sc=cycles(spp,W,round(W*9/16)); r=sc.render; r.use_border=True; r.use_crop_to_border=True
t=time.time()
for n,bb in enumerate(bx.split(';')): r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[float(v) for v in bb.split(',')]; exr(sc,f'{out}{n}.exr'); bpy.ops.render.render(write_still=True)
print('TIME',round(time.time()-t,1))
