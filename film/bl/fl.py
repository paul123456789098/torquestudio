# the film: one light, one camera, cast concrete. runs in Blender on the Mac (Metal) and with the bpy wheel elsewhere
import bpy, os, sys, math, time, json, numpy as np
from mathutils import Vector, Matrix
MAC=sys.platform=='darwin'
ROOT=os.path.expanduser('~/claude-blend/assets/re_obragris/film3/') if MAC else '/home/claude/og/film/'
TEX=ROOT+('tex/' if MAC else 'tex/out/'); GEO=ROOT+'geo/'; SCAN=ROOT+'scans/'
T0=time.time()
def log(*a): print('[%.1f]'%(time.time()-T0),*a,flush=True)
def setup(W,H,spp=96,thr=.02,bounces=8,dn=True):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles
    if MAC:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        c.device='GPU'
    else: c.device='CPU'; sc.render.threads_mode='AUTO'
    c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.adaptive_min_samples=16; c.use_denoising=dn; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    try: c.denoising_use_gpu=MAC
    except Exception: pass
    c.max_bounces=bounces; c.diffuse_bounces=min(bounces,6); c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=8; c.volume_bounces=0; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False; c.use_light_tree=True
    try: c.use_guiding=False
    except Exception: pass
    r=sc.render; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; r.use_persistent_data=True; r.film_transparent=False; r.filter_size=1.35; sc.view_settings.view_transform='Raw'; r.image_settings.color_management='FOLLOW_SCENE'
    return sc
_im={}
def img(fn,data=False,root=None):
    if MAC and fn.endswith('_h.png'): fn=fn[:-4]+'.exr'
    k=(fn,data)
    if k not in _im: i=bpy.data.images.load((root or TEX)+fn,check_existing=False); i.colorspace_settings.name='Non-Color' if data else 'sRGB'; _im[k]=i
    return _im[k]
class M:
    """thin helper around node trees"""
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,t,**k):
        n=s.t.nodes.new(t)
        for a,v in k.items(): setattr(n,a,v)
        return n
    def l(s,a,b): s.t.links.new(a,b)
    def v(s,sock,val):
        if hasattr(val,'links') or hasattr(val,'is_linked'): s.l(val,sock)
        else: sock.default_value=val
    def math(s,op,a,b=0.,c=None,clamp=False):
        n=s.n('ShaderNodeMath',operation=op,use_clamp=clamp); s.v(n.inputs[0],a); s.v(n.inputs[1],b)
        if c is not None: s.v(n.inputs[2],c)
        return n.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); s.v(n.inputs[0],f); s.v(n.inputs[6],a); s.v(n.inputs[7],b); return n.outputs[2]
    def uv(s,scale=(1,1),off=(0,0),rot=0.):
        a=s.n('ShaderNodeUVMap',uv_map='UV'); m=s.n('ShaderNodeMapping'); s.l(a.outputs[0],m.inputs[0]); m.inputs['Scale'].default_value=(scale[0],scale[1],1); m.inputs['Location'].default_value=(off[0],off[1],0); m.inputs['Rotation'].default_value=(0,0,rot); return m.outputs[0]
    def tex(s,i,vec,interp='Cubic',ext='REPEAT'): n=s.n('ShaderNodeTexImage',image=i,interpolation=interp,extension=ext); s.l(vec,n.inputs[0]); return n.outputs[0]
_mean={}
def aov(name,kind):
    v=bpy.context.view_layer
    if name not in [a.name for a in v.aovs]: a=v.aovs.add(); a.name=name; a.type=kind
def aout(m,name,src,kind='Value'):
    o=m.n('ShaderNodeOutputAOV')
    try: o.aov_name=name
    except Exception: o.name=name
    m.v([i for i in o.inputs if i.name==kind][0],src)
# version 3: the light alone. a wall in Blender is one calm colour; joints, tie holes and the breath of tone are laid on by the page at the sharpness of the screen
CLEAN={'lw': (0.6, 0.5922, 0.576), 'lw2': (0.6, 0.5922, 0.576), 'bw': (0.6, 0.5922, 0.576), 'sr': (0.6, 0.5922, 0.576), 'fin': (0.6, 0.5922, 0.576), 'ceil': (0.6, 0.5922, 0.576), 'reveal': (0.6, 0.5922, 0.576), 'cap': (0.6, 0.5922, 0.576), 'floor': (0.26, 0.2566, 0.2496), 'sl': (0.62, 0.6119, 0.5952), 'sf': (0.5, 0.4935, 0.48), 'sfw': (0.56, 0.5527, 0.5376), 'plate': (0.52, 0.5132, 0.4992), 'stand': (0.56, 0.5527, 0.5376), 'ledge': (0.42, 0.4145, 0.4032), 'drum': (0.64, 0.6317, 0.6144), 'fa': (0.62, 0.6119, 0.5952), 'fas': (0.62, 0.6119, 0.5952), 'bk': (0.66, 0.6514, 0.6336), 'cf': (0.44, 0.4343, 0.4224), 'rf': (0.56, 0.5527, 0.5376), 'rib': (0.66, 0.6514, 0.6336), 'ribd': (0.13, 0.1283, 0.1248), 'ribd2': (0.13, 0.1283, 0.1248), 'ceilw': (0.62, 0.6119, 0.5952)}
def concrete(name,sheet,W,H,off=(0,0),mirror=False,micro=1.,hscale=.024,ext='MIRROR',tint=(1,1,1),water=False,rscale=1.,rmin=0.):
    m=M(name); c=CLEAN[name]; aov('con','VALUE'); aout(m,'con',1.); s=m.n('ShaderNodeBsdfPrincipled'); s.inputs['Base Color'].default_value=(*c,1); s.inputs['Specular IOR Level'].default_value=.22; s.inputs['Roughness'].default_value=.62
    try: s.inputs['Diffuse Roughness'].default_value=.30
    except Exception: pass
    m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
def mirror(name,c,deep=1.):
    """dark stone under a finger of still water"""
    m=M(name); aov('con','VALUE'); aout(m,'con',1.); s=m.n('ShaderNodeBsdfDiffuse'); s.inputs[0].default_value=(*c,1); g=m.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.0; f=m.n('ShaderNodeFresnel'); f.inputs['IOR'].default_value=1.33; x=m.n('ShaderNodeMixShader'); m.l(f.outputs[0],x.inputs[0]); m.l(s.outputs[0],x.inputs[1]); m.l(g.outputs[0],x.inputs[2]); m.l(x.outputs[0],m.o.inputs['Surface']); return m.m
def flat(name,col,rough=.9,spec=.3):
    m=M(name); s=m.n('ShaderNodeBsdfPrincipled'); s.inputs['Base Color'].default_value=(*col,1); s.inputs['Roughness'].default_value=rough; s.inputs['Specular IOR Level'].default_value=spec; m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
def mesh(name,V,F,uv=None,smooth=False):
    me=bpy.data.meshes.new(name); V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); n,k=F.shape; me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(n*k); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n,dtype=np.int32)*k)
    me.polygons.foreach_set('use_smooth',np.full(n,smooth,bool)); me.update(calc_edges=True)
    if uv is not None: l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',np.asarray(uv,np.float32)[F.ravel()].ravel())
    me.validate(); return me
def obj(name,me,mat=None):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if mat is not None: me.materials.append(mat)
    return o
def load(fn,mats):
    d=np.load(GEO+fn); out={}
    for i,q in enumerate(d['names']):
        n,mt,sm,bv,hd=str(q).split('|'); me=mesh(n,d['V%d'%i],d['F%d'%i],d['U%d'%i],sm=='1'); o=obj(n,me,mats[mt]); out[n]=o
        if float(bv)>0 and MAC*0:
            b=o.modifiers.new('b','BEVEL'); b.width=float(bv); b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.6
        if 's' in hd: o.visible_shadow=False
        if 'c' in hd: o.visible_camera=False
    return out
def cam(pos,look,hfov=62.,roll=0.,shift=(0,0),dof=None,fstop=2.8):
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.sensor_fit='HORIZONTAL'; c.sensor_width=36.; c.lens=18/math.tan(math.radians(hfov)/2); c.clip_start=.05; c.clip_end=3000; c.shift_x,c.shift_y=shift
    d=(Vector(look)-Vector(pos)).normalized(); q=d.to_track_quat('-Z','Y'); o.matrix_world=Matrix.Translation(Vector(pos))@q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=fstop
    return o
def sundir(el,az):
    """unit vector to the sun; az 0 looks along +y, positive to the right"""
    e,a=math.radians(el),math.radians(az); return Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))
def sun(el,az,strength=10.,col=(1.,.86,.68),angle=.00918):
    l=bpy.data.lights.new('sun','SUN'); l.energy=strength; l.color=col; l.angle=angle; o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=sundir(el,az).to_track_quat('Z','Y').to_euler(); return o
def sky(el,az,strength=.1,kind='MULTIPLE_SCATTERING',dust=1.,air=1.,ozone=1.,sat=1.):
    w=bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); s=t.nodes.new('ShaderNodeTexSky')
    try: s.sky_type=kind
    except Exception as e: log(e); s.sky_type='NISHITA'
    s.sun_disc=False; s.sun_elevation=math.radians(el); s.sun_rotation=math.radians(az); s.air_density=air
    for k in ('dust_density','aerosol_density'):
        if hasattr(s,k): setattr(s,k,dust)
    s.ozone_density=ozone; tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); mx=t.nodes.new('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.inputs[1].default_value=.022; cx=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); t.links.new(sx.outputs[2],mx.inputs[0]); t.links.new(sx.outputs[0],cx.inputs[0]); t.links.new(sx.outputs[1],cx.inputs[1]); t.links.new(mx.outputs[0],cx.inputs[2]); t.links.new(cx.outputs[0],s.inputs[0]); h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; t.links.new(s.outputs[0],h.inputs['Color']); t.links.new(h.outputs[0],b.inputs[0]); b.inputs[1].default_value=strength; t.links.new(b.outputs[0],o.inputs[0]); return b
def passes(*names):
    v=bpy.context.view_layer
    for n in names: setattr(v,'use_pass_'+n,True)
def render(path,half=True):
    sc=bpy.context.scene; s=sc.render.image_settings
    try: s.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    s.file_format='OPEN_EXR_MULTILAYER'; s.color_depth='16' if half else '32'; s.exr_codec='DWAA' if MAC or os.environ.get('DWA') else 'ZIP'; s.quality=76; sc.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); log('render',os.path.basename(path),'%.1f s'%(time.time()-t)); return time.time()-t
