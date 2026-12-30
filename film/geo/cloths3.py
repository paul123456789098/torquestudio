# the washing on the line once more: there is more cloth than there is line between the pegs, so it falls into real folds. the outline and the pegs stay where they were
import bpy,sys,math,time,numpy as np
from scipy.ndimage import gaussian_filter1d as g1
from scipy.optimize import fsolve
sys.argv=[sys.argv[0],'--','none']+sys.argv[1:]
src=open('/home/claude/og/film/geo/cloths.py').read(); exec(src[:src.index("which=sys.argv")])
PEG=(.03,.35,.66,.97); drop=lambda t:-.05*math.sin(math.pi*t)
def line3(k,w,h,seed,wind,more=1.10,frames=120,nw=58,nh=52):
    W=w*more; clear(); nx=int(W*nw)+1; p=[round(t*(nx-1)) for t in PEG]; ny=int(h*nh)+1; r=np.random.default_rng(seed); u=np.linspace(0,1,nx); x=np.zeros(nx); y=np.zeros(nx); px=[(t-.5)*w for t in PEG]; ds=W/(nx-1)
    q=g1(r.normal(size=nx*3),W and nx/(W*14.))[nx:2*nx]+.55*g1(r.normal(size=nx*3),nx/(W*30.))[nx:2*nx]; q/=q.std()
    # the direction of the edge turns to and fro, by just so much that every bit of cloth finds room between its pegs
    for i in range(3):
        a,b=p[i],p[i+1]; n=q[a:b]; f=lambda c: (np.cos(c[0]*(n-c[1])).sum()*ds-(px[i+1]-px[i]),np.sin(c[0]*(n-c[1])).sum()*ds); c=fsolve(f,(.45,n.mean())); th=c[0]*(n-c[1]); x[a:b+1]=px[i]+np.r_[0,np.cumsum(np.cos(th))]*ds; y[a:b+1]=np.r_[0,np.cumsum(np.sin(th))]*ds; print(k,i,c.round(3),'depth %.3f'%np.ptp(y[a:b+1]))
    x[:p[0]]=px[0]-(p[0]-np.arange(p[0]))*ds*.97; x[p[3]:]=px[3]+(np.arange(p[3],nx)-p[3])*ds*.97; z0=np.interp(u,PEG,[drop(t) for t in PEG]); z0[:p[0]]=drop(PEG[0]); z0[p[3]:]=drop(PEG[3])
    X=np.repeat(x[:,None],ny,1); v=np.linspace(0,1,ny); Y=y[:,None]*np.ones(ny); Z=z0[:,None]-v[None]*h; U_=np.repeat(u[:,None],ny,1); V_=np.repeat(v[None],nx,0)
    P0,F0,uv=sheet(nx,ny,np.stack([X,Y,Z],-1),np.stack([U_*w,V_*h],-1)); flat=np.stack([(U_-.5)*W,0*Y,-V_*h],-1).reshape(-1,3)
    o=mesh('cloth',P0,F0); o.shape_key_add(name='Basis'); s1=o.shape_key_add(name='rest'); s1.data.foreach_set('co',flat.astype(np.float32).ravel()); s1.value=0.
    m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=9; s.mass=.13; s.tension_stiffness=s.compression_stiffness=16.; s.shear_stiffness=5.; s.bending_stiffness=.045; s.air_damping=1.1; s.bending_damping=.5; s.tension_damping=s.compression_damping=5.; s.rest_shape_key=s1; c=m.collision_settings; c.use_collision=False; c.use_self_collision=False
    pins=[j0*ny+j for i in p for j0 in range(max(0,i-1),min(nx,i+2)) for j in range(2)]; g=o.vertex_groups.new(name='p'); g.add([int(i) for i in pins],1.,'REPLACE'); s.vertex_group_mass='p'
    bpy.ops.object.effector_add(type='WIND',location=(0,-2,-1),rotation=(math.radians(-90),0,0)); wd=bpy.context.object; wd.field.strength=wind; wd.field.noise=1.0; bpy.context.view_layer.objects.active=o
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames+2; sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames+2; t=time.time()
    for f in range(1,frames+1): sc.frame_set(f)
    V,T,Uo=take(o,0.,1,uv); np.savez('/tmp/cl/%s3.npz'%k,V=V,F=T,U=Uo); print(k,'%.0f s'%(time.time()-t),len(V),V.min(0).round(3),V.max(0).round(3),flush=True)
W3=sys.argv[3:] or ['A','B','C']
if 'A' in W3: line3('sheetA',2.3,1.8,1,14.)
if 'B' in W3: line3('sheetB',1.9,1.7,5,-10.)
if 'C' in W3: line3('sheetC',1.5,1.1,9,16.)
