# Causa Prima: coast plates and reference frames. Same camera, sun and materials as the page
import bpy,sys,os,json,math,time,numpy as np
from mathutils import Vector,Matrix
R=os.path.expanduser('~/claude-blend'); A=R+'/assets/re_causa/'; O=R+'/out/re_causa/'; os.makedirs(O,exist_ok=True)
sys.path.append(R+'/assets'); import cgpu
CFG=globals().get('CFG',{}); MODE=CFG.get('mode','hero'); Q=CFG.get('q',.25); SPP=CFG.get('spp',64); NAME=CFG.get('name',MODE); T0=time.time()
rng=np.random.default_rng(5)
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene; cgpu.enable(SPP); sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.01
sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=4; sc.cycles.glossy_bounces=2; sc.cycles.transmission_bounces=4; sc.cycles.transparent_max_bounces=8; sc.cycles.sample_clamp_indirect=6
sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.render.film_transparent=True
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
# weather: sun (page space x right, y up, z to the viewer), colours are the ones of the page
W={'hero':dict(sun=(-.72,.42,.55),sc=('#ffe3bd',4.4),up=('#8fb4e6',1.),hor=('#f3e6d6',1.02),gnd=('#a9b7b8',.62)),
   'final':dict(sun=(-.95,.17,.26),sc=('#ffb56f',5.0),up=('#8f9fd0',.70),hor=('#ffc997',.98),gnd=('#a98b80',.46))}[CFG.get('sky',MODE if MODE in('hero','final') else 'hero')]
W.update(CFG.get('w',{}))
s=Vector(W['sun']).normalized(); sd=Vector((s.x,-s.z,s.y))
L=bpy.data.lights.new('sun','SUN'); L.angle=math.radians(1.1); L.energy=W['sc'][1]; L.color=lin(W['sc'][0]); lo=bpy.data.objects.new('sun',L); sc.collection.objects.link(lo); lo.rotation_euler=sd.to_track_quat('Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; nt.nodes.clear(); N=nt.nodes.new; K=nt.links.new
tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'],sp.inputs[0]); rp=N('ShaderNodeValToRGB'); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; mr.inputs[2].default_value=1; K(sp.outputs[2],mr.inputs[0]); K(mr.outputs[0],rp.inputs[0])
sf=lambda k:[c*W[k][1] for c in lin(W[k][0])]+[1]
e=rp.color_ramp.elements; e[0].position=0; e[0].color=sf('gnd'); e[1].position=1; e[1].color=sf('up'); a=e.new(.49); a.color=sf('gnd'); b=e.new(.52); b.color=sf('hor'); c_=e.new(.74); c_.color=[.5*x+.5*y for x,y in zip(sf('hor'),sf('up'))]
bg=N('ShaderNodeBackground'); ow=N('ShaderNodeOutputWorld'); K(rp.outputs[0],bg.inputs[0]); K(bg.outputs[0],ow.inputs[0])
# camera: 1 design px = 1 cm at y=0, eye 2.4 m, 20 m away, horizon fixed by shift
PW,RT,RB=CFG.get('frame',(2000,210,150)) # width, rows above and below the horizon, design px
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(0,-20,2.4); cam.rotation_euler=(math.pi/2,0,0); cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cd.lens=36*20/(PW*.01); cd.clip_end=6000; cd.shift_y=(RT-RB)/2/PW
sc.render.resolution_x=int(PW*2); sc.render.resolution_y=int((RT+RB)*2); sc.render.resolution_percentage=int(round(Q*100))
# meshes ------------------------------------------------------------------
MAN=json.load(open(A+'figs.json')); BIN=open(A+'figs.bin','rb').read(); ME={}
def mesh(k):
    if k in ME: return ME[k]
    m=MAN[k]; f=lambda a,t:np.frombuffer(BIN,t,m[a][1]//4,m[a][0]); v=f('v',np.float32).reshape(-1,3)*.01; at=f('a',np.float32).reshape(-1,3); i=f('i',np.uint32).astype(np.int32)
    me=bpy.data.meshes.new(k); me.vertices.add(len(v)); co=np.stack([v[:,0],-v[:,2],v[:,1]],1); me.vertices.foreach_set('co',co.ravel()); me.loops.add(len(i)); me.loops.foreach_set('vertex_index',i); n=len(i)//3; me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n,dtype=np.int32)*3); me.polygons.foreach_set('use_smooth',np.ones(n,bool)); me.update(calc_edges=True)
    q=me.attributes.new('aer','FLOAT_VECTOR','POINT'); q.data.foreach_set('vector',at.ravel()); ME[k]=me; return me
def put(k,x,y,z,mat,sc_=1.,rz=0.,name=None): # x right, y up, z to viewer, metres
    o=bpy.data.objects.new(name or k,mesh(k)); sc.collection.objects.link(o); o.location=(x,-z,y); o.scale=(sc_,)*3; o.rotation_euler=(0,0,rz); o.data=o.data.copy() if False else o.data
    if not o.data.materials: o.data.materials.append(mat)
    return o
IM={}
def img(k,data=False):
    if k not in IM: IM[k]=bpy.data.images.load(A+k); IM[k].colorspace_settings.name='Non-Color' if data else 'sRGB'
    return IM[k]
class Mt: # small helper around node trees
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=None,c=None):
        x=s.n('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
        for i,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            elif isinstance(v,(list,tuple)): x.inputs[i].default_value=list(v)[:3]+[1]
            else: s.l(v,x.inputs[i])
        return x.outputs[2]
    def noise(s,vec,sc_,det=6,rough=.6,dist=0.): x=s.n('ShaderNodeTexNoise'); s.l(vec,x.inputs['Vector']); x.inputs['Scale'].default_value=sc_; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def ramp(s,f,a,b,c0=0.,c1=1.): x=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.l(f,x.inputs[0]); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=c0; x.inputs[4].default_value=c1; return x.outputs[0]
def stone(name,tile=4.,raw=True,lichen=0.,tint=(1,1,1),seed=0.):
    M=Mt(name); tcn=M.n('ShaderNodeTexCoord'); mp=M.n('ShaderNodeMapping'); M.l(tcn.outputs['Object'],mp.inputs[0]); mp.inputs[1].default_value=(seed,seed*1.7,seed*.6); mp.inputs[3].default_value=(1/tile,)*3
    def box(k,d=False): x=M.n('ShaderNodeTexImage',image=img(k,d),projection='BOX',projection_blend=.25); M.l(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    at=M.n('ShaderNodeAttribute',attribute_name='aer'); sx=M.n('ShaderNodeSeparateXYZ'); M.l(at.outputs['Vector'],sx.inputs[0]); rw=M.ramp(sx.outputs[2],.35,.65)
    c=box('lime_c.jpg'); nn=box('lime_n.jpg',True); rough=.82
    if raw=='only': c=box('rock_c.jpg')
    elif raw: c=M.mix(rw,c,box('rock_c.jpg')); nn=M.mix(rw,nn,box('rock_n.jpg',True))
    c=M.mix(1.,c,list(tint),'MULTIPLY')
    if lichen: 
        ob=tcn.outputs['Object']; m2=M.n('ShaderNodeMapping'); M.l(ob,m2.inputs[0]); m2.inputs[3].default_value=(1.5,1.5,.30); st=M.noise(m2.outputs[0],1.3,8,.66,.4); szz=M.n('ShaderNodeSeparateXYZ'); gm=M.n('ShaderNodeNewGeometry'); M.l(gm.outputs['Position'],szz.inputs[0]); hh=M.ramp(szz.outputs[2],1.6,6.2,-.12,.10); f=M.ramp(M.math('ADD',st,hh),.47,.66); c=M.mix(M.math('MULTIPLY',f,lichen),c,lin('#4a463b'))
    p=M.n('ShaderNodeBsdfPrincipled'); M.l(c,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.35
    # the height behind the normal map is not needed: bump from colour plus broad chisel dents
    v=M.n('ShaderNodeTexVoronoi',feature='SMOOTH_F1'); M.l(tcn.outputs['Object'],v.inputs['Vector']); v.inputs['Scale'].default_value=7.5; v.inputs['Smoothness'].default_value=.35
    b1=M.n('ShaderNodeBump'); b1.inputs['Strength'].default_value=CFG.get('chisel',.5) if lichen else 0.; b1.inputs['Distance'].default_value=.05; M.l(v.outputs[0],b1.inputs['Height'])
    b2=M.n('ShaderNodeBump'); b2.inputs['Strength'].default_value=.6; b2.inputs['Distance'].default_value=.012; bw=M.n('ShaderNodeRGBToBW'); M.l(c,bw.inputs[0]); M.l(bw.outputs[0],b2.inputs['Height']); M.l(b1.outputs[0],b2.inputs['Normal']); M.l(b2.outputs[0],p.inputs['Normal']); M.l(p.outputs[0],M.o.inputs[0])
    if raw=='only': gg=M.n('ShaderNodeNewGeometry'); zz=M.n('ShaderNodeSeparateXYZ'); M.l(gg.outputs['Position'],zz.inputs[0]); M.l(M.ramp(zz.outputs[2],-.05,.01),p.inputs['Alpha'])
    return M.m
exec(compile(open(A+'land.py').read(),'land','exec'))
def grab(path):
    # beauty and depth to 16 bit files the page builder can read
    import OpenImageIO as oiio
    sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if False else 'OPEN_EXR'
if __name__ or True:
    vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_mist=False
    sc.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='32'; sc.render.image_settings.exr_codec='ZIP'; sc.render.filepath=O+NAME+'.exr'
    print('scene ready %.1f'%(time.time()-T0),flush=True); bpy.ops.render.render(write_still=True); print('rendered %.1f'%(time.time()-T0),flush=True)
    try: import OpenImageIO as oiio
    except Exception as ex: oiio=None; print('no oiio')
    if oiio is None: raise SystemExit
    I=oiio.ImageInput.open(O+NAME+'.exr'); sp_=I.spec(); ch=list(sp_.channelnames); px=I.read_image(format='float'); print(ch,px.shape)
    ix=lambda s:[i for i,c in enumerate(ch) if c.endswith(s)]
    rgba=[ix('Combined.'+c)[0] for c in 'RGBA']; z=px[...,ix('Depth.V')[0] if ix('Depth.V') else ix('Depth.Z')[0]]; im=px[...,rgba]; np.savez_compressed(O+NAME+'.npz',rgba=im.astype(np.float16),z=np.minimum(z,60000).astype(np.float16)); print('saved',im.shape,float(im[...,:3].max()),'%.1f'%(time.time()-T0))
