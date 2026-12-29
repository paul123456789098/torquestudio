# the jackpot: tokens pour out of the machine onto the wet stones. sim() is run once here, the film only plays it back
import bpy,math,random,os,sys
import numpy as np
from mathutils import Vector,Matrix,Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); NF=40; R,TH=.043,.0076
def token(seg=64,low=False):
    """a struck token: rim, beads, a lantern in the middle"""
    import kit
    from kit import Geo,N
    g=Geo(); r,h=R,TH/2
    if low: g.lathe([(r*.9,-h),(r,-h*.8),(r,h*.8),(r*.9,h)],'tok',28); return g.done('token_lo',0)
    face=[(1e-5,h*.62),(r*.70,h*.62),(r*.735,h*.72),(r*.76,h*.62),(r*.835,h*.62),(r*.86,h),(r*.965,h),(r,h*.72)]
    g.lathe([(a,-b) for a,b in face]+[(a,b) for a,b in face[::-1]],'tok',seg,cap=False)
    for s in(-1,1):
        for k in range(36): a=2*math.pi*k/36; g.push(Matrix.Translation((r*.80*math.cos(a),r*.80*math.sin(a),s*h*.62))); g.lathe([(r*.026,-h*.1),(r*.022,h*.16),(1e-5,h*.24)] if s>0 else [(1e-5,-h*.24),(r*.022,-h*.16),(r*.026,h*.1)],'tok',7,cap=False); g.pop()
        # the lantern mark, raised
        P=[(-.10,-.44),(.10,-.44),(.06,-.34),(.20,-.28),(.30,.20),(.38,.24),(.10,.46),(.05,.58),(-.05,.58),(-.10,.46),(-.38,.24),(-.30,.20),(-.20,-.28),(-.06,-.34)]; q=[(x*r*.82,y*r*.82) for x,y in P]; n=len(q); z0,z1=s*h*.60,s*h*.86; I=[(x*.9,y*.9) for x,y in q]
        vs=[(x,y,z0) for x,y in q]+[(x,y,z1) for x,y in I]; f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))]; g.add(vs,f if s>0 else [t[::-1] for t in f],'tok')
    # milled edge
    return g.done('token',0)
def material():
    import kit
    from kit import N
    s=N('tok'); p=s.n('TexCoord').outputs['Object']; rn=s.n('ObjectInfo').outputs['Random']; n1=s.noise(60,4,.6,vec=p); n2=s.noise(420,2,.5,vec=p); ao=s.n('AmbientOcclusion',samples=4); ao.inputs['Distance'].default_value=.0035
    d=s.math('ADD',s.maprange(n1,.42,.72,0,.35),s.maprange(ao.outputs['AO'],.4,.95,.7,0),clamp=True); s.bs(col=s.mix(d,(.98,.64,.21),(.34,.17,.045)),metal=1,rough=s.fmix(d,.13,.42),nor=s.bump(n2,.00012,.35)); kit._M['tok']=s.m; return s.m
def sim(n=900,seed=7,out=None):
    """bodies fall out of the front of the machine; the street itself is what they land on"""
    import film as FI
    from film import LC,TURN,D2R
    sc=bpy.context.scene; rnd=random.Random(seed); a=D2R(TURN['G']); fx,fy=math.sin(a),-math.cos(a); rx,ry=math.cos(a),math.sin(a)
    bpy.ops.rigidbody.world_add(); w=sc.rigidbody_world; w.substeps_per_frame=24; w.solver_iterations=30; w.time_scale=1.0; sc.render.fps=24; w.point_cache.frame_start=1; w.point_cache.frame_end=400
    # ground: every piece of road within reach, foot of the machine
    V=[];F_=[];o_=0
    for o in bpy.data.objects:
        if o.type!='MESH' or not any(w in ((o.get('path') or '')+' '.join(m.name for m in o.data.materials if m)) for w in('Road_01','Cobble','Pavement','Ground_Wet','Curbstones','Manhole')): continue
        me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); M=np.array(o.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; f=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',f); f=f.reshape(-1,3); c=v[f].mean(1); k=(np.hypot(c[:,0]-LC.x,c[:,1]-LC.y)<9)&(c[:,2]<.9)&(c[:,2]>-1); f=f[k]
        if len(f): V.append(v);F_.append(f+o_);o_+=len(v)
    V=np.concatenate(V);F_=np.concatenate(F_); u,inv=np.unique(F_,return_inverse=True); gm=bpy.data.meshes.new('gr'); gm.from_pydata(V[u].tolist(),[],inv.reshape(-1,3).tolist()); go=bpy.data.objects.new('gr',gm); sc.collection.objects.link(go); print('ground tris',len(F_),'z',V[u][:,2].min(),V[u][:,2].max())
    def body(o,kind,shape,**k):
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.rigidbody.object_add(type=kind); b=o.rigid_body; b.collision_shape=shape; b.use_margin=True; b.collision_margin=k.get('margin',.0008); b.friction=k.get('fr',.45); b.restitution=k.get('re',.32); b.linear_damping=.03; b.angular_damping=.06; b.mass=k.get('mass',.02); o.select_set(False); return b
    body(go,'PASSIVE','MESH',margin=.002,fr=.55,re=.30)
    for r,h0,h1 in((1.02,.0,.193+.16),(.775,.0,.46+.16),(.42,.6,.9),(.50,.9,1.02)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=h1-h0,location=(LC.x,LC.y,(h0+h1)/2)); body(bpy.context.object,'PASSIVE','CYLINDER' if r<.6 else 'MESH',margin=.002); bpy.context.object.name='st'
    import kit; material(); lo=token(low=True); me=lo.data; bpy.data.objects.remove(lo); T=[]
    for i in range(n):
        o=bpy.data.objects.new('t%04d'%i,me); sc.collection.objects.link(o); t0=1+int(40*(i/n)**.85); row=rnd.uniform(-.34,.34); lay=(i%14)*.012
        p=Vector((LC.x+fx*(.50+lay)+rx*row,LC.y+fy*(.50+lay)+ry*row,1.09+rnd.uniform(0,.10))); o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Quaternion((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized(); b=body(o,'ACTIVE','CYLINDER',fr=.35,re=.38); b.use_deactivation=True
        # thrown out: carried by hand up to its moment, then let go with speed
        v=rnd.uniform(1.3,4.7)*(1.0 if rnd.random()<.85 else 1.2); side=rnd.gauss(0,.62)+row*1.5; up=rnd.uniform(.4,2.2); vel=Vector((fx*v+rx*side,fy*v+ry*side,up)); b.kinematic=True; b.keyframe_insert('kinematic',frame=t0); b.kinematic=False; b.keyframe_insert('kinematic',frame=t0+2)
        for q,s in((0,0),(2,2)): o.location=p+vel*(s/24)-Vector((0,0,.5*9.81*(s/24)**2)); o.keyframe_insert('location',frame=t0+q)
        for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            if fc.data_path=='location':
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        T.append((o,t0))
    P=np.zeros((130,n,7),np.float32)
    for f in range(1,131):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
        for i,(o,t0) in enumerate(T): m=o.evaluated_get(dg).matrix_world; q=m.to_quaternion(); P[f-1,i]=(*m.translation,*q)
        if f%20==0: print('frame',f,'moving',int((np.abs(P[f-1,:,:3]-P[max(0,f-2),:,:3]).max(1)>.002).sum()),flush=True)
    np.savez_compressed(out or os.path.join(HERE,'coins.npz'),p=P,t0=np.array([t for _,t in T])); return P
def build(F):
    """all tokens as instances, moved by hand from the stored fall"""
    d=np.load(os.path.join(HERE,'coins.npz')); material(); o=token(); me=o.data; bpy.data.objects.remove(o); sc=bpy.context.scene; L=[]; P=d['p']; c=bpy.data.collections.new('tokens'); sc.collection.children.link(c)
    for i in range(P.shape[1]): q=bpy.data.objects.new('t%04d'%i,me); q.rotation_mode='QUATERNION'; q.lightgroup='shop'; c.objects.link(q); L.append(q)
    
    # more of them come straight from above and lie down flat in front of the lens
    import film as FI; rnd=random.Random(11); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); x0,y0=FI.LC.x+4.9*math.cos(math.radians(45)),FI.LC.y+4.9*math.sin(math.radians(45)); F.cx=[]; tries=0
    while len(F.cx)<330 and tries<6000:
        tries+=1; e=.75+2.9*rnd.random()**.8; w=rnd.uniform(-1,1)*(.30+.80*e); a=math.radians(211); x=x0+e*math.cos(a)-w*math.sin(a); y=y0+e*math.sin(a)+w*math.cos(a)
        if math.hypot(x-FI.LC.x,y-FI.LC.y)<1.12: continue
        h=sc.ray_cast(dg,Vector((x,y,1.4)),Vector((0,0,-1)),distance=1.6)
        if not h[0] or h[1].z>.33 or h[2].z<.8 or any((q[0]-x)**2+(q[1]-y)**2<(1.5*R)**2 for q in F.cx): continue
        n=h[2].lerp(Vector((0,0,1)),.35).normalized(); q=bpy.data.objects.new('e%04d'%len(F.cx),me); q.rotation_mode='QUATERNION'; q.lightgroup='shop'; c.objects.link(q); F.cx.append((x,y,h[1].z+TH/2+.001,n.to_track_quat('Z','Y')@Quaternion((0,0,1),rnd.uniform(0,6.28)),rnd.uniform(34,112),Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized(),rnd.uniform(9,20),rnd.uniform(-.5,.5),q))
    print('extra tokens',len(F.cx)); F.cp=P; a=math.radians(45); lens=np.array([-18.9+4.9*math.cos(a),-12.6+4.9*math.sin(a)]); F.ct=np.where((P[-1,:,2]<.1)|(np.hypot(P[-1,:,0]-lens[0],P[-1,:,1]-lens[1])<.75)|(np.hypot(P[-1,:,0]+18.9,P[-1,:,1]+12.6)>9),1e9,d['t0']); show(F,L,None); return L
def show(F,L,t):
    """t in frames of the fall (float). None: not there yet"""
    P=F.cp; n=P.shape[0]
    for x,y,z,q0,T,ax,sp,dr,o in F.cx:
        u=None if t is None else (T-t)/24
        if u is None or u>.62: o.hide_render=True; continue
        o.hide_render=False
        if u>0: o.location=(x+dr*u,y-dr*u,z+.4*u+4.9*u*u*1.6); o.rotation_quaternion=q0@Quaternion(ax,sp*u)
        else: v=min(-u*24/9,1); o.location=(x,y,z+.010*math.sin(math.pi*v)*(1-v)); o.rotation_quaternion=q0@Quaternion((1,0,0),.42*math.sin(v*9.4)*(1-v)**2)
    for i,o in enumerate(L):
        if t is None or t<F.ct[i]+.2: o.hide_render=True; continue
        a=min(n-1,t); k=int(a); f=a-k; p,q=P[k,i],P[min(n-1,k+1),i]; o.hide_render=False; o.location=p[:3]*(1-f)+q[:3]*f; A,B=Quaternion(p[3:]),Quaternion(q[3:]); o.rotation_quaternion=A.slerp(B if A.dot(B)>0 else -B,f) if f>0 else A
