# shared helpers for the Undergrove renders and bakes (Blender 5.x, works headless on the Mac and in the container)
import bpy, math, os, sys, random, time
import numpy as np
from mathutils import Vector, Matrix, noise
MAC = sys.platform=='darwin'
HOME = os.path.expanduser('~/claude-blend') if MAC else '/home/claude/work/mac'
A = HOME+'/assets/re_undergrove'; O = HOME+'/out/re_undergrove'
os.makedirs(A,exist_ok=True); os.makedirs(O,exist_ok=True)
T0=time.time()
def log(*a): print('[%.1fs]'%(time.time()-T0),*a,flush=True)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'
    if MAC:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    else: sc.cycles.device='CPU'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1); w.node_tree.nodes['Background'].inputs[1].default_value=0
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'
    return sc
def raw(sc): sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.view_settings.gamma=1
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mesh_obj(name,co,faces,smooth=True,mat=None,uv=None):
    """co (n,3), faces (m,3|4) numpy; uv per-vertex (n,2)"""
    me=bpy.data.meshes.new(name); co=np.asarray(co,np.float32); f=np.asarray(faces,np.int32); k=f.shape[1]
    me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel())
    me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32))
    if uv is not None:
        l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.asarray(uv,np.float32)[f.ravel()].ravel())
    me.update(calc_edges=True); me.validate()
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update()
    o=bpy.data.objects.new(name,me)
    if mat: me.materials.append(mat)
    return link(o)
def attr(o,name,data,typ='FLOAT',dom='POINT'):
    a=o.data.attributes.new(name,typ,dom); key={'FLOAT':'value','FLOAT_VECTOR':'vector','INT':'value','FLOAT_COLOR':'color'}[typ]
    a.data.foreach_set(key,np.asarray(data,np.int32 if typ=='INT' else np.float32).ravel()); return a
def grid(nu,nv,wrap_u=False):
    i=np.arange(nu if wrap_u else nu-1); j=np.arange(nv-1); I,J=np.meshgrid(i,j,indexing='ij'); I=I.ravel(); J=J.ravel(); I2=(I+1)%nu
    return np.stack([I*nv+J,I2*nv+J,I2*nv+J+1,I*nv+J+1],1)
# numpy value noise (tileable when period given)
class Noise:
    def __init__(s,seed=0,n=256): r=np.random.default_rng(seed); s.n=n; s.g=r.random((n,n,n) if n<=64 else (n,n)).astype(np.float32)
def fbm3(co,scale=1.0,oct=5,gain=.5,lac=2.0,seed=0,ridged=False):
    """vectorised 3-D gradient noise (Perlin) fbm; co (n,3)"""
    out=np.zeros(len(co),np.float32); amp=1; f=scale; tot=0
    for o in range(oct):
        n=_perlin(co*f+seed*17.13+o*31.7)
        if ridged: n=1-2*np.abs(n)
        out+=amp*n; tot+=amp; amp*=gain; f*=lac
    return out/tot
_P=np.random.default_rng(7).permutation(256); _P=np.concatenate([_P,_P,_P]).astype(np.int32)
_G=np.random.default_rng(9).normal(size=(256,3)); _G/=np.linalg.norm(_G,axis=1,keepdims=True); _G=_G.astype(np.float32)
def _perlin(p):
    p=np.asarray(p,np.float32); i=np.floor(p).astype(np.int32); f=p-i; i&=255; u=f*f*f*(f*(f*6-15)+10)
    def g(dx,dy,dz):
        h=_P[_P[_P[(i[:,0]+dx)&255]+((i[:,1]+dy)&255)]+((i[:,2]+dz)&255)]
        v=_G[h]; return v[:,0]*(f[:,0]-dx)+v[:,1]*(f[:,1]-dy)+v[:,2]*(f[:,2]-dz)
    l=lambda a,b,t:a+(b-a)*t
    x00=l(g(0,0,0),g(1,0,0),u[:,0]); x10=l(g(0,1,0),g(1,1,0),u[:,0]); x01=l(g(0,0,1),g(1,0,1),u[:,0]); x11=l(g(0,1,1),g(1,1,1),u[:,0])
    return l(l(x00,x10,u[:,1]),l(x01,x11,u[:,1]),u[:,2])*1.6
def ico(sub):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); v=np.array([x.co[:] for x in bm.verts],np.float32); f=np.array([[a.index for a in p.verts] for p in bm.faces],np.int32); bm.free(); return v,f
def principled(name,col=(.8,.8,.8),rough=.5,metal=0,**kw):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m
def cam_ortho(w,h,px,loc=(0,0,200),rot=(0,0,0)):
    sc=bpy.context.scene; c=bpy.data.cameras.new('cam'); c.type='ORTHO'; c.ortho_scale=max(w,h); c.clip_end=1000; o=link(bpy.data.objects.new('cam',c)); o.location=loc; o.rotation_euler=rot; sc.camera=o
    if w>=h: sc.render.resolution_x=px; sc.render.resolution_y=int(round(px*h/w))
    else: sc.render.resolution_y=px; sc.render.resolution_x=int(round(px*w/h))
    sc.render.resolution_percentage=100; return o
def cam(loc,target,fov,rx,ry):
    sc=bpy.context.scene; c=bpy.data.cameras.new('cam'); c.sensor_fit='VERTICAL'; c.angle=math.radians(fov); c.clip_start=.5; c.clip_end=5000
    o=link(bpy.data.objects.new('cam',c)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    sc.render.resolution_x=rx; sc.render.resolution_y=ry; sc.render.resolution_percentage=100; return o
def sun(dirv,strength=3,angle=2,col=(1,1,1)):
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.angle=math.radians(angle); l.color=col
    o=link(bpy.data.objects.new('sun',l)); o.rotation_euler=(-Vector(dirv)).to_track_quat('-Z','Y').to_euler(); return o
def area(loc,target,size,power,col=(1,1,1),shape='RECTANGLE'):
    l=bpy.data.lights.new('area','AREA'); l.shape=shape; l.size=size[0]; l.size_y=size[1]; l.energy=power; l.color=col
    o=link(bpy.data.objects.new('area',l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def render(path,spp=64,denoise=False,fmt='PNG',depth='8'):
    sc=bpy.context.scene; sc.cycles.samples=spp; sc.cycles.use_denoising=denoise; sc.cycles.use_adaptive_sampling=False
    s=sc.render.image_settings; s.file_format=fmt; s.color_depth=depth; s.color_mode='RGBA' if sc.render.film_transparent else 'RGB'
    if fmt=='OPEN_EXR': s.exr_codec='ZIP'
    sc.render.filepath=path; bpy.ops.render.render(write_still=True); log('render',path)
def pixels(path):
    im=bpy.data.images.load(path); a=np.empty(im.size[0]*im.size[1]*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],4)[::-1]; bpy.data.images.remove(im); return a
