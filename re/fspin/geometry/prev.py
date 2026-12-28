import bpy,sys,math,numpy as np,time
from mathutils import Vector
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.02,.022,1); return sc
def mat(name,col=(.8,.8,.8),metal=0,rough=.4,coat=0,emit=0,aniso=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Anisotropic'].default_value=aniso
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    return m
def mesh(name,v,f,n=None,m=None,scale=.001):
    me=bpy.data.meshes.new(name); v=np.asarray(v,np.float32)*scale; f=np.asarray(f,np.int32); k=f.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32)); me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if n is not None: me.normals_split_custom_set_from_vertices([tuple(x) for x in np.asarray(n,float)])
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o
def npz(path,m,name=None):
    d=np.load(path); return mesh(name or path,d['v'],d['f'],d['n'],m)
def area(loc,size,e,col=(1,1,1),tgt=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=e; l.color=col
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,tgt,lens=70):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def render(path,w=720,h=720,spp=24,exp=0):
    sc=bpy.context.scene; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.cycles.samples=spp; sc.view_settings.exposure=exp; sc.render.filepath=path; sc.render.image_settings.file_format='PNG'
    t=time.time(); bpy.ops.render.render(write_still=True); print('render',path,round(time.time()-t,1),flush=True)
def studio():
    area((1.6,-.6,1.4),(1.6,.5),60); area((1.2,1.5,.2),(.3,1.8),45); area((-.4,-1.2,1.2),(.4,1.6),35,(1,.25,.2)); area((2.2,.2,-1.2),(1.6,.4),10)
