import bpy, math, sys, os, time, numpy as np
from mathutils import Vector, Matrix
def reset(rx,ry,spp,gpu=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        c.device='GPU'
    c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=20; c.transmission_bounces=16; c.glossy_bounces=8; c.diffuse_bounces=4; c.volume_bounces=0; c.transparent_max_bounces=16; c.caustics_refractive=True; c.caustics_reflective=True; c.blur_glossy=0; c.sample_clamp_indirect=12; c.sample_clamp_direct=0
    sc.render.resolution_x=rx; sc.render.resolution_y=ry; sc.render.resolution_percentage=100; sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.render.film_transparent=False
    return sc
def mesh(name,v,f,n=None,smooth=True):
    me=bpy.data.meshes.new(name); nv=len(v); nf=len(f); k=f.shape[1]; me.vertices.add(nv); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(nf*k); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*k,k,dtype=np.int32)); me.update(calc_edges=True)
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(nf,dtype=bool))
    if n is not None: me.normals_split_custom_set_from_vertices(n.astype(np.float32))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def attr(o,name,a):
    me=o.data
    if a.ndim==1: t=me.attributes.new(name,'FLOAT','POINT'); t.data.foreach_set('value',a.astype(np.float32))
    else: t=me.attributes.new(name,'FLOAT_VECTOR','POINT'); t.data.foreach_set('vector',a.astype(np.float32).ravel())
class NT:
    def __init__(s,name,world=False):
        if world: s.m=bpy.data.worlds.new(name)
        else: s.m=bpy.data.materials.new(name)
        s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
    def __call__(s,ty,inp=None,**kw):
        n=s.t.nodes.new(ty)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (inp or {}).items():
            q=n.inputs[k]
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,q)
            else: q.default_value=v
        return n
    def m2(s,op,a,b=None,c=None,clamp=False):
        n=s.t.nodes.new('ShaderNodeMath'); n.operation=op; n.use_clamp=clamp
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,n.inputs[i])
            else: n.inputs[i].default_value=v
        return n.outputs[0]
    def mix(s,f,a,b,ty='RGBA',bl='MIX'):
        n=s.t.nodes.new('ShaderNodeMix'); n.data_type=ty; 
        if ty=='RGBA': n.blend_type=bl; ia,ib,o=6,7,2
        else: ia,ib,o=2,3,0
        for i,v in((0,f),(ia,a),(ib,b)):
            if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,n.inputs[i])
            else: n.inputs[i].default_value=v if not(ty=='RGBA' and i in(6,7) and len(v)==3) else(*v,1)
        return n.outputs[o]
    def ramp(s,f,stops,interp='LINEAR'):
        n=s.t.nodes.new('ShaderNodeValToRGB'); s.t.links.new(f,n.inputs[0]); e=n.color_ramp.elements; n.color_ramp.interpolation=interp
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(c,c,c,1) if not hasattr(c,'__len__') else(*c,1)
        return n.outputs[0]
def glass(sig=(.42,.145,.030),ior=1.5,name='glass',disp=.012):
    g=NT(name); out=g('ShaderNodeOutputMaterial'); 
    # three glasses, one for each colour, with their own index: the rainbow at the edges is real refraction
    sh=None
    for i,(c,d) in enumerate((((1,0,0,1),-disp),((0,1,0,1),0),((0,0,1,1),disp*1.25))):
        b=g('ShaderNodeBsdfGlass',{'Color':c,'Roughness':0.0,'IOR':ior+d}); sh=b.outputs[0] if sh is None else g('ShaderNodeAddShader',{0:sh,1:b.outputs[0]}).outputs[0]
    g.t.links.new(sh,out.inputs[0]); s=np.array(sig); mx=s.max(); v=g('ShaderNodeVolumeAbsorption',{'Color':(*(1-s/mx),1),'Density':float(mx)}); g.t.links.new(v.outputs[0],out.inputs[1]); return g.m
def sun(az,el,strength=4.2,col=(1,.93,.82),size=.53,caustic=True):
    """az: degrees from the view axis toward the right, light comes from the camera side; el: height above the horizon"""
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.angle=math.radians(size); l.color=col; o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); a,e=math.radians(az),math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); l.cycles.is_caustics_light=caustic; return o,d
def sky(d,strength=.12,rot=0,el=None):
    w=NT('sky',True); bpy.context.scene.world=w.m; out=w('ShaderNodeOutputWorld'); s=w('ShaderNodeTexSky'); s.sky_type='MULTIPLE_SCATTERING'; s.sun_disc=False; s.sun_elevation=math.asin(max(.05,d.z)); s.sun_rotation=math.atan2(d.x,d.y); s.altitude=100; b=w('ShaderNodeBackground',{'Color':s.outputs[0],'Strength':strength}); w.t.links.new(b.outputs[0],out.inputs[0]); return w
def camera(loc,look,mm=85,f=5.6,focus=None,sensor=36,roll=0,blades=9,up=None):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); o.location=loc; z_=(Vector(loc)-Vector(look)).normalized(); x_=Vector(up or (0,0,1)).cross(z_).normalized(); y_=z_.cross(x_); o.rotation_euler=(Matrix((x_,y_,z_)).transposed()@Matrix.Rotation(roll,3,'Z')).to_euler(); c.lens=mm; c.sensor_width=sensor; c.clip_start=.1; c.clip_end=5000; c.dof.use_dof=f is not None
    if f: c.dof.aperture_fstop=f/100; c.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length if not isinstance(focus,(int,float)) else focus; c.dof.aperture_blades=blades; c.dof.aperture_rotation=.3
    bpy.context.scene.camera=o; return o
def render(path,exr=False):
    sc=bpy.context.scene; sc.render.filepath=path; im=sc.render.image_settings
    if exr: im.file_format='OPEN_EXR'; im.color_depth='16'; im.exr_codec='DWAA'
    else: im.file_format='PNG'
    t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',path,round(time.time()-t,1),'s',flush=True)
def tgrid(q=1.):
    """rows follow the distance from the camera: fine near, coarse far"""
    n=int(1500*q); t=np.linspace(0,1,n); y=-34+4.*(np.exp(t*np.log(1+92/4.))-1)*1.0
    y=np.concatenate([np.linspace(-34,-14,int(420*q),endpoint=False),np.linspace(-14,12,int(980*q),endpoint=False),12+np.linspace(0,1,int(380*q))**1.6*48]); X0=np.linspace(-1,1,int(1700*q)); 
    X0=np.sign(X0)*np.abs(X0)**1.0; W=np.interp(y,[-34,-14,0,12,60],[14,19,24,32,62]); Y,U=np.meshgrid(y,X0,indexing='ij'); X=U*W[:,None]+np.interp(y,[-34,0,60],[0,2,4])[:,None]; return X.astype(np.float64),Y.astype(np.float64)
def terr(path):
    z=np.load(path); H=z['H']; X,Y=tgrid(float(z['q'])); n,m=X.shape; v=np.stack([X,Y,H],-1).reshape(-1,3).astype(np.float32); i=np.arange(n*m).reshape(n,m); return v,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4).astype(np.int32)
