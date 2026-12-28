# Vera: paper bodies in Blender. shared by look tests, bakes and stills
import bpy, bmesh, math, os, sys, zlib, struct, random
import numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import tessellate_polygon
HOME=os.path.expanduser('~/claude-blend'); A=HOME+'/assets/re_vera'; S_=float(os.environ.get('SCALE','1')); OUT=HOME+'/out/re_vera'; os.makedirs(OUT,exist_ok=True)
PAGES=52; TP=.05; TB=.24
def levels():
    y=0; L=[]
    for b in range(5):
        for i in range(PAGES+2):
            bd=i in(0,PAGES+1); t=TB if bd else TP; L.append((y,t,int(bd),b)); y+=t
    return L,y
def srgb(h,k=1.):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)*k for x in c)
CLOTH=[srgb('#1b2743'),srgb('#46535f'),srgb('#1c3a30'),srgb('#5b1a26'),srgb('#17191e')]
def reset(rx=1200,ry=900,spp=96,exp=0.,look='None',transparent=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    sc.render.engine='CYCLES'
    try:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    except Exception as e: print('CPU',e); sc.cycles.device='CPU'
    sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.adaptive_threshold=.02
    sc.cycles.max_bounces=10; sc.cycles.diffuse_bounces=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
    sc.render.resolution_x=int(rx*S_); sc.render.resolution_y=int(ry*S_); sc.cycles.samples=int(os.environ.get('SPP',spp)); sc.render.film_transparent=transparent
    sc.view_settings.view_transform='AgX'; sc.view_settings.look=look; sc.view_settings.exposure=exp
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
    return sc
def link(o): bpy.context.scene.collection.objects.link(o); return o
def unpack(raw):
    nh,n=struct.unpack_from('<II',raw,0); o=8; head=np.frombuffer(raw,np.uint16,nh,o); o+=2*nh; lo=np.frombuffer(raw,np.uint8,2*n,o).astype(np.int32); hi=np.frombuffer(raw,np.uint8,2*n,o+2*n).astype(np.int32)
    v=lo|(hi<<8); v=np.where(v>32767,v-65536,v); X=v[:n]; Z=v[n:]; L=[]; h=p=0
    while h<nh:
        no,nn=int(head[h]),int(head[h+1]); h+=2; R=[]
        for i in range(no+nn): k=int(head[h]); h+=1; R.append(np.stack([np.cumsum(X[p:p+k]),np.cumsum(Z[p:p+k])],1)/500.); p+=k
        L.append((R[:no],R[no:]))
    return L
def load(name):
    b=open(f'{A}/data/{name}.bin','rb').read(); k=struct.unpack_from('<I',b,0)[0]; f=lambda z:unpack(zlib.decompress(z,-15)); return f(b[4:4+k]),f(b[4+k:])
def inside(P,x,y):
    c=False; j=len(P)-1
    for i in range(len(P)):
        if (P[i][1]>y)!=(P[j][1]>y) and x<(P[j][0]-P[i][0])*(y-P[i][1])/(P[j][1]-P[i][1])+P[i][0]: c=not c
        j=i
    return c
def h1(i): s=math.sin(i*127.1+3.3)*43758.5453; return s-math.floor(s)
def stack(name,mats,gap=0.,jit=1.,only=None,shift=None,z0=0.):
    """one object per kind (pages, five cloths) from the packed outlines; blender z up, front is -y"""
    lv,_=load(name); L,H=levels(); buckets={}
    y=0
    for i,((yy,t,bd,b),(O,Hs)) in enumerate(zip(L,lv)):
        base=y; y+=t+gap
        if not O or (only and not only(i)): continue
        dx,dz=((h1(i)-.5)*.05*jit,(h1(i+500)-.5)*.05*jit); a=(h1(i+900)-.5)*.012*jit; c,s=math.cos(a),math.sin(a)
        if shift: sx,sz=shift(i); dx+=sx; dz+=sz
        B=buckets.setdefault('c%d'%b if bd else 'p',([],[],[],[]))
        V,F,U,T=B; used=[False]*len(Hs); t2=t*.985
        for o in O:
            hs=[]
            for k,q in enumerate(Hs):
                if not used[k] and inside(o,*q[0]): used[k]=True; hs.append(q)
            rings=[o]+hs; tri=tessellate_polygon([[Vector((p[0],p[1],0)) for p in r] for r in rings]); flat=np.vstack(rings); n=len(flat); v0=len(V)
            P=np.stack([flat[:,0]*c+flat[:,1]*s+dx,-(-flat[:,0]*s+flat[:,1]*c+dz)],1)
            for zz in (base+t2,base): V.extend((float(p[0]),float(p[1]),z0+zz) for p in P)
            for q in tri:
                a_,b_,c_=q; k=(P[b_]-P[a_]); m=(P[c_]-P[a_]); up=k[0]*m[1]-k[1]*m[0]>0; q=(a_,b_,c_) if up else (a_,c_,b_)
                F.append((v0+q[0],v0+q[1],v0+q[2])); F.append((v0+n+q[0],v0+n+q[2],v0+n+q[1]))
                U+= [(flat[j][0],flat[j][1]) for j in q]+[(flat[j][0],flat[j][1]) for j in (q[0],q[2],q[1])]; T+=[(h1(i+77),0.)]*6
            k0=0
            for r in rings:
                m=len(r); u=0.
                for j in range(m):
                    k=(j+1)%m; d=float(np.linalg.norm(r[k]-r[j])); F.append((v0+k0+j,v0+n+k0+j,v0+n+k0+k,v0+k0+k)); U+=[(u,1),(u,0),(u+d,0),(u+d,1)]; T+=[(h1(i+77),1.)]*4; u+=d
                k0+=m
    obs=[]
    for k,(V,F,U,T) in buckets.items():
        me=bpy.data.meshes.new(name+k); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.array(U,np.float32).ravel()); tv=me.uv_layers.new(name='info'); tv.data.foreach_set('uv',np.array(T,np.float32).ravel())
        me.materials.append(mats[k]); me.update(); me.validate(); o=link(bpy.data.objects.new(name+k,me)); bpy.context.view_layer.objects.active=o; o.select_set(True)
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50))
        except Exception as e: print(e)
        o.select_set(False); obs.append(o)
    return obs,y
# ---------- node helpers
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.out=s.t.nodes['Material Output']
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b); return a
    def math(s,op,a,b=None,c=None):
        x=s.n('Math',operation=op)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'links') or hasattr(v,'is_linked'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=v
        return x.outputs[0]
    def mix(s,f,a,b,bt='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=bt)
        for i,v in ((0,f),(6,a),(7,b)):
            if hasattr(v,'is_linked'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 else v
        return x.outputs[2]
    def noise(s,vec,scale,detail=4,rough=.55,dim='3D'):
        x=s.n('TexNoise',noise_dimensions=dim); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough
        if vec is not None: s.l(vec,x.inputs['Vector'])
        return x.outputs[0]
    def ramp(s,f,stops):
        x=s.n('ValToRGB'); r=x.color_ramp
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; e.color=(*c,1) if len(c)==3 else c
        s.l(f,x.inputs[0]); return x.outputs[0]
    def bump(s,h,strength,dist,normal=None):
        x=s.n('Bump'); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist; s.l(h,x.inputs['Height'])
        if normal: s.l(normal,x.inputs['Normal'])
        return x.outputs[0]
def mat_page(print_img=None):
    s=N('page'); uv=s.n('UVMap',uv_map='uv').outputs[0]; inf=s.n('UVMap',uv_map='info').outputs[0]; sp=s.n('SeparateXYZ'); s.l(inf,sp.inputs[0]); hs,side=sp.outputs[0],sp.outputs[1]
    su=s.n('SeparateXYZ'); s.l(uv,su.inputs[0]); u,v=su.outputs[0],su.outputs[1]
    # leaves on the cut edge
    hv=s.n('CombineXYZ'); s.l(s.math('MULTIPLY_ADD',hs,90.,s.math('MULTIPLY',u,.8)),hv.inputs[0]); s.l(s.math('MULTIPLY_ADD',v,3.2,s.math('MULTIPLY',hs,57.)),hv.inputs[1])
    leaf=s.noise(hv.outputs[0],2.2,2,.6); gv=s.n('CombineXYZ'); s.l(s.math('MULTIPLY',u,9.),gv.inputs[0]); s.l(s.math('MULTIPLY',hs,190.),gv.inputs[1]); mott=s.noise(gv.outputs[0],1.,5,.6)
    base=s.ramp(hs,[(0.,(.80,.735,.60)),(.5,(.86,.81,.70)),(1.,(.885,.85,.765))])
    edge=s.mix(s.ramp(leaf,[(.33,(.0,.0,.0)),(.62,(1,1,1))]),s.mix(1.,base,(.80,.75,.67),'MULTIPLY'),base); edge=s.mix(1.,edge,s.ramp(mott,[(.2,(.88,.865,.84)),(.7,(1.03,1.02,1.))]),'MULTIPLY')
    top=base
    if print_img:
        im=s.n('TexImage',image=print_img,extension='REPEAT'); mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(1/20,1/20,1); s.l(uv,mp.inputs[0]); of=s.n('CombineXYZ'); s.l(s.math('MULTIPLY',hs,7.),of.inputs[0]); s.l(s.math('MULTIPLY',hs,3.),of.inputs[1]); s.l(of.outputs[0],mp.inputs['Location']); s.l(mp.outputs[0],im.inputs[0]); top=s.mix(1.,base,im.outputs[0],'MULTIPLY')
    tc=s.n('TexCoord').outputs['Object']; fib=s.noise(tc,38.,6,.7); top=s.mix(1.,top,s.ramp(fib,[(.2,(.9,.89,.87)),(.8,(1.05,1.04,1.03))]),'MULTIPLY')
    s.l(s.mix(side,top,edge),s.b.inputs['Base Color']); s.b.inputs['Roughness'].default_value=.86; s.b.inputs['Specular IOR Level'].default_value=.25; s.b.inputs['Sheen Weight'].default_value=.12
    s.b.inputs['Subsurface Weight'].default_value=.25; s.b.inputs['Subsurface Radius'].default_value=(1.,.75,.5); s.b.inputs['Subsurface Scale'].default_value=.12
    s.l(s.bump(s.math('ADD',s.math('MULTIPLY',leaf,side),s.math('MULTIPLY',fib,.25)),.5,.02),s.b.inputs['Normal']); return s.m
def weave(s,vec,pitch):
    """book cloth height: over-under threads with uneven yarn; returns height, thread mask noise"""
    mp=s.n('VectorMath',operation='SCALE'); s.l(vec,mp.inputs[0]); mp.inputs['Scale'].default_value=1/pitch
    wob=s.noise(vec,3.,3); add=s.n('VectorMath',operation='ADD'); s.l(mp.outputs[0],add.inputs[0]); w3=s.n('CombineXYZ'); s.l(s.math('MULTIPLY',wob,1.2),w3.inputs[0]); s.l(s.math('MULTIPLY',wob,-1.1),w3.inputs[1]); s.l(w3.outputs[0],add.inputs[1])
    q=s.n('SeparateXYZ'); s.l(add.outputs[0],q.inputs[0]); x,y=q.outputs[0],q.outputs[1]
    sx=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',x,math.pi))); sy=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',y,math.pi)))
    ck=s.math('SINE',s.math('MULTIPLY',s.math('ADD',s.math('FLOOR',x),s.math('FLOOR',y)),math.pi)); par=s.math('ABSOLUTE',s.math('SUBTRACT',s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',s.math('ADD',s.math('FLOOR',x),s.math('FLOOR',y)),.5)),2.),0.))
    warp=s.math('MULTIPLY',sx,s.math('MULTIPLY_ADD',sy,.55,.45)); weft=s.math('MULTIPLY',sy,s.math('MULTIPLY_ADD',sx,.55,.45)); h=s.math('ADD',s.math('MULTIPLY',warp,par),s.math('MULTIPLY',weft,s.math('SUBTRACT',1.,par)))
    yarn=s.noise(mp.outputs[0],.35,4); return s.math('MULTIPLY',h,s.math('MULTIPLY_ADD',yarn,.7,.6)),yarn
def mat_cloth(col,name='cloth',pitch=.045,uvname=None,wear=.35):
    s=N(name); vec=s.n('UVMap',uv_map=uvname).outputs[0] if uvname else s.n('TexCoord').outputs['Object']; h,yarn=weave(s,vec,pitch)
    c=s.mix(h,tuple(x*.42 for x in col),tuple(min(1,x*1.35+.004) for x in col)); geo=s.n('NewGeometry'); pt=s.ramp(geo.outputs['Pointiness'],[(.5,(0,0,0)),(.62,(1,1,1))]); nw=s.noise(s.n('TexCoord').outputs['Object'],1.7,6,.65)
    w=s.math('MULTIPLY',pt,s.ramp(nw,[(.42,(0,0,0)),(.6,(1,1,1))])); c=s.mix(s.math('MULTIPLY',w,wear),c,tuple(x*.5+.22 for x in col)); dust=s.noise(vec,.9,5,.6); c=s.mix(s.math('MULTIPLY',dust,.10),c,(.55,.53,.5))
    s.l(c,s.b.inputs['Base Color']); s.b.inputs['Roughness'].default_value=.82; s.b.inputs['Sheen Weight'].default_value=.35; s.b.inputs['Sheen Roughness'].default_value=.45; s.b.inputs['Specular IOR Level'].default_value=.22
    s.l(s.bump(h,.75,.018),s.b.inputs['Normal']); return s.m
def mat_plain(name,col,rough=.6,metal=0.,spec=.5):
    s=N(name); s.b.inputs['Base Color'].default_value=(*col,1); s.b.inputs['Roughness'].default_value=rough; s.b.inputs['Metallic'].default_value=metal; s.b.inputs['Specular IOR Level'].default_value=spec; return s.m
def mat_emit(name,col,k,cam=None):
    s=N(name); s.t.nodes.remove(s.b); e=s.n('Emission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k
    if cam is not None: lp=s.n('LightPath'); s.l(s.math('ADD',s.math('MULTIPLY',lp.outputs[0],cam),s.math('MULTIPLY',s.math('SUBTRACT',1.,lp.outputs[0]),k)),e.inputs[1])
    s.l(e.outputs[0],s.out.inputs[0]); return s.m
def area(loc,target,size,power,col=(1,1,1),shape='RECTANGLE',spread=None):
    l=bpy.data.lights.new('a','AREA'); l.shape=shape; l.size=size[0]; l.size_y=size[1]; l.energy=power; l.color=col
    if spread: l.spread=spread
    o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def camera(loc,target,fov=24,shift=(0,0)):
    c=bpy.data.cameras.new('c'); c.sensor_fit='VERTICAL'; c.angle=math.radians(fov); c.clip_end=2000; c.shift_x,c.shift_y=shift; o=link(bpy.data.objects.new('c',c)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def mods(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    return o
def prism(name,pts,z0,z1,bev,mat,seg=4,ang=30):
    """closed outline extruded along z, bevelled"""
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((*p,z0)) for p in pts]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,z1-z0),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=link(bpy.data.objects.new(name,me)); me.materials.append(mat)
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.harden_normals=False; mods(o)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35)); return o
def render(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); print('saved',path)
