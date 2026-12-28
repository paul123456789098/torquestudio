# orthographic top-down capture of any geometry into albedo / normal / height / rough maps
import bpy, math, os, sys, time, numpy as np
from mathutils import Vector
H=os.path.expanduser('~/claude-blend'); A=H+'/assets/re_clover'; O=H+'/out/re_clover'; sys.path.append(H+'/assets')
def reset(res=2048,spp=48,w=2.0,h=None,z=5.):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; import cgpu; cgpu.enable(spp); h=h or w
    sc.render.resolution_x=res; sc.render.resolution_y=int(round(res*h/w)); sc.render.resolution_percentage=100; sc.cycles.use_denoising=False; sc.cycles.use_adaptive_sampling=False; sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=1; sc.view_settings.view_transform='Raw'; sc.render.film_transparent=True; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.cycles.filter_width=1.2
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h); c.clip_start=.01; c.clip_end=50; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,0,z); sc.camera=o; return sc
class NT:
    """tiny node builder"""
    def __init__(s,tree): s.t=tree; s.n=tree.nodes; s.l=tree.links
    def __call__(s,kind,inp=None,out=0,**kw):
        n=s.n.new(kind)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (inp or {}).items():
            sk=n.inputs[k]
            if isinstance(v,(bpy.types.NodeSocket,)): s.l.new(v,sk)
            else: sk.default_value=v
        return n if out is None else n.outputs[out]
    def math(s,op,a,b=0.,c=0.): return s('ShaderNodeMath',{0:a,1:b,2:c},operation=op)
    def vec(s,op,a,b=(0,0,0)):
        n=s('ShaderNodeVectorMath',{0:a,1:b},None,operation=op); return n.outputs[1] if op in('LENGTH','DOT_PRODUCT','DISTANCE') else n.outputs[0]
    def scale(s,v,f): 
        n=s('ShaderNodeVectorMath',{0:v},None,operation='SCALE'); sk=n.inputs['Scale']
        if isinstance(f,bpy.types.NodeSocket): s.l.new(f,sk)
        else: sk.default_value=f
        return n.outputs[0]
    def noise(s,v,scale,detail=6,rough=.55,lac=2.,dist=0.,typ='FBM'): return s('ShaderNodeTexNoise',{'Vector':v,'Scale':scale,'Detail':detail,'Roughness':rough,'Lacunarity':lac,'Distortion':dist},None,noise_type=typ,normalize=True).outputs[0]
    def vor(s,v,scale,feature='F1',out='Distance',rand=1.,smooth=None): 
        i={'Vector':v,'Scale':scale,'Randomness':rand}
        if smooth is not None: i['Smoothness']=smooth
        return s('ShaderNodeTexVoronoi',i,None,feature=feature).outputs[out]
    def map(s,v,a,b,c=0.,d=1.,interp='SMOOTHSTEP'): return s('ShaderNodeMapRange',{0:v,1:a,2:b,3:c,4:d},interpolation_type=interp)
    def ramp(s,v,stops,interp='LINEAR'):
        n=s('ShaderNodeValToRGB',{0:v},None); cr=n.color_ramp; cr.interpolation=interp
        while len(cr.elements)>1: cr.elements.remove(cr.elements[-1])
        cr.elements[0].position=stops[0][0]; cr.elements[0].color=(*stops[0][1],1)
        for p,c in stops[1:]: e=cr.elements.new(p); e.color=(*c,1)
        return n.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        n=s('ShaderNodeMix',None,None,data_type='RGBA',blend_type=mode); 
        for i,v in((0,f),(6,a),(7,b)):
            sk=n.inputs[i]
            if isinstance(v,bpy.types.NodeSocket): s.l.new(v,sk)
            else: sk.default_value=v if i==0 else (*v,1) if len(v)==3 else v
        return n.outputs[2]
def emis(name,fn):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); n=NT(t); c=fn(n); e=n('ShaderNodeEmission',{'Color':c,'Strength':1.}); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e,o.inputs[0]); return m
def geo_normal(n):  # world normal -> rgb
    g=n('ShaderNodeNewGeometry',None,None); return n.vec('ADD',n.scale(g.outputs['Normal'],.5),(.5,.5,.5))
def geo_height(n):
    g=n('ShaderNodeNewGeometry',None,None); x=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']},None); z=x.outputs[2]; return n('ShaderNodeCombineXYZ',{0:z,1:z,2:z})
def ao(n,dist=.12,samples=16): return n('ShaderNodeAmbientOcclusion',{'Distance':dist},None,samples=samples,only_local=False).outputs['AO']
def shoot(tag,setmat,spp=None):
    """setmat: callable assigning materials to objects ; returns float array (h,w,4), row 0 = top"""
    sc=bpy.context.scene
    if spp: sc.cycles.samples=spp
    setmat(); im=sc.render.image_settings
    try: im.media_type='IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='32'; im.exr_codec='ZIP'; p=f'{O}/{tag}.exr'; sc.render.filepath=p; t=time.time(); bpy.ops.render.render(write_still=True); i=bpy.data.images.load(p,check_existing=False); i.colorspace_settings.name='Non-Color'; a=np.empty(len(i.pixels),np.float32); i.pixels.foreach_get(a); a=a.reshape(i.size[1],i.size[0],4)[::-1]; bpy.data.images.remove(i); print('SHOT',tag,a.shape,round(time.time()-t,1),flush=True); return a
def save16(name,a): np.save(f'{O}/{name}.npy',a.astype(np.float16))
def gn(obj,build):
    """geometry nodes: build(n, geometry_socket, position_socket, normal_socket) -> offset vector socket"""
    t=bpy.data.node_groups.new('g','GeometryNodeTree'); t.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); t.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=NT(t); i=t.nodes.new('NodeGroupInput'); o=t.nodes.new('NodeGroupOutput'); pos=n('GeometryNodeInputPosition'); nor=n('GeometryNodeInputNormal'); off=build(n,pos,nor); s=t.nodes.new('GeometryNodeSetPosition'); t.links.new(i.outputs[0],s.inputs['Geometry']); t.links.new(off,s.inputs['Offset']); t.links.new(s.outputs[0],o.inputs[0]); m=obj.modifiers.new('gn','NODES'); m.node_group=t; return m
