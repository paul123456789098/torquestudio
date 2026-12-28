# instances whose place and turn change from frame to frame, with true motion blur between two moments
import bpy, numpy as np, math
from lib import hide
def scatter_live(name,src,n,var=None,scale=None,rot=None,pos=None,blurpos=True,blurrot=False):
    me=bpy.data.meshes.new(name); me.from_pydata([(0,0,-60)]*n,[],[])
    def att(k,t,f,a): d=me.attributes.new(k,t,'POINT'); d.data.foreach_set(f,np.asarray(a,'f').ravel()); return d
    z=np.zeros((n,3)); p=pos if pos is not None else np.tile([0,0,-60.],(n,1)); r=rot if rot is not None else z
    for k,a in (('p0',p),('p1',p),('r0',r),('r1',r)): att(k,'FLOAT_VECTOR','vector',a)
    att('scl','FLOAT','value',scale if scale is not None else np.ones(n)); att('var','FLOAT_VECTOR','vector',var if var is not None else np.random.default_rng(3).random((n,3)))
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N,L=ng.nodes,ng.links
    gi=N.new('NodeGroupInput');go=N.new('NodeGroupOutput');io=N.new('GeometryNodeInstanceOnPoints');oi=N.new('GeometryNodeObjectInfo');oi.inputs['Object'].default_value=src;oi.inputs['As Instance'].default_value=True
    st=N.new('GeometryNodeInputSceneTime'); b=N.new('ShaderNodeValue'); b.name='base'; k=N.new('ShaderNodeMath'); k.operation='SUBTRACT'; L.new(st.outputs['Frame'],k.inputs[0]); L.new(b.outputs[0],k.inputs[1])
    def lerp(a,c):
        A=N.new('GeometryNodeInputNamedAttribute');A.data_type='FLOAT_VECTOR';A.inputs[0].default_value=a;C=N.new('GeometryNodeInputNamedAttribute');C.data_type='FLOAT_VECTOR';C.inputs[0].default_value=c; m=N.new('ShaderNodeMix');m.data_type='VECTOR';m.clamp_factor=False;L.new(k.outputs[0],m.inputs[0]);L.new(A.outputs[0],m.inputs[4]);L.new(C.outputs[0],m.inputs[5]);return m.outputs[1]
    sp=N.new('GeometryNodeSetPosition'); L.new(gi.outputs[0],sp.inputs['Geometry']); L.new(lerp('p0','p1'),sp.inputs['Position']); e=N.new('FunctionNodeEulerToRotation'); L.new(lerp('r0','r1'),e.inputs[0]); a2=N.new('GeometryNodeInputNamedAttribute');a2.data_type='FLOAT';a2.inputs[0].default_value='scl'
    L.new(sp.outputs[0],io.inputs['Points']);L.new(oi.outputs['Geometry'],io.inputs['Instance']);L.new(e.outputs[0],io.inputs['Rotation']);L.new(a2.outputs[0],io.inputs['Scale']);L.new(io.outputs[0],go.inputs[0])
    m=ob.modifiers.new('i','NODES'); m.node_group=ng; hide(src); ob['ng']=name; return ob
def feed(ob,frame,p0=None,p1=None,r0=None,r1=None):
    me=ob.data
    for k,a in(('p0',p0),('p1',p1),('r0',r0),('r1',r1)):
        if a is not None: me.attributes[k].data.foreach_set('vector',np.asarray(a,'f').ravel())
    bpy.data.node_groups[ob['ng']].nodes['base'].outputs[0].default_value=frame; me.update(); me.update_tag(); ob.update_tag(refresh={'OBJECT','DATA','TIME'}); bpy.data.node_groups[ob['ng']].update_tag()
def spring(u):
    u=np.maximum(u,0); return np.where(u<=0,0,1-np.exp(-4.6*u)*(np.cos(8.4*u)+.35*np.sin(8.4*u)))
def ease(u,k=2): u=np.clip(u,0,1); return u*u*(3-2*u) if k==2 else u**3*(u*(u*6-15)+10)
def path(keys,f):
    # camera keys: frame, position, look, lens, focus, fstop: smooth through every key
    from numpy import array as A
    F=[k[0] for k in keys]; Q=A([[*k[1],*k[2],math.log(k[3]),math.log(k[4]),k[5]] for k in keys],float); n=len(F); f=min(max(f,F[0]),F[-1]); i=max(0,min(n-2,int(np.searchsorted(F,f,side='right'))-1)); h=F[i+1]-F[i]; t=(f-F[i])/h
    def tan(j):
        if j==0 or j==n-1: return np.zeros(Q.shape[1])
        a,b=(Q[j]-Q[j-1])/(F[j]-F[j-1]),(Q[j+1]-Q[j])/(F[j+1]-F[j]); return np.where(a*b>0,2*a*b/(a+b+1e-12),0) if True else (a+b)/2
    m0,m1=tan(i)*h,tan(i+1)*h; t2,t3=t*t,t**3; q=(2*t3-3*t2+1)*Q[i]+(t3-2*t2+t)*m0+(-2*t3+3*t2)*Q[i+1]+(t3-t2)*m1; return q[:3],q[3:6],math.exp(q[6]),math.exp(q[7]),q[8]
def aim(cam,q,roll=0,shake=None):
    from mathutils import Vector, Euler
    p,l,lens,foc,fs=q; p=Vector(p); l=Vector(l)
    if shake is not None: p+=Vector(shake[:3]); l+=Vector(shake[3:6])
    d=l-p; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Euler((0,0,roll)).to_quaternion(); cam.location=p; c=cam.data; c.lens=lens; c.dof.focus_distance=foc; c.dof.aperture_fstop=fs
def hand(f,amp=1.0,seed=0):
    # a camera held by an operator: slow drift with a little tremor
    r=np.random.default_rng(seed); ph=r.random((6,4))*6.28; w=np.array([.045,.11,.23,.51]); a=np.array([1,.5,.22,.07]); return amp*(np.sin(f*w[None]+ph)*a).sum(1)*np.array([.012,.012,.010,.05,.05,.04])
def chrome():
    from lib import M
    m=M('chrome'); v=m.inst(); o=m.co(); sh=m.vadd(o,m.scl(v,(9,5,7))); a=m.noise(sh,2.2,6,.65); b=m.noise(sh,14,5,.7); sc=m.rng(m.voro(m.scl(sh,(1,9,1)),16,'DISTANCE_TO_EDGE'),0,.006,1,0); ro=m.add(m.rng(m.add(m.mul(a,.6),m.mul(b,.4)),.42,.72,.012,.075),m.mul(sc,.05)); du=m.mul(m.rng(a,.55,.8),.10); m.pbr(Base_Color=m.mix(du,(.80,.795,.785),(.42,.38,.33)),Metallic=1,Roughness=ro,Normal=m.bump(m.mul(sc,-.3),.0004,.5)); return m.m
def ballsrc(R,mat,seg=5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=seg,radius=R,location=(0,0,0)); b=bpy.context.object; b.data.shade_smooth(); b.data.materials.append(mat); b.name='ballsrc'; return b
