# The heaps by the cans are really dropped: rigid bodies fall one after another and come to rest. Leaves laid.npz (where each thing lies)
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import row as R; from parts import *
M=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); OUT_={}; ONLY=sys.argv[1:]
def ground(): return Ground(1000,1500,6,R.H_)
def body(o,kind='ACTIVE',shape='CONVEX_HULL',mass=1.,fr=.85):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.rigidbody.object_add(type=kind); b=o.rigid_body; b.collision_shape=shape; b.friction=fr; b.restitution=0.; b.use_margin=True; b.collision_margin=.12; b.mass=mass; b.linear_damping=.25; b.angular_damping=.45; return b
def light(src,s,tri):
    """a plain stand-in for the heavy mesh"""
    v=R.gz(src+'_v').astype(float)*s; f=R.gz(src+'_f'); o=mesh('tmp_'+src,B(v),f); d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1.,tri/(len(f)*(f.shape[1]-2))); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q=bpy.data.objects.new('b_'+src,me); link(q); bpy.data.objects.remove(o); return q
def heap(name,centre,can_at,items,frames=230,ring=None,seed=1,lift=1.6,gap=13.,spin=1.,first=26.):
    """items: (source, scale, collision shape, triangles, start x, start z, rotation or None)"""
    if ONLY and name not in ONLY: return
    reset(); sc=bpy.context.scene; g=ground(); x=np.linspace(-150,150,121); X,Z=np.meshgrid(x+centre[0],x+centre[2],indexing='ij'); Y=g.at(X.ravel(),Z.ravel())+lift
    for o in list(D.objects): D.objects.remove(o)
    fl=mesh('floor',B(np.stack([X.ravel(),Y,Z.ravel()],1)),grid(121,121)[:,::-1]); bpy.ops.rigidbody.world_add(); w=sc.rigidbody_world; w.substeps_per_frame=30; w.solver_iterations=40; w.point_cache.frame_end=frames; sc.frame_end=frames; sc.gravity=(0,0,-1400); body(fl,'PASSIVE','MESH')
    co,f,_=lathe(np.array([(0,0),(26.6,0),(26.6,130),(0,130)]),49); c=mesh('can',B(co),f); c.location=Vector(B(can_at)); body(c,'PASSIVE','CONVEX_HULL')
    if ring: 
        a=np.linspace(0,2*np.pi,49); co=np.stack([np.stack([centre[0]+ring*np.cos(a),0*a+h,centre[2]+ring*np.sin(a)],1) for h in(-20,140)],1).reshape(-1,3); rg=mesh('ring',B(co),grid(49,2)); b=body(rg,'PASSIVE','MESH',fr=.2); b.kinematic=True; rg.location=(0,0,0); rg.keyframe_insert('location',frame=int(frames*.52)); rg.location=(0,0,260); rg.keyframe_insert('location',frame=int(frames*.52)+30)
    r=np.random.default_rng(seed); obs=[]
    for n,(src,s,sh,tri,dx,dz,rot) in enumerate(items):
        o=light(src,s,tri); o.rotation_mode='QUATERNION'; q=r.normal(size=4) if rot is None else None; o.rotation_quaternion=q/np.linalg.norm(q) if rot is None else Matrix((M@rot@M.T).tolist()).to_quaternion(); y0=float(g.at(np.array([centre[0]+dx]),np.array([centre[2]+dz]))[0]); o.location=Vector(B(np.array([centre[0]+dx,y0+first+n*gap,centre[2]+dz]))); body(o,'ACTIVE',sh,mass=.5+s*.02); obs.append(o)
    for f_ in range(1,frames+1): sc.frame_set(f_)
    Rm=[];Tm=[]
    for o in obs: m=np.array(o.matrix_world); Rm.append(M.T@m[:3,:3]@M); Tm.append(M.T@m[:3,3])
    Rm,Tm=np.array(Rm),np.array(Tm); far=np.hypot(Tm[:,0]-centre[0],Tm[:,2]-centre[2]); OUT_[name+'_n']=np.array([i[0] for i in items]); OUT_[name+'_s']=np.array([i[1] for i in items]); OUT_[name+'_R']=Rm; OUT_[name+'_t']=Tm; log(name,len(items),'height',np.round(np.sort(Tm[:,1]-Y.mean())[-3:],1),'spread',np.round(np.sort(far)[-4:],1))
def main():
    if ONLY: OUT_.update(np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'laid.npz')))
    r=np.random.default_rng(77); U=r.uniform; C=R.C; T=R.turn; at=lambda i,x,z:C[i]+np.array([x,0.,z])
    F=lambda i:at(i,68,42); L=lambda i:at(i,-78,26)
    heap('h0',L(0),C[0],[('brk1',1.,'CONVEX_HULL',500,-16,-14,T(1.20,0,.1)),('brk0',1.,'CONVEX_HULL',500,12,-6,T(1.42,0,-.4)),('brk2',1.,'CONVEX_HULL',500,-14,12,T(1.05,.02,.3)),('brk3',1.,'CONVEX_HULL',500,16,14,T(1.75,.05,0)),('brk4',1.,'CONVEX_HULL',500,-2,4,T(1.25,0,.9))],seed=3,gap=20.)
    heap('h2r',F(2),C[2],[(f'hib{j%7}',U(17,23),'CONVEX_HULL',500,U(-24,24),U(-18,18),None) for j in range(12)],seed=5,gap=16.,ring=36)
    heap('h2l',L(2),C[2],[('gin0',1.,'CONVEX_HULL',900,-12,-12,T(.30,.02,.02)),('gin1',1.,'CONVEX_HULL',900,16,20,T(-.42,-.02,-.04)),('gin2',1.,'CONVEX_HULL',900,-32,24,T(.9,0,.05))],seed=7,gap=26.)
    heap('h3r',F(3),C[3],[('chr0',1.,'CONVEX_HULL',400,8,-20,T(-.30,0,.4)),('chr1',1.,'CONVEX_HULL',400,-16,-8,T(.55,0,1.4))]+[(f'chi{j%9}',U(.82,1.12),'CONVEX_HULL',300,U(-22,26),U(-14,22),T(U(0,6.28),r.normal()*.5,r.normal()*.5)) for j in range(30)],seed=9,gap=9.,ring=36)
    heap('h3l',L(3),C[3],[(f'bea{j%6}',U(.92,1.08),'CONVEX_HULL',300,U(-18,18),U(-14,16),None) for j in range(9)]+[(f'hus{j%16}',U(.85,1.22),'CONVEX_HULL',200,U(-20,20),U(-16,18),None) for j in range(56)],seed=11,gap=7.,ring=31,frames=320)
    heap('h4r',F(4),C[4],[(f'jun{j%6}',U(3.5,4.8),'CONVEX_HULL',160,U(-24,22),U(-12,22),None) for j in range(38)],seed=13,gap=6.,ring=33)
    np.savez_compressed(os.path.join(os.path.dirname(os.path.abspath(__file__)),'laid.npz'),**OUT_)
if __name__=='__main__': main()
