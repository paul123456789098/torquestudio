# film look for re_spille: materials that hold a macro lens, camera with a real aperture, light groups in one render
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
FT=AS+'/film/tex'; FO=OUT+'/film'; os.makedirs(FO,exist_ok=True)
E=lambda k,d: type(d)(os.environ.get(k,d))
class NT:
    def __init__(s,name):
        s.m=D.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.N=s.t.nodes; s.b=s.N['Principled BSDF']; s.o=s.N['Material Output']
    def n(s,ty,inp=None,**kw):
        q=s.N.new('ShaderNode'+ty)
        for k,v in kw.items(): setattr(q,k,v)
        for k,v in (inp or {}).items(): s.i(q,k,v)
        return q
    def i(s,q,k,v):
        t=q.inputs[k]
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,t)
        elif isinstance(v,bpy.types.Node): s.t.links.new(v.outputs[0],t)
        elif isinstance(v,(tuple,list)) and t.type=='RGBA' and len(v)==3: t.default_value=(*v,1)
        else: t.default_value=v
    def p(s,**kw):
        for k,v in kw.items(): s.i(s.b,k.replace('_',' '),v)
        return s
    def M(s,op,a,b=0.,c=None,clamp=False):
        q=s.n('Math',operation=op,use_clamp=clamp); s.i(q,0,a); s.i(q,1,b)
        if c is not None: s.i(q,2,c)
        return q.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        q=s.n('Mix',data_type='RGBA',blend_type=mode); q.clamp_factor=True; s.i(q,0,f); s.i(q,6,a); s.i(q,7,b); return q.outputs[2]
    def img(s,f,vec=None,cs='sRGB',ext='REPEAT'):
        q=s.n('TexImage',interpolation='Cubic',extension=ext); q.image=D.images.load(f if '/' in f else FT+'/'+f,check_existing=True); q.image.colorspace_settings.name=cs
        if vec is not None: s.i(q,0,vec)
        return q
    def uv(s,name='UVMap'): return s.n('UVMap',uv_map=name).outputs[0]
    def obj(s): return s.n('TexCoord').outputs['Object']
    def map(s,vec,scale=(1,1,1),loc=(0,0,0),rot=(0,0,0)):
        return s.n('Mapping',{'Vector':vec,'Scale':scale,'Location':loc,'Rotation':rot}).outputs[0]
    def noise(s,vec,sc=1.,det=3.,ro=.5,dis=0.): return s.n('TexNoise',{'Vector':vec,'Scale':sc,'Detail':det,'Roughness':ro,'Distortion':dis}).outputs[0]
    def ramp(s,f,a,b,lo=0.,hi=1.): return s.n('MapRange',{'Value':f,'From Min':a,'From Max':b,'To Min':lo,'To Max':hi}).outputs[0]
    def bump(s,h,dist,st=1.,nrm=None):
        q=s.n('Bump',{'Height':h,'Distance':dist,'Strength':st})
        if nrm is not None: s.i(q,'Normal',nrm)
        return q.outputs[0]
    def sep(s,c): return s.n('SeparateColor',{0:c}).outputs
    def xyz(s,v): return s.n('SeparateXYZ',{0:v}).outputs
    def comb(s,x,y,z=0.): return s.n('CombineXYZ',{0:x,1:y,2:z}).outputs[0]
def m_teak(name='f_teak',dark=1.,sc=(1/58.,1/14.5)):
    t=NT(name); u=t.uv(); v=t.map(u,(sc[0],sc[1],1)); c=t.img(AS+'/film/tex/teak.png',v); w=t.noise(t.map(u,(.02,.22,1)),1.,3.); f=t.noise(t.map(u,(.35,22,1)),1.,2.)
    col=t.mix(t.ramp(w,.35,.7),(.80,.55,.38),(1.,.80,.58)); col=t.mix(1.,c.outputs[0],col,'MULTIPLY'); col=t.mix(1.,col,(1.25*dark,1.10*dark,.95*dark),'MULTIPLY')
    pore=t.ramp(t.noise(t.map(u,(.55,16,1)),1.,2.,.6),.60,.70); col=t.mix(pore,col,t.mix(1.,col,(.35,.28,.22),'MULTIPLY'))
    s=t.noise(u,.35,4.); n=t.bump(t.M('ADD',t.M('MULTIPLY',f,.35),t.M('MULTIPLY',pore,-.8)),.006); cn=t.bump(t.noise(u,.18,2.),.05,.5); cn=t.bump(t.noise(t.map(u,(.5,3,1)),1.,2.),.002,.7,cn)
    return t.p(Base_Color=col,Roughness=t.ramp(s,.3,.7,.36,.5),Normal=n,Coat_Weight=.75,Coat_Roughness=t.ramp(s,.3,.75,.05,.17),Coat_IOR=1.52,Coat_Normal=cn).m
def m_brushed(name='f_con',dirt='con_dirt.png',uvm=((1/74.,1/18.5,1),(.5,0,0)),base=(.80,.79,.775),rough=.23,an=.78):
    t=NT(name); u=t.uv(); d=t.sep(t.img(dirt,t.map(u,*uvm),'Non-Color').outputs[0]); br=t.noise(t.map(u,(.11,46,1)),1.,3.,.62); br2=t.noise(t.map(u,(.6,150,1)),1.,2.); big=t.noise(u,.12,3.)
    r=t.M('ADD',t.ramp(br,.3,.7,rough-.05,rough+.09),t.M('ADD',t.M('MULTIPLY',d[0],.15),t.M('MULTIPLY',big,.06))); h=t.M('ADD',t.M('ADD',br,t.M('MULTIPLY',br2,.5)),t.M('MULTIPLY',d[2],-.30))
    tg=t.n('Tangent',direction_type='UV_MAP',uv_map='UVMap').outputs[0]; col=t.mix(t.M('MULTIPLY',d[0],.10),base,(.55,.52,.47)); col=t.mix(t.M('MULTIPLY',d[1],.25),col,(.36,.33,.29))
    return t.p(Base_Color=col,Metallic=t.M('SUBTRACT',1.,t.M('MULTIPLY',d[1],.25)),Roughness=r,Anisotropic=an,Tangent=tg,Normal=t.bump(h,.0011,1.,t.bump(big,.08,.35))).m
def m_chrome(name='f_chr',rough=.045,base=(.88,.885,.90),wob=.012,sc=.35):
    t=NT(name); o=t.n('NewGeometry').outputs['Position']; a=t.noise(o,sc,2.); s=t.noise(o,1.1,4.,.65); f=t.noise(o,14.,2.); return t.p(Base_Color=t.mix(t.ramp(s,.55,.8,0,.5),base,(.62,.60,.57)),Metallic=1.,Roughness=t.M('ADD',t.ramp(s,.42,.78,rough,rough+.17),t.M('MULTIPLY',f,.02)),Normal=t.bump(a,wob*3,.6,t.bump(f,.0009,.6))).m
def m_plastic(name,col,rough=.35,coat=0.,bump=.002,spec=.5):
    t=NT(name); o=t.n('NewGeometry').outputs['Position']; n=t.noise(o,6.,4.); s=t.noise(o,.5,3.); return t.p(Base_Color=t.mix(t.ramp(s,.3,.8,0,.35),col,tuple(c*.7+.006 for c in col)),Roughness=t.ramp(s,.3,.7,rough-.06,rough+.1),Coat_Weight=coat,Coat_Roughness=.1,Normal=t.bump(n,bump),Specular_IOR_Level=spec).m
def m_cap(name,col,label,es,uvs=8.):
    """moulded translucent key: lamp behind it, black print on top, worn and greasy"""
    t=NT(name); o=t.obj(); x=t.xyz(o); uvw=t.comb(t.ramp(x[0],-uvs/2,uvs/2),t.ramp(x[2],-uvs/2,uvs/2)); lb=t.M('SUBTRACT',1.,t.img(label,uvw,'Non-Color','EXTEND').outputs[0]); top=t.M('LESS_THAN',x[1],-.86); lb=t.M('MULTIPLY',lb,top); wear=t.ramp(t.noise(o,3.2,5.,.7),.36,.5); lb=t.M('MULTIPLY',lb,t.M('ADD',.25,t.M('MULTIPLY',wear,.75)))
    r2=t.M('ADD',t.M('MULTIPLY',x[0],x[0]),t.M('MULTIPLY',x[2],x[2])); hot=t.M('DIVIDE',1.,t.M('POWER',t.M('ADD',1.,t.M('DIVIDE',r2,2.6)),1.5)); sw=t.noise(o,.9,3.); glow=t.M('MULTIPLY',t.M('ADD',.13,hot),t.ramp(sw,.2,.8,.86,1.12)); side=t.ramp(x[1],-1.0,.1,1.,.38); glow=t.M('MULTIPLY',glow,side)
    em=t.mix(1.,t.mix(t.M('MULTIPLY',hot,.55),col,tuple(min(1,c*.45+.62) for c in col)),(1,.90,.74),'MULTIPLY'); g=t.noise(o,1.3,4.,.6)
    return t.p(Base_Color=t.mix(lb,tuple(c*.55 for c in col),(.006,.006,.007)),Subsurface_Weight=.0,Roughness=t.ramp(g,.35,.75,.17,.42),Coat_Weight=.5,Coat_Roughness=.12,Normal=t.bump(t.noise(o,9.,3.),.0016,1.,t.bump(sw,.02,.5)),Emission_Color=t.mix(lb,em,(0,0,0)),Emission_Strength=t.M('MULTIPLY',glow,es)).m
def aim(o,tgt): o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler()
def camera(loc,tgt,lens,fst,focus,sensor=54.,blades=9,ratio=1.,rot=.3,roll=0.):
    c=D.cameras.new('cam'); c.sensor_width=sensor; c.lens=lens; c.clip_end=1e5; c.clip_start=.05; o=link(D.objects.new('cam',c)); o.location=loc; aim(o,tgt)
    if roll: o.rotation_euler.rotate_axis('Z',math.radians(roll))
    c.dof.use_dof=fst>0; d=c.dof
    if fst>0:
        v=(o.matrix_world if False else Matrix.Translation(loc)@o.rotation_euler.to_matrix().to_4x4()).inverted()@Vector(focus) if not isinstance(focus,(int,float)) else Vector((0,0,-focus)); d.focus_distance=-v.z; d.aperture_fstop=fst/100.   # one unit is a centimetre, Blender counts the lens against metres
        d.aperture_blades=blades; d.aperture_ratio=ratio; d.aperture_rotation=rot
    C.scene.camera=o; return o
def lamp(name,loc,col,p,r=1.,grp=None,kind='POINT',size=None,tgt=None,vis=False,spread=None):
    l=D.lights.new(name,kind); l.color=col; l.energy=p
    if kind=='AREA': l.shape='RECTANGLE'; l.size=size[0]; l.size_y=size[1]; l.spread=math.radians(spread or 180)
    else: l.shadow_soft_size=r
    o=link(D.objects.new(name,l)); o.location=loc; o.visible_camera=vis; o.visible_transmission=vis; o.visible_glossy=vis if kind!='AREA' else True
    if tgt is not None: aim(o,tgt)
    if grp: o.lightgroup=grp
    return o
def quality(spp,w,h,pct=100,clampi=8.,bounces=(8,3,6,8,24)):
    sc=gpu(spp,True); c=sc.cycles; c.use_adaptive_sampling=True; c.adaptive_threshold=E('SP_AT',.012); c.sample_clamp_indirect=clampi; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.4
    c.max_bounces,c.diffuse_bounces,c.glossy_bounces,c.transmission_bounces,c.transparent_max_bounces=bounces; c.use_light_tree=True
    try: c.denoiser='OPENIMAGEDENOISE'; c.denoising_use_gpu=True; c.denoising_prefilter='ACCURATE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_quality='HIGH'
    except Exception as e: print('dn',e)
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=pct; sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; return sc
def shoot(path,groups=None,exp=0.):
    """jpg for the eye, and with groups a multilayer exr: every light group denoised on its own, plus depth"""
    import time; t0=time.time(); sc=C.scene; sc.view_settings.exposure=exp; vl=C.view_layer; ZO=E('SP_Z',0)   # ZO: only the distances, for the parallax
    if ZO: groups=[]; sc.camera.data.dof.use_dof=False; vl.cycles.denoising_store_passes=False; sc.cycles.use_denoising=False
    if groups and E('SP_RAW',0):   # small machine: leave the denoising for later, one lamp at a time
        vl.use_pass_z=True; vl.cycles.denoising_store_passes=True; sc.cycles.use_denoising=False; r=sc.render; r.image_settings.media_type='MULTI_LAYER_IMAGE'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='ZIP'; r.filepath=path+'_raw.exr'; os.makedirs(os.path.dirname(path),exist_ok=True); bpy.ops.render.render(write_still=True); print('SHOT',os.path.basename(path),'raw',round(time.time()-t0,1),'s',flush=True); return
    if groups or ZO:
        vl.use_pass_z=True; vl.cycles.denoising_store_passes=not ZO; ng=D.node_groups.new('cmp','CompositorNodeTree'); sc.compositing_node_group=ng; sc.render.use_compositing=True; rl=ng.nodes.new('CompositorNodeRLayers'); fo=ng.nodes.new('CompositorNodeOutputFile'); fo.directory=os.path.dirname(path)+'/'; fo.file_name=os.path.basename(path); fo.format.media_type='MULTI_LAYER_IMAGE'; fo.format.color_depth='16'; fo.format.exr_codec='DWAA'
        for g in groups:
            dn=ng.nodes.new('CompositorNodeDenoise'); ng.links.new(rl.outputs['Combined_'+g],dn.inputs['Image']); ng.links.new(rl.outputs['Denoising Normal'],dn.inputs['Normal']); ng.links.new(rl.outputs['Denoising Albedo'],dn.inputs['Albedo']); fo.file_output_items.new('RGBA',g); ng.links.new(dn.outputs[0],fo.inputs[g])
        fo.file_output_items.new('FLOAT','depth'); ng.links.new(rl.outputs['Depth'],fo.inputs['depth'])
    sc.render.image_settings.media_type='IMAGE'
    if E('SP_EXR',0) and not groups and not ZO: sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_mode='RGBA' if sc.render.film_transparent else 'RGB'; sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='DWAA'; sc.render.filepath=path+'.exr'
    else: sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=93; sc.render.filepath=path+'.jpg'
    os.makedirs(os.path.dirname(path),exist_ok=True); bpy.ops.render.render(write_still=True); print('SHOT',os.path.basename(path),round(time.time()-t0,1),'s',flush=True)
