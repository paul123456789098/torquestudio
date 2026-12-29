# film kit: real-life surfaces. Everything has wear, grease, dust and an uneven gloss. 1 BU = 100 mm.
import bpy, os, sys, math
MAC=os.path.isdir(os.path.expanduser('~/claude-blend')); HERE=os.path.expanduser('~/claude-blend/assets/re_sonde/film') if MAC else '/home/claude/work/film'; BL=HERE if MAC else '/home/claude/work/bl'
for p in (HERE,BL):
    if p not in sys.path: sys.path.insert(0,p)
import lib; from lib import *
D=bpy.data
class N:
    """short hand for node trees"""
    def __init__(s,nt): s.nt=nt
    def __call__(s,t,ins=None,out=0,**kw):
        n=s.nt.nodes.new(t)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (ins or {}).items(): s.put(n,k,v)
        n['o']=out; return n
    def put(s,n,k,v):
        i=n.inputs[k]
        if isinstance(v,bpy.types.Node): s.nt.links.new(v.outputs[v.get('o',0)],i)
        elif isinstance(v,tuple) and len(v)==2 and isinstance(v[0],bpy.types.Node): s.nt.links.new(v[0].outputs[v[1]],i)
        else: i.default_value=v
    def m(s,op,a,b=0.0,c=None,clamp=False):
        n=s.nt.nodes.new('ShaderNodeMath'); n.operation=op; n.use_clamp=clamp; s.put(n,0,a); s.put(n,1,b); n['o']=0
        if c is not None: s.put(n,2,c)
        return n
    def mix(s,f,a,b,mode='MIX'):
        n=s.nt.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=mode; s.put(n,0,f); 
        for i,v in((6,a),(7,b)):
            if isinstance(v,tuple) and len(v)==3 and not isinstance(v[0],bpy.types.Node): v=(*v,1)
            s.put(n,i,v)
        n['o']=2; return n
    def ramp(s,f,a,b,c=0.,d=1.): 
        n=s.nt.nodes.new('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; s.put(n,'Value',f); n.inputs['From Min'].default_value=a; n.inputs['From Max'].default_value=b; n.inputs['To Min'].default_value=c; n.inputs['To Max'].default_value=d; n['o']=0; return n
G_BORDER=None
IM={}
_reset=lib.reset
def reset(): _reset(); IM.clear()
def img(n,ns='Non-Color'):
    if n not in IM: i=D.images.load(f'{HERE}/tex/{n}.png'); i.colorspace_settings.name=ns; IM[n]=i
    return IM[n]
def new(name):
    m=D.materials.get(name) or D.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=N(nt); o=g('ShaderNodeOutputMaterial'); MATS[name]=m; return m,g,o
def coords(g,tile,rnd=True):
    c=g('ShaderNodeTexCoord',out=3); v=c
    if rnd:
        r=g('ShaderNodeObjectInfo',out=5); k=g.m('MULTIPLY',r,37.0); q=g('ShaderNodeCombineXYZ',{0:k,1:g.m('MULTIPLY',k,1.7),2:g.m('MULTIPLY',k,.6)}); v=g('ShaderNodeVectorMath',{0:c,1:q},operation='ADD')
    return v
def tex(g,n,v,tile,rot=0.,ns='Non-Color'):
    mp=g('ShaderNodeMapping',{'Vector':v,'Scale':(100/tile,)*3,'Rotation':(rot,rot*.7,rot*1.3)}); return g('ShaderNodeTexImage',{'Vector':mp},image=img(n,ns),projection='BOX',projection_blend=.18)
def surf(name,col,rough,metal=0,smudge=.10,scr=.0,dust=.0,finger=.0,tile=320,orange=.0,coat=0.,var=.10,aniso=0.,dcol=(.36,.34,.31),spec=.5,edge=0.,ecol=None):
    """paint, metal or plastic that has been used. orange: orange-peel relief; edge: bright worn edges"""
    m,g,o=new(name); v=coords(g,tile); s=tex(g,'smudge',v,tile*1.9); sv=g.m('SUBTRACT',s,.5); r=g.m('ADD',rough,g.m('MULTIPLY',sv,smudge*4))
    c=g.mix(1.,col,g('ShaderNodeCombineColor',{0:g.m('ADD',1.,g.m('MULTIPLY',sv,var*4)),1:g.m('ADD',1.,g.m('MULTIPLY',sv,var*4)),2:g.m('ADD',1.,g.m('MULTIPLY',sv,var*3.6))}),'MULTIPLY'); h=None
    if finger: f=tex(g,'finger',v,tile*.72,.4); r=g.m('ADD',r,g.m('MULTIPLY',f,finger))
    if scr:
        q=tex(g,'scratch',v,tile*.8,.9); r=g.m('ADD',r,g.m('MULTIPLY',q,.22*scr)); h=g.m('MULTIPLY',q,-1.0*scr)
        if not metal: c=g.mix(g.m('MULTIPLY',q,.35*scr),c,tuple(min(1,x*2.2+.05) for x in col))
    if edge:
        bv=g('ShaderNodeBevel',{'Radius':.016},samples=3); ge=g('ShaderNodeNewGeometry',out=1); d=g('ShaderNodeVectorMath',{0:bv,1:ge},operation='DOT_PRODUCT',out=1); w=g.ramp(g.m('SUBTRACT',1.,d),.03,.30); w=g.m('MULTIPLY',w,g.ramp(s,.42,.62)); c=g.mix(g.m('MULTIPLY',w,edge),c,ecol or tuple(min(1,x*1.9+.10) for x in col)); r=g.m('SUBTRACT',r,g.m('MULTIPLY',w,.12*edge))
    if dust:
        t=tex(g,'dust',v,tile*1.1,.2); ge=g('ShaderNodeNewGeometry',out=1); up=g('ShaderNodeSeparateXYZ',{0:ge},out=2); k=g.m('MULTIPLY',g.m('MULTIPLY',t,dust),g.m('ADD',.30,g.m('MULTIPLY',g.m('MAXIMUM',up,0.),1.2)),clamp=True); c=g.mix(k,c,dcol); r=g.m('ADD',r,g.m('MULTIPLY',k,.35))
    p=g('ShaderNodeBsdfPrincipled',{'Base Color':c,'Metallic':metal,'Roughness':g.m('MINIMUM',g.m('MAXIMUM',r,.05),1.),'Coat Weight':coat,'Coat Roughness':.08,'Specular IOR Level':spec,'Anisotropic':aniso})
    if orange:
        nz=g('ShaderNodeTexNoise',{'Vector':v,'Scale':70.,'Detail':2.,'Roughness':.5}); k=g.m('MULTIPLY',nz,orange); h=k if h is None else g.m('ADD',h,k)
    if h is not None: b=g('ShaderNodeBump',{'Height':h,'Strength':.35,'Distance':.0035}); g.put(p,'Normal',b)
    g.put(o,'Surface',p); return m
def emit(name,col,k,back=(.01,.01,.01)):
    """a small light: seen by the lens and in reflections, too weak to light the room (keeps the picture clean)"""
    m,g,o=new(name); lp=g('ShaderNodeLightPath'); v=g.m('MAXIMUM',(lp,0),(lp,3)); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(*back,1),'Roughness':.35,'Emission Color':(*col,1),'Emission Strength':g.m('MULTIPLY',v,k)}); g.put(o,'Surface',p); m.cycles.emission_sampling='NONE'; return m
def cable(name,col,rough=.38):
    m,g,o=new(name); r=g('ShaderNodeObjectInfo',out=5); v=coords(g,300); s=tex(g,'smudge',v,260); d=tex(g,'dust',v,240,.3); c=g.mix(g.m('MULTIPLY',d,.30),g.mix(g.m('MULTIPLY',s,.35),tuple(x*.82 for x in col),col),(.35,.33,.30)); p=g('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':g.m('ADD',rough-.12,g.m('MULTIPLY',s,.3)),'Subsurface Weight':.05,'Subsurface Radius':(.02,.012,.008),'Subsurface Scale':.1}); g.put(o,'Surface',p); return m
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def coll(name,hide=True):
    c=D.collections.new(name)
    if not hide: bpy.context.scene.collection.children.link(c)
    return c
def move(objs,c):
    for o in objs:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
def inst(c,loc,rz=0,sc=1.,col=None):
    e=D.objects.new('i_'+c.name,None); e.instance_type='COLLECTION'; e.instance_collection=c; e.location=Vector(loc)*U; e.rotation_euler=(0,0,rz); e.scale=(sc,)*3; link(e,col); return e
def sun(d,energy,col,ang): s=D.lights.new('sun','SUN'); s.energy=energy; s.angle=ang; s.color=col; o=link(D.objects.new('sun',s)); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); return o
def area(loc,to,size,w,col,spread=math.pi,vis=False):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=size[0]*U; l.size_y=size[1]*U; l.energy=w; l.color=col; l.spread=spread; o=link(D.objects.new('a',l)); o.location=Vector(loc)*U; o.rotation_euler=(Vector(to)*U-o.location).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; return o
def point(loc,r,w,col): l=D.lights.new('p','POINT'); l.shadow_soft_size=r*U; l.energy=w; l.color=col; o=link(D.objects.new('p',l)); o.location=Vector(loc)*U; return o
def lens(loc,to,mm,f,focus=None,shift=(0,0),roll=0.,blades=9,ratio=1.):
    c=D.cameras.new('cam'); c.sensor_width=36; c.lens=mm; c.clip_start=.05; c.clip_end=3000; c.shift_x,c.shift_y=shift; o=link(D.objects.new('cam',c)); o.location=Vector(loc)*U; q=(Vector(to)*U-o.location).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@__import__('mathutils').Quaternion((0,0,1),roll); c.dof.use_dof=True; c.dof.focus_distance=((Vector(focus or to)*U-o.location)@(q@Vector((0,0,-1)))); c.dof.aperture_fstop=f/10; c.dof.aperture_blades=blades; c.dof.aperture_ratio=ratio; bpy.context.scene.camera=o; return o
def shoot(path,w,h,spp,exr=True,bounces=8,vol=1,thr=.012,time_limit=0,go=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; y=s.cycles; y.samples=spp; y.use_adaptive_sampling=True; y.adaptive_threshold=thr; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.denoising_input_passes='RGB_ALBEDO_NORMAL'; y.denoising_prefilter='ACCURATE'; y.max_bounces=bounces; y.diffuse_bounces=4; y.glossy_bounces=5; y.transmission_bounces=8; y.volume_bounces=vol; y.sample_clamp_indirect=6; y.sample_clamp_direct=0; y.caustics_reflective=False; y.caustics_refractive=False; y.blur_glossy=.6; y.use_light_tree=True; y.time_limit=time_limit
    if MAC:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        y.device='GPU'
        try: y.denoising_use_gpu=True
        except Exception: pass
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.use_persistent_data=True; s.view_settings.view_transform='Raw'; s.view_settings.look='None'
    if not go: return
    if G_BORDER: s.render.use_border=True; s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=G_BORDER
    f=s.render.image_settings
    if exr: f.file_format='OPEN_EXR'; f.color_depth='16'; f.exr_codec='DWAA'; f.color_mode='RGB'
    else: f.file_format='PNG'
    s.render.filepath=path; import time; t=time.time(); bpy.ops.render.render(write_still=True); print('SHOT',os.path.basename(path),w,h,spp,round(time.time()-t,1),'s',flush=True)
def slim(s):
    """a distance map needs no pictures and no second copy of the scene"""
    s.render.use_persistent_data=False; s.render.use_simplify=True; y=s.cycles
    for k,v in(('texture_limit_render','256'),('debug_use_compact_bvh',True),('debug_use_spatial_splits',False)):
        try: setattr(y,k,v)
        except Exception as e: print('slim',k,e)
def group(name,objs):
    if os.environ.get('ZONLY'): return
    vl=bpy.context.view_layer
    if name not in [l.name for l in vl.lightgroups]: vl.lightgroups.add(name=name)
    for o in objs: o.lightgroup=name
def expose(path,w,h,spp,dw=2880,bounces=8,thr=.01,depth=True,color=True,limit=0):
    """one film plate: noisy light of every group with clean guides, and a sharp distance map. No haze: the air is added live"""
    import time; s=bpy.context.scene; vl=bpy.context.view_layer; t=time.time(); shoot(None,w,h,spp,bounces=bounces,thr=thr,time_limit=limit,go=False); y=s.cycles; f=s.render.image_settings; cam=s.camera
    if color:
        y.use_denoising=False; vl.cycles.denoising_store_passes=True; f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='16'; f.exr_codec='DWAA'
        if os.environ.get('RAW'): s.render.use_compositing=False; f.exr_codec='ZIP'; y.seed=int(os.environ['RAW']); s.render.filepath=path+'_raw%s.exr'%os.environ['RAW']; bpy.ops.render.render(write_still=True)
        else: comp(path,[l.name for l in vl.lightgroups]); bpy.ops.render.render(write_still=False); s.render.use_compositing=False
        print('PLATE',os.path.basename(path),w,h,spp,round(time.time()-t,1),'s',flush=True)
    if depth and not(os.environ.get('RAW') and os.path.exists(path+'_z.exr')):
        t=time.time(); g=[l.name for l in vl.lightgroups]; k=(cam.data.dof.use_dof,s.render.film_transparent,y.pixel_filter_type,y.filter_width); cam.data.dof.use_dof=False; y.samples=1; y.time_limit=0; y.pixel_filter_type='BOX'; y.filter_width=.01; vl.cycles.denoising_store_passes=False; vl.use_pass_z=True; vl.use_pass_object_index=True; y.max_bounces=0; os.environ.get('ZONLY') and slim(s); s.render.resolution_x=dw; s.render.resolution_y=round(dw*h/w); f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='32'; f.exr_codec='ZIP'; (setattr(s.render,'use_compositing',False),setattr(s.render,'filepath',path+'_z.exr'),bpy.ops.render.render(write_still=True)) if os.environ.get('ZONLY') else (comp_z(path+'_z'),bpy.ops.render.render(write_still=False)); s.render.use_compositing=False; cam.data.dof.use_dof=k[0]; y.pixel_filter_type=k[2]; y.filter_width=k[3]; vl.use_pass_z=False; vl.use_pass_object_index=False
        print('DEPTH',round(time.time()-t,1),'s',flush=True)
    import json; M=cam.matrix_world; json.dump({'pos':list(cam.location),'mat':[list(r) for r in M],'lens':cam.data.lens,'sensor':cam.data.sensor_width,'shift':[cam.data.shift_x,cam.data.shift_y],'w':w,'h':h,'focus':cam.data.dof.focus_distance,'f':cam.data.dof.aperture_fstop},open(path+'.json','w'))

def comp(path,names):
    """clean every light layer right here and keep only the clean ones"""
    s=bpy.context.scene; s.render.use_compositing=True; ng=s.compositing_node_group
    if ng: D.node_groups.remove(ng)
    ng=D.node_groups.new('comp','CompositorNodeTree'); s.compositing_node_group=ng; rl=ng.nodes.new('CompositorNodeRLayers'); fo=ng.nodes.new('CompositorNodeOutputFile'); fo.directory=os.path.dirname(path)+'/'; fo.file_name=os.path.basename(path); f=fo.format; f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='16'; f.exr_codec='DWAA'
    try: s.render.compositor_device='GPU' if MAC else 'CPU'
    except Exception: pass
    for n in names:
        d=ng.nodes.new('CompositorNodeDenoise'); d.inputs['HDR'].default_value=True; d.inputs['Prefilter'].default_value='Accurate'; d.inputs['Quality'].default_value='High'; ng.links.new(rl.outputs['Combined_'+n],d.inputs['Image']); ng.links.new(rl.outputs['Denoising Albedo'],d.inputs['Albedo']); ng.links.new(rl.outputs['Denoising Normal'],d.inputs['Normal']); fo.file_output_items.new('RGBA',n); ng.links.new(d.outputs[0],fo.inputs[n])
    if s.render.film_transparent: fo.file_output_items.new('FLOAT','Alpha'); ng.links.new(rl.outputs['Alpha'],fo.inputs['Alpha'])

def comp_z(path):
    s=bpy.context.scene; s.render.use_compositing=True; ng=s.compositing_node_group
    if ng: D.node_groups.remove(ng)
    ng=D.node_groups.new('compz','CompositorNodeTree'); s.compositing_node_group=ng; rl=ng.nodes.new('CompositorNodeRLayers'); fo=ng.nodes.new('CompositorNodeOutputFile'); fo.directory=os.path.dirname(path)+'/'; fo.file_name=os.path.basename(path); f=fo.format; f.media_type='MULTI_LAYER_IMAGE'; f.color_depth='32'; f.exr_codec='ZIP'
    for n,o in(('Depth','Depth'),('Id','Object Index')): fo.file_output_items.new('FLOAT',n); ng.links.new(rl.outputs[o],fo.inputs[n])

def wood(name,a,b,rough=.42,grain=1.,axis='X',tile=600):
    """planks cut along the grain: rings pulled long, pores, hand polish"""
    m,g,o=new(name); c=g('ShaderNodeTexCoord',out=3); st={'X':(.10,1.,1.),'Y':(1.,.10,1.),'Z':(1.,1.,.10)}[axis]; mp=g('ShaderNodeMapping',{'Vector':c,'Scale':st}); n=g('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.6*grain,'Detail':4.,'Roughness':.55}); ri=g.m('MULTIPLY',(n,0),23.); fr=g.m('PINGPONG',ri,1.); r1=g.ramp(fr,.05,.95)
    st2=tuple(v*(1. if v==1. else .35) for v in st); p2=g('ShaderNodeTexNoise',{'Vector':g('ShaderNodeMapping',{'Vector':c,'Scale':st2}),'Scale':46.*grain,'Detail':3.,'Roughness':.65}); po=g.ramp((p2,0),.56,.70); fine=g('ShaderNodeTexNoise',{'Vector':g('ShaderNodeMapping',{'Vector':c,'Scale':st2}),'Scale':19.*grain,'Detail':5.,'Roughness':.6})
    s=tex(g,'smudge',c,tile*2); q=tex(g,'scratch',c,tile); col=g.mix(g.m('ADD',g.m('MULTIPLY',r1,.45),g.m('MULTIPLY',g.ramp((fine,0),.3,.7),.55)),a,b); col=g.mix(g.m('MULTIPLY',po,.55),col,tuple(x*.35 for x in a)); col=g.mix(g.m('MULTIPLY',g.ramp(s,.35,.7),.25),col,tuple(x*.6 for x in b))
    h=g.m('SUBTRACT',g.m('MULTIPLY',(fine,0),.35),g.m('ADD',g.m('MULTIPLY',po,.8),g.m('MULTIPLY',q,.5))); bm=g('ShaderNodeBump',{'Height':h,'Strength':.30,'Distance':.006}); p=g('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':g.m('ADD',rough,g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',s,.5),.4),g.m('MULTIPLY',po,.2))),'Normal':bm,'Specular IOR Level':.45,'Coat Weight':.12,'Coat Roughness':.25}); g.put(o,'Surface',p); return m
def picture(name,file,k=1.,rough=.06,base=(.004,.004,.005)):
    """a lit screen under glass, UV mapped"""
    m,g,o=new(name); i=D.images.load(f'{HERE}/tex/{file}'); u=g('ShaderNodeTexCoord',out=2); t=g('ShaderNodeTexImage',{'Vector':u},image=i,extension='CLIP'); c=g('ShaderNodeTexCoord',out=3); f=tex(g,'finger',c,170); s=tex(g,'smudge',c,300); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(*base,1),'Roughness':g.m('ADD',rough,g.m('ADD',g.m('MULTIPLY',f,.35),g.m('MULTIPLY',g.m('ABSOLUTE',g.m('SUBTRACT',s,.5)),.12))),'Emission Color':t,'Emission Strength':k,'Specular IOR Level':.6}); g.put(o,'Surface',p); m.cycles.emission_sampling='NONE'; return m
def card(w,h,mt,at=(0,0,0),name='card'):
    """flat rectangle with 0..1 UV, facing up"""
    me=D.meshes.new(name); me.from_pydata([(-w/2*U,-h/2*U,0),(w/2*U,-h/2*U,0),(w/2*U,h/2*U,0),(-w/2*U,h/2*U,0)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    me.materials.append(MATS[mt]); o=link(D.objects.new(name,me)); o.location=Vector(at)*U; return o

def rcard(w,h,r,mt,name='card',n=12):
    """a lit screen with round corners, 0..1 UV over its box, facing up"""
    P=[(cx+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for cx,cy,a0 in((w/2-r,h/2-r,0),(r-w/2,h/2-r,90),(r-w/2,r-h/2,180),(w/2-r,r-h/2,270)) for i in range(n+1)]
    me=D.meshes.new(name); me.from_pydata([(x*U,y*U,0) for x,y in P],[],[tuple(range(len(P)))]); u=me.uv_layers.new()
    for l,(x,y) in zip(u.data,P): l.uv=(x/w+.5,y/h+.5)
    me.materials.append(MATS[mt]); return link(D.objects.new(name,me))

def clip(path,frames,pose,border,w,h,spp,obs=(),dt=1.,shutter=.6,thr=.02,t_end=0,bounces=6):
    """a run of frames, only the window where something moves. pose(t): puts everything at time t. Real motion blur"""
    import time; s=bpy.context.scene; r=s.render; shoot(None,w,h,spp,bounces=bounces,thr=thr,go=False); f=r.image_settings; f.media_type='IMAGE'; f.file_format='OPEN_EXR'; f.color_depth='16'; f.exr_codec='DWAA'; f.color_mode='RGB'; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=border; r.use_motion_blur=shutter>0; r.motion_blur_shutter=shutter; done=0
    for k,t in enumerate(frames):
        p=f'{path}_{k:03d}.exr'
        if os.path.exists(p): continue
        if t_end and time.time()>t_end-35: print('CLIP paused at',k,flush=True); return False
        for i,q in((9,t-dt),(10,t),(11,t+dt)):
            pose(q)
            for o in obs: o.rotation_mode='QUATERNION'; o.keyframe_insert('location',frame=i); o.keyframe_insert('rotation_quaternion',frame=i)
        for o in obs:
            for fc in fcurves(o):
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        s.frame_set(10); a=time.time(); r.filepath=p; bpy.ops.render.render(write_still=True); print('CLIP',os.path.basename(p),round(time.time()-a,1),'s',flush=True)
    return True
def fcurves(o):
    a=o.animation_data.action
    try: return list(a.fcurves)
    except AttributeError:
        out=[]
        for l in a.layers:
            for st in l.strips:
                for cb in st.channelbags: out+=list(cb.fcurves)
        return out

def clear(name,rough=.02,tint=(.96,.97,.97),pass_=.90):
    """thin real glass: lets light and shadows through"""
    m,g,o=new(name); lp=g('ShaderNodeLightPath'); c=g('ShaderNodeTexCoord',out=3); f=tex(g,'finger',c,190); s=tex(g,'smudge',c,260); r=g.m('ADD',rough,g.m('ADD',g.m('MULTIPLY',f,.25),g.m('MULTIPLY',g.m('ABSOLUTE',g.m('SUBTRACT',s,.5)),.06))); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(*tint,1),'Roughness':r,'Transmission Weight':1.,'IOR':1.48}); t=g('ShaderNodeBsdfTransparent',{0:(tint[0]*pass_,tint[1]*pass_,tint[2]*pass_,1)}); g.put(o,'Surface',g('ShaderNodeMixShader',{0:g.m('MAXIMUM',(lp,1),(lp,2)),1:p,2:t})); return m

def expose_crop(path,w,h,spp,border,**k):
    """same as expose, only a window of the frame"""
    r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=border; expose(path,w,h,spp,depth=False,**k); r.use_border=False; r.use_crop_to_border=False
