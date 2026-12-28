# shared tools for the stadium film: meshes, instancing, materials, light, camera, render
import bpy, math, os, sys, random, json
import numpy as np
from mathutils import Vector, Matrix, Euler
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; return s
def mesh_obj(name,verts,faces,mat=None,smooth=True,col=None,uv=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    if smooth: me.shade_smooth()
    if uv is not None:
        l=me.uv_layers.new(name='UVMap'); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.asarray(uv,'f')[vi].ravel())
    ob=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(ob)
    if mat: me.materials.append(mat)
    return ob
def rrect(w,h,r,n=24):
    # outline of a rounded rectangle, r: one radius or (top,bottom), counter clockwise from the middle of the right side
    rt,rb=(r if isinstance(r,(tuple,list)) else (r,r)); P=[]
    for cx,cy,a0,rr in ((w/2-rt,h/2-rt,0,rt),(-w/2+rt,h/2-rt,90,rt),(-w/2+rb,-h/2+rb,180,rb),(w/2-rb,-h/2+rb,270,rb)):
        for i in range(n): a=math.radians(a0+90*i/(n-1)); P.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    # resample evenly
    P=np.array(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[P,P[:1]],axis=0).T))]; t=np.linspace(0,d[-1],n*4+1)[:-1]; Q=np.r_[P,P[:1]]
    return np.c_[np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])]
def shell(name,outline,f,rings=10,lip=(.006,.016),thick=.004,mat=None,back=True,closed=False):
    # a moulded shell: polar grid inside the outline, height f(x,y), a rolled lip going down, and an underside
    N=len(outline); V=[]; F=[]; c=outline.mean(0)
    V.append((c[0],c[1],f(c[0],c[1])))
    ts=[(i+1)/rings for i in range(rings)]
    for t in ts:
        for p in outline: q=c+(p-c)*t; V.append((q[0],q[1],f(q[0],q[1])))
    def ring(k): return 1+k*N
    for i in range(N): F.append((0,ring(0)+i,ring(0)+(i+1)%N))
    for k in range(rings-1):
        for i in range(N): a,b=ring(k)+i,ring(k)+(i+1)%N; F.append((a,ring(k+1)+i,ring(k+1)+(i+1)%N,b))
    # normals of the outline in plan
    d=np.roll(outline,-1,0)-np.roll(outline,1,0); nr=np.c_[d[:,1],-d[:,0]]; nr/=np.linalg.norm(nr,axis=1)[:,None]
    last=ring(rings-1); r,dep=lip; segs=5; prof=[(r*math.sin(a),-r*(1-math.cos(a))) for a in [math.pi/2*(j+1)/segs for j in range(segs)]]+[(r,-dep),(r-thick*.5,-dep-thick*.5),(r-thick,-dep),(r-thick,-r-thick*.4),(-.002,-thick-.001)]
    prev=last
    for o,z in prof:
        base=len(V)
        for i,p in enumerate(outline): q=p+nr[i]*o; V.append((q[0],q[1],f(p[0],p[1])+z))
        for i in range(N): F.append((prev+i,base+i,base+(i+1)%N,prev+(i+1)%N))
        prev=base
    if back:
        for t in reversed(ts[:-1]):
            base=len(V)
            for p in outline: q=c+(p-c)*t; V.append((q[0],q[1],f(q[0],q[1])-thick))
            for i in range(N): F.append((prev+i,base+i,base+(i+1)%N,prev+(i+1)%N))
            prev=base
        V.append((c[0],c[1],f(c[0],c[1])-thick)); k=len(V)-1
        for i in range(N): F.append((prev+i,k,prev+(i+1)%N))
    return mesh_obj(name,V,F,mat)
def box(name,size,loc=(0,0,0),bev=.004,seg=2,mat=None,rot=None):
    x,y,z=[s/2 for s in size]; V=[(sx*x,sy*y,sz*z) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    ob=mesh_obj(name,V,F,mat,smooth=False); ob.location=loc
    if rot: ob.rotation_euler=rot
    if bev: m=ob.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.limit_method='NONE'; ob.data.shade_smooth()
    return ob
def tube(name,pts,r,mat=None,cyc=False,res=6):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True
    s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.points.foreach_set('co',np.c_[np.array(pts,'f'),np.ones(len(pts))].ravel()); s.use_cyclic_u=cyc; s.use_smooth=True
    ob=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(ob)
    if mat: cu.materials.append(mat)
    return ob
def join(obs,name=None):
    dg=bpy.context.evaluated_depsgraph_get(); 
    import bmesh
    out=[];mats=[];bm=bmesh.new()
    for o in obs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); off=len(mats); mats+=[m for m in me.materials] or [None]
        n0=len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]: f.material_index+=off
    # merge equal materials
    um=[];ix=[]
    for m in mats:
        if m not in um: um.append(m)
        ix.append(um.index(m))
    for f in bm.faces: f.material_index=ix[f.material_index]
    me=bpy.data.meshes.new(name or obs[0].name); bm.to_mesh(me); bm.free()
    for m in um: me.materials.append(m)
    ob=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(ob)
    for o in obs: bpy.data.objects.remove(o)
    return ob
def hide(ob): ob.hide_render=True; ob.hide_viewport=False; return ob
_ng={}
def scatter(name,src,pts,rot=None,scale=None,var=None):
    # instances of one object on points, each with its own turn, size and a random number for the shader
    n=len(pts); me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in pts],[],[])
    def att(k,t,a,f): d=me.attributes.new(k,t,'POINT'); d.data.foreach_set(f,np.asarray(a,'f').ravel())
    att('rot','FLOAT_VECTOR',rot if rot is not None else np.zeros((n,3)),'vector'); att('scl','FLOAT',scale if scale is not None else np.ones(n),'value')
    att('var','FLOAT_VECTOR',var if var is not None else np.random.default_rng(3).random((n,3)),'vector')
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    ng=bpy.data.node_groups.new(name,'GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=ng.nodes;L=ng.links; gi=N.new('NodeGroupInput');go=N.new('NodeGroupOutput');io=N.new('GeometryNodeInstanceOnPoints');oi=N.new('GeometryNodeObjectInfo');oi.inputs['Object'].default_value=src;oi.inputs['As Instance'].default_value=True
    ar=N.new('GeometryNodeInputNamedAttribute');ar.data_type='FLOAT_VECTOR';ar.inputs[0].default_value='rot';e=N.new('FunctionNodeEulerToRotation');a2=N.new('GeometryNodeInputNamedAttribute');a2.data_type='FLOAT';a2.inputs[0].default_value='scl'
    L.new(gi.outputs[0],io.inputs['Points']);L.new(oi.outputs['Geometry'],io.inputs['Instance']);L.new(ar.outputs[0],e.inputs[0]);L.new(e.outputs[0],io.inputs['Rotation']);L.new(a2.outputs[0],io.inputs['Scale']);L.new(io.outputs[0],go.inputs[0])
    m=ob.modifiers.new('i','NODES'); m.node_group=ng; hide(src); return ob
# ---------------------------------------------------------------- node shorthand
class M:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s,kind,ins=None,**kw):
        x=s.t.nodes.new('ShaderNode'+kind)
        for k,v in kw.items(): setattr(x,k,v)
        for k,v in (ins or {}).items(): s.put(x.inputs[k],v)
        return x
    def put(s,sock,v):
        if hasattr(v,'is_output'): s.t.links.new(v,sock)
        elif v is not None:
            try: sock.default_value=v
            except Exception: sock.default_value=(*v,1) if len(v)==3 else v
    def math(s,op,a,b=None,c=None,clamp=False):
        x=s.t.nodes.new('ShaderNodeMath'); x.operation=op; x.use_clamp=clamp
        for i,v in enumerate((a,b,c)):
            if v is not None: s.put(x.inputs[i],v)
        return x.outputs[0]
    def mul(s,a,b): return s.math('MULTIPLY',a,b)
    def add(s,a,b): return s.math('ADD',a,b)
    def sub(s,a,b): return s.math('SUBTRACT',a,b)
    def pw(s,a,b): return s.math('POWER',a,b)
    def rng(s,v,a,b,c=0,d=1,smooth=False):
        x=s.t.nodes.new('ShaderNodeMapRange'); x.clamp=True
        if smooth: x.interpolation_type='SMOOTHSTEP'
        for i,q in enumerate((v,a,b,c,d)): s.put(x.inputs[i],q)
        return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode; s.put(x.inputs[0],f); s.put(x.inputs[6],a); s.put(x.inputs[7],b); return x.outputs[2]
    def mixf(s,f,a,b):
        x=s.t.nodes.new('ShaderNodeMix'); s.put(x.inputs[0],f); s.put(x.inputs[2],a); s.put(x.inputs[3],b); return x.outputs[0]
    def noise(s,co,scale,detail=4,rough=.55,dist=0,w=None,out=0,lac=2.0):
        x=s.t.nodes.new('ShaderNodeTexNoise')
        if w is not None: x.noise_dimensions='4D'; s.put(x.inputs['W'],w)
        s.put(x.inputs['Vector'],co); s.put(x.inputs['Scale'],scale); s.put(x.inputs['Detail'],detail); s.put(x.inputs['Roughness'],rough); s.put(x.inputs['Distortion'],dist); s.put(x.inputs['Lacunarity'],lac); return x.outputs[out]
    def voro(s,co,scale,feature='F1',out='Distance',rand=1):
        x=s.t.nodes.new('ShaderNodeTexVoronoi'); x.feature=feature; s.put(x.inputs['Vector'],co); s.put(x.inputs['Scale'],scale); s.put(x.inputs['Randomness'],rand); return x.outputs[out]
    def co(s,kind='Object'): return s.n('TexCoord').outputs[kind]
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def nor(s): return s.n('NewGeometry').outputs['Normal']
    def sep(s,v): x=s.n('SeparateXYZ',{0:v}); return x.outputs[0],x.outputs[1],x.outputs[2]
    def com(s,a,b,c): return s.n('CombineXYZ',{0:a,1:b,2:c}).outputs[0]
    def scl(s,v,k): 
        x=s.t.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; s.put(x.inputs[0],v); s.put(x.inputs[1],k); return x.outputs[0]
    def vadd(s,v,k):
        x=s.t.nodes.new('ShaderNodeVectorMath'); x.operation='ADD'; s.put(x.inputs[0],v); s.put(x.inputs[1],k); return x.outputs[0]
    def inst(s,k='var'): x=s.n('Attribute',attribute_type='INSTANCER',attribute_name=k); return x.outputs['Vector']
    def ramp(s,f,stops):
        x=s.t.nodes.new('ShaderNodeValToRGB'); s.put(x.inputs[0],f); el=x.color_ramp.elements
        while len(el)<len(stops): el.new(.5)
        for e,(p,c) in zip(el,stops): e.position=p; e.color=(*c,1) if len(c)==3 else c
        return x.outputs[0]
    def bump(s,h,dist=.001,strength=1,nor=None):
        x=s.t.nodes.new('ShaderNodeBump'); s.put(x.inputs['Height'],h); x.inputs['Distance'].default_value=dist; x.inputs['Strength'].default_value=strength
        if nor is not None: s.put(x.inputs['Normal'],nor)
        return x.outputs[0]
    def bevel(s,r=.004): return s.n('Bevel',{'Radius':r},samples=4).outputs[0]
    def edge(s,r=.006):
        # bright on worn edges: how far the rounded normal turns away from the true one
        b=s.n('Bevel',{'Radius':r},samples=6).outputs[0]; x=s.t.nodes.new('ShaderNodeVectorMath'); x.operation='DOT_PRODUCT'; s.put(x.inputs[0],b); s.put(x.inputs[1],s.nor()); return s.sub(1,x.outputs['Value'])
    def pbr(s,**k):
        x=s.t.nodes.new('ShaderNodeBsdfPrincipled')
        for a,v in k.items(): s.put(x.inputs[a.replace('_',' ')],v)
        s.t.links.new(x.outputs[0],s.out.inputs['Surface']); return x
def lin(h): h=h.lstrip('#'); return tuple((lambda v: v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in (0,2,4))
# ---------------------------------------------------------------- light, camera, render
def camera(loc,look,lens=50,sensor=36,focus=None,fstop=None,blades=9,roll=0,shift=(0,0)):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); c.lens=lens; c.sensor_width=sensor; c.clip_end=5000; c.clip_start=.01
    d=Vector(look)-Vector(loc); q=d.to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion(); o.location=loc; c.shift_x,c.shift_y=shift
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or d.length; c.dof.aperture_blades=blades; c.dof.aperture_rotation=.3; c.dof.aperture_ratio=1.0
    bpy.context.scene.camera=o; return o
def sun(direction,energy,color,angle=.53,group=None):
    l=bpy.data.lights.new('sun','SUN'); l.energy=energy; l.color=color; l.angle=math.radians(angle); o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(direction).to_track_quat('-Z','Y'); return o
def area(loc,look,size,energy,color=(1,1,1),shape='RECTANGLE',spread=180):
    l=bpy.data.lights.new('area','AREA'); l.energy=energy; l.color=color; l.shape=shape; l.size=size[0]; l.size_y=size[1]; l.spread=math.radians(spread); o=bpy.data.objects.new('area',l); bpy.context.scene.collection.objects.link(o); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.location=loc; return o
def sky(elev,rot,strength=1,disc=False,air=1,dust=1,ozone=1,alt=0,size=.545):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); s=t.nodes.new('ShaderNodeTexSky')
    kinds=[e.identifier for e in s.bl_rna.properties['sky_type'].enum_items]; s.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in kinds else 'NISHITA'
    s.sun_elevation=math.radians(elev); s.sun_rotation=math.radians(rot); s.sun_disc=disc; s.altitude=alt; s.air_density=air
    for k in ('aerosol_density','dust_density'):
        if hasattr(s,k): setattr(s,k,dust)
    s.ozone_density=ozone
    if disc: s.sun_size=math.radians(size)
    b=t.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value=strength; t.links.new(s.outputs[0],b.inputs[0]); o=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0]); return w,s,b
def setup(W,H,spp,path,pct=100,exr=True,bounces=8,thr=.02,mblur=None,clamp=8,passes=()):
    s=bpy.context.scene; r=s.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=pct; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.max_bounces=bounces; c.diffuse_bounces=min(4,bounces); c.glossy_bounces=bounces; c.transmission_bounces=max(bounces,8); c.transparent_max_bounces=24; c.sample_clamp_indirect=clamp; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.6; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'; c.use_light_tree=True
    r.use_persistent_data=True
    if mblur: r.use_motion_blur=True; r.motion_blur_shutter=mblur
    s.view_settings.view_transform='Raw' if exr else 'AgX'; im=r.image_settings
    if exr: im.file_format='OPEN_EXR'; im.color_depth='16'; im.color_mode='RGB'; im.exr_codec='DWAA'
    r.filepath=path; r.film_transparent=False
    try: sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu; cgpu.enable(spp)
    except Exception: s.cycles.device='CPU'; r.threads_mode='AUTO'
def mist(a,b):
    # distance to every point, kept beside the picture: the air is mixed in later
    s=bpy.context.scene; s.view_layers[0].use_pass_mist=True; m=s.world.mist_settings; m.use_mist=True; m.start=a; m.depth=b-a; m.falloff='LINEAR'; im=s.render.image_settings
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='DWAA'
def render(): 
    import time; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',round(time.time()-t,1),'s',bpy.context.scene.render.filepath,flush=True)
def groups(names,path,noisy=(),extra=()):
    # every light on its own layer, denoised on its own: later they are mixed live in the browser
    s=bpy.context.scene; vl=s.view_layers[0]; vl.use_pass_z=True; vl.cycles.denoising_store_passes=True; s.cycles.use_denoising=False
    for n in names: g=vl.lightgroups.add(); g.name=n
    ng=bpy.data.node_groups.new('comp','CompositorNodeTree'); s.compositing_node_group=ng; N,L=ng.nodes,ng.links; r=N.new('CompositorNodeRLayers'); r.scene=s
    fo=N.new('CompositorNodeOutputFile'); d,f=os.path.split(path); fo.directory=d; fo.file_name=''; fm=fo.format; fm.media_type='IMAGE' if hasattr(fm,'media_type') else None; fm.file_format='OPEN_EXR'; fm.color_mode='RGB'; fm.color_depth='16'; fm.exr_codec='DWAA'
    out={o.name:o for o in r.outputs}
    for n in names:
        dn=N.new('CompositorNodeDenoise'); L.new(out['Combined_'+n],dn.inputs['Image'])
        for k in('Normal','Albedo'): L.new(out['Denoising '+k],dn.inputs[k])
        fo.file_output_items.new('RGBA',f+'_'+n); L.new(dn.outputs[0],[i for i in fo.inputs if i.name==f+'_'+n][0])
    for n in extra: fo.file_output_items.new('FLOAT',f+'_'+n); L.new(out[n],[i for i in fo.inputs if i.name==f+'_'+n][0])
    s.render.use_compositing=True; return ng
def sky_image(path,strength=1,rot=0,cam=1.):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); im=bpy.data.images.load(path); 
    for c in('Linear Rec.709','Linear','Non-Color'):
        try: im.colorspace_settings.name=c; break
        except Exception: pass
    e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=im; e.interpolation='Cubic'; b=t.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value=strength; t.links.new(e.outputs[0],b.inputs[0]); o=t.nodes.new('ShaderNodeOutputWorld'); lp=t.nodes.new('ShaderNodeLightPath'); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=strength; mr.inputs[4].default_value=strength*cam; t.links.new(lp.outputs['Is Camera Ray'],mr.inputs[0]); t.links.new(mr.outputs[0],b.inputs[1]); t.links.new(b.outputs[0],o.inputs[0]); return w,b
