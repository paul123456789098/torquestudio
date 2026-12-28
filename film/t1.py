import exit as X; from exit import *; import sys,time,json
W=int(sys.argv[1]); spp=int(sys.argv[2]); s=float(sys.argv[3]); out=sys.argv[4]; show=[int(k) for k in (sys.argv[5] if len(sys.argv)>5 else '0,1').split(',')]
b,T,bg,bl=build(show); 
# travel of the whole take, 12 mm a frame
ss=np.arange(-330,PITCH*5+140,11.75); q=simulate(ORDER,ss,.052); i=int(np.argmin(np.abs(ss-s))); i=min(i,len(q)-1); np.save('/tmp/q.npy',q); o,move,verts,F3,UV=curtain_mesh(q[i],strip_rubber()); place(ss[i],T,b,bg)
c=dict(CAM); c.update(json.loads(sys.argv[6]) if len(sys.argv)>6 else {}); camera(**c); sc=cycles(spp,W,round(W*9/16)); exr(sc,out+'.exr'); t=time.time(); bpy.ops.render.render(write_still=True); print('TIME',round(time.time()-t,1))
