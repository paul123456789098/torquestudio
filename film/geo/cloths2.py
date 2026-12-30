# pillows that have been filled and dropped, and a blanket with real creases. simulated once, kept in /tmp/cl and put together by props4.py
import bpy,sys,math,time,numpy as np
sys.argv=[sys.argv[0],'--','none']+sys.argv[1:]; W_=[a for a in sys.argv[3:]]
src=open('/home/claude/og/film/geo/cloths.py').read(); exec(src[:src.index("which=sys.argv")])
def fill(name,w,d,n,press,frames=70,bend=.25,seed=1,tilt=0.,size=.02,shr=.0):
    clear(); hard('ground',*box((-1.5,-1.5,-.10),(1.5,1.5,0.),4),.003); r=np.random.default_rng(seed); nx,ny=int(w*n)+1,int(d*n)+1; U_,V_=np.meshgrid(np.linspace(-1,1,nx),np.linspace(-1,1,ny),indexing='ij'); sx=1-.030*(1-np.abs(V_)**2.)*0-.035*np.abs(V_)**4; x=U_*w/2*sx; y=V_*d/2*(1-.035*np.abs(U_)**4); e=(1-np.abs(U_)**6)*(1-np.abs(V_)**6); z=.10+e*(.012+.0007*r.normal(size=e.shape)); P=[];i=np.arange(nx*ny).reshape(nx,ny); edge=np.zeros((nx,ny),bool); edge[0]=edge[-1]=True; edge[:,0]=edge[:,-1]=True
    top=np.stack([x,y,z],-1).reshape(-1,3); j=np.full(nx*ny,-1); inn=np.nonzero(~edge.ravel())[0]; j[inn]=nx*ny+np.arange(len(inn)); j[edge.ravel()]=i[edge]; bot=np.stack([x,y,.20-z-.0],-1).reshape(-1,3)[inn]; bot[:,2]=.10-(z.reshape(-1)[inn]-.10); V=np.concatenate([top,bot]); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); F2=j[F][:,::-1]; o=mesh(name,V,np.concatenate([F,F2])); o.rotation_euler=(tilt,0,0); bpy.context.view_layer.update()
    m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=9; s.mass=float(M_); s.effector_weights.gravity=G_; s.tension_stiffness=s.compression_stiffness=14.; s.shear_stiffness=4.; s.bending_stiffness=bend; s.air_damping=1.4; s.bending_damping=.5; s.use_pressure=True; s.uniform_pressure_force=press*K_; s.shrink_min=shr; c=m.collision_settings; c.use_collision=True; c.distance_min=.004; c.collision_quality=3; c.use_self_collision=False
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames+2; sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames+2; t=time.time()
    for f in range(1,frames+1): sc.frame_set(f)
    uv=np.concatenate([np.stack([U_*w/2,V_*d/2],-1).reshape(-1,2),np.stack([U_*w/2,V_*d/2],-1).reshape(-1,2)[inn]]); V,T,U=take(o,0.,1,uv); V=V@np.array([[1,0,0],[0,math.cos(tilt),math.sin(tilt)],[0,-math.sin(tilt),math.cos(tilt)]]) if tilt else V; c0=(V.max(0)+V.min(0))/2; V=V-[c0[0],c0[1],V[:,2].min()]; print(name,'%.0f s'%(time.time()-t),len(V),np.ptp(V,axis=0).round(3),flush=True); np.savez('/tmp/cl/%s.npz'%name,V=V.astype(np.float32),F=T,U=U)
import os
M_=float(os.environ.get('M','.05')); G_=float(os.environ.get('G','.2')); K_=float(os.environ.get('K','1'))
if 'pillows' in W_:
    fill('pilA',.78,.52,64,2.2,75,.9,1); fill('pilB',.52,.52,76,2.8,75,.9,2); fill('pilC',.54,.44,76,1.8,75,.7,5)
if 'blanket' in W_:
    clear(); W,L=1.62,2.04; hard('frame',*box((-W/2-.05,-L/2-.05,.10),(W/2+.05,L/2+.05,.24))); hard('mat',*box((-W/2,-L/2,.20),(W/2,L/2,.46),10))
    for i,(x,y,a) in enumerate(((-.42,L/2-.30,.06),(.42,L/2-.30,-.10))): hard('pil%d'%i,*box((x-.33,y-.16,.46),(x+.33,y+.20,.60),4),.006)
    nx,ny=136,136; u=np.linspace(-1.20,1.20,nx); v=np.linspace(0,2.32,ny); U_,V_=np.meshgrid(u,v,indexing='ij'); r=np.random.default_rng(8); from scipy.ndimage import gaussian_filter as gf; q=gf(r.normal(size=U_.shape),4); q/=q.std(); y=-L/2-.30+V_*.90; z=.63+.10*np.sin(U_*3.1+V_*2.)*np.sin(V_*4.+1.)+.06*np.sin(U_*7.+V_*5.)+.020*q; k=V_>1.84; y=np.where(k,-L/2-.30+1.84*.90-(V_-1.84)*.88,y); z=np.where(k,z+.08+.05*np.sin((V_-1.84)*9),z); x=U_*.88+.05*np.sin(V_*5.)
    P0,F0,uv=sheet(nx,ny,np.stack([x,y,z],-1),np.stack([U_,V_],-1)); o,m=fall(P0,F0,52,.42,.55,12.,1.4,q=7); V,T,U=take(o,.016,1,uv); print('blanket',len(V),V.min(0).round(2),V.max(0).round(2)); np.savez('/tmp/cl/blanket.npz',V=V,F=T,U=U)
