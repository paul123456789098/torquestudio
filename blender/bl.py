"""Blender side helpers: numpy mesh -> object with exact normals, materials, studio, render."""
import bpy, numpy as np, math, os, sys
from mathutils import Vector, Matrix

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o, col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def obj(name, geo, mat=None, parent=None):
    v,f,n = geo.get() if hasattr(geo,'get') else geo
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel())
    me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype=np.int32)*3)
    try: me.polygons.foreach_set('loop_total',np.full(len(f),3,np.int32))
    except Exception: pass
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update(calc_edges=True); me.validate()
    if len(me.loops)==len(f)*3: me.normals_split_custom_set(n.reshape(-1,3).astype(np.float32))
    else: print('WARN',name,'validate changed mesh',len(me.loops),len(f)*3)
    o=link(bpy.data.objects.new(name,me)); 
    if mat: me.materials.append(mat)
    if parent: o.parent=parent
    return o
def empty(name,loc=(0,0,0),parent=None):
    e=link(bpy.data.objects.new(name,None)); e.location=loc
    if parent: e.parent=parent
    return e

# ---------- materials ----------
def principled(name, base=(.8,.8,.8), metal=0., rough=.3, coat=0., coat_rough=.03, aniso=0., ior=1.5, trans=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*base,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=coat_rough; b.inputs['Anisotropic'].default_value=aniso
    b.inputs['IOR'].default_value=ior; b.inputs['Transmission Weight'].default_value=trans; return m
class NT:
    """tiny node-graph writer"""
    def __init__(s,m): s.t=m.node_tree; s.N=s.t.nodes; s.L=s.t.links; s.b=s.N.get('Principled BSDF'); s.out=s.N.get('Material Output')
    def n(s,typ,**k):
        x=s.N.new('ShaderNode'+typ)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def set(s,sock,v):
        if hasattr(v,'is_output'): s.L.new(v,sock)
        else: sock.default_value=v
    def math(s,op,a,b=None,c=None):
        x=s.n('Math',operation=op); s.set(x.inputs[0],a)
        if b is not None: s.set(x.inputs[1],b)
        if c is not None: s.set(x.inputs[2],c)
        return x.outputs[0]
    def pos(s):
        return s.n('TexCoord').outputs['Object']
    def xyz(s,v): x=s.n('SeparateXYZ'); s.L.new(v,x.inputs[0]); return x.outputs
    def comb(s,x,y,z):
        c=s.n('CombineXYZ'); s.set(c.inputs[0],x); s.set(c.inputs[1],y); s.set(c.inputs[2],z); return c.outputs[0]
    def noise(s,vec,scale,detail=4,rough=.5,dist=0):
        x=s.n('TexNoise'); s.L.new(vec,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def ramp(s,f,stops):
        r=s.n('ValToRGB'); s.L.new(f,r.inputs[0]); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1) if len(c)==3 else c
        return r.outputs[0]
    def bump(s,h,strength=.2,dist=.01,normal=None):
        x=s.n('Bump'); s.L.new(h,x.inputs['Height']); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist
        if normal is not None: s.L.new(normal,x.inputs['Normal'])
        return x.outputs[0]
    def mapr(s,v,a,b,c,d):
        x=s.n('MapRange'); s.set(x.inputs[0],v); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=c; x.inputs[4].default_value=d; return x.outputs[0]

# ---------- light, camera, render ----------
def emit(name,col=(1,1,1),k=1.):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); t.N.remove(t.b); e=t.n('Emission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; t.L.new(e.outputs[0],t.out.inputs[0]); return m
def card(name,loc,size,target=(0,0,0),col=(1,1,1),k=1.,cam=False):
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.name=name; o.scale=(size[0],size[1],1); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('Z','Y').to_euler(); o.data.materials.append(emit(name,col,k)); o.visible_camera=cam; return o
def camera(loc,target=(0,0,0),lens=85,sensor=36):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=sensor; c.clip_start=.01; o=link(bpy.data.objects.new('cam',c)); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def setup(w,h,spp=64,view='AgX',gpu=False,transparent=False):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.cycles.glossy_bounces=8
    sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.sample_clamp_indirect=6
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=transparent; sc.view_settings.view_transform=view; sc.view_settings.look='None'
    if gpu:
        sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu; cgpu.enable(spp)
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    return sc
def render(path): sc=bpy.context.scene; sc.render.filepath=path; bpy.ops.render.render(write_still=True)
