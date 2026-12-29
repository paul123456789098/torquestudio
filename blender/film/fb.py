"""Film set: geometry loader, materials, lights, lens, output. Runs in Blender 5.2 (Mac, Metal) and in bpy (CPU look-dev). 1 unit = 20 mm."""
import bpy, numpy as np, math, os, sys, time
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else ''
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    return sc
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def empty(n,loc=(0,0,0),parent=None):
    e=link(bpy.data.objects.new(n,None)); e.location=loc
    if parent: e.parent=parent
    return e
def mesh(name,v,f,n=None,mat=None,parent=None,uv=None):
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,np.float32).ravel())
    me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index',np.asarray(f,np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(len(f),dtype=np.int32)*3); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update(calc_edges=True)
    if n is not None: me.normals_split_custom_set(np.asarray(n,np.float32).reshape(-1,3))
    if uv is not None: u=me.uv_layers.new(name='uv'); u.data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    o=link(bpy.data.objects.new(name,me))
    if mat: me.materials.append(mat)
    if parent: o.parent=parent
    return o
def load(path,mats,parent=None,only=None,prefix=''):
    """npz written by mk*.py -> objects; mats maps the finish name to a material"""
    z=np.load(path); O={}
    for k in dict.fromkeys(q.split('|')[0] for q in z.files):
        if only and not only(k): continue
        fin=k.split('.')[-1]; O[k]=mesh(prefix+k,z[k+'|v'],z[k+'|f'],z[k+'|n'],mats[fin],parent)
    return O
# ---------------------------------------------------------------- node writer
class NT:
    def __init__(s,m): s.t=m.node_tree; s.N=s.t.nodes; s.L=s.t.links; s.b=s.N.get('Principled BSDF'); s.out=s.N.get('Material Output')
    def n(s,typ,**k):
        x=s.N.new('ShaderNode'+typ)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def set(s,sock,v):
        if hasattr(v,'is_output'): s.L.new(v,sock)
        else: sock.default_value=v
    def m(s,op,a,b=None,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp); s.set(x.inputs[0],a)
        if b is not None: s.set(x.inputs[1],b)
        if c is not None: s.set(x.inputs[2],c)
        return x.outputs[0]
    def pos(s): return s.n('TexCoord').outputs['Object']
    def xyz(s,v): x=s.n('SeparateXYZ'); s.L.new(v,x.inputs[0]); return x.outputs[0],x.outputs[1],x.outputs[2]
    def comb(s,x,y,z):
        c=s.n('CombineXYZ'); s.set(c.inputs[0],x); s.set(c.inputs[1],y); s.set(c.inputs[2],z); return c.outputs[0]
    def noise(s,vec,scale=1.,detail=2.,rough=.5,dist=0.,dim='3D',w=0.):
        x=s.n('TexNoise',noise_dimensions=dim); 
        if vec is not None and dim!='1D': s.L.new(vec,x.inputs['Vector'])
        if dim in('1D','4D'): s.set(x.inputs['W'],w)
        x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def rng(s,v,a,b,c,d,smooth=False):
        x=s.n('MapRange'); s.set(x.inputs[0],v)
        for i,q in zip((1,2,3,4),(a,b,c,d)): s.set(x.inputs[i],q)
        if smooth: x.interpolation_type='SMOOTHSTEP'
        return x.outputs[0]
    def mix(s,f,a,b):
        x=s.n('Mix',data_type='RGBA'); s.set(x.inputs[0],f); 
        for k,q in ((6,a),(7,b)): s.set(x.inputs[k],q if hasattr(q,'is_output') else (*q,1) if len(q)==3 else q)
        return x.outputs[2]
    def bump(s,h,dist,strength=1.,normal=None):
        x=s.n('Bump'); s.L.new(h,x.inputs['Height']); s.set(x.inputs['Strength'],strength); s.set(x.inputs['Distance'],dist)
        if normal is not None: s.L.new(normal,x.inputs['Normal'])
        return x.outputs[0]
    def img(s,path,vec,colorspace='Non-Color',ext='REPEAT',interp='Cubic'):
        x=s.n('TexImage',interpolation=interp,extension=ext); im=bpy.data.images.load(path,check_existing=True); im.colorspace_settings.name=colorspace; x.image=im; s.L.new(vec,x.inputs[0]); return x.outputs[0],x.outputs[1]
    def scale(s,vec,k):
        x=s.n('VectorMath',operation='SCALE'); s.L.new(vec,x.inputs[0]); s.set(x.inputs[3],k); return x.outputs[0]
def principled(name,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():
        s=b.inputs[a.replace('_',' ')]; s.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and s.type=='RGBA' else v
    return m
# ---------------------------------------------------------------- light and lens
def emitter(name,build):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=NT(m); t.N.remove(t.b); e=t.n('Emission'); build(t,e); t.L.new(e.outputs[0],t.out.inputs[0]); return m
def quad(name,loc,size,target,mat,cam=False,spin=0.):
    w,h=size[0]/2,size[1]/2; o=mesh(name,np.array([(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],float),np.array([(0,1,2),(0,2,3)]),None,mat,uv=[(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)])
    o.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(spin,3,'Z')).to_euler(); o.visible_camera=cam; return o
def silk(name,loc,size,target=(0,0,0),k=10.,col=(1,1,1),hot=(.5,.5),fall=1.2,edge=.03,cam=False,weave=.0,spin=0.):
    """diffusion cloth lit from behind: hot spot, falloff, soft seam at the frame"""
    def b(t,e):
        u,v,_=t.xyz(t.n('TexCoord').outputs['UV']); dx=t.m('SUBTRACT',u,hot[0]); dy=t.m('MULTIPLY',t.m('SUBTRACT',v,hot[1]),size[1]/size[0]); r2=t.m('ADD',t.m('MULTIPLY',dx,dx),t.m('MULTIPLY',dy,dy))
        g=t.m('EXPONENT',t.m('MULTIPLY',r2,-fall*2)) if fall else 1.; g=t.m('ADD',t.m('MULTIPLY',g,.82),.18)
        ex=t.m('MINIMUM',u,t.m('SUBTRACT',1.,u)); ey=t.m('MULTIPLY',t.m('MINIMUM',v,t.m('SUBTRACT',1.,v)),size[1]/size[0]); f=t.rng(t.m('MINIMUM',ex,ey),0,edge,.0,1,True)
        e.inputs[0].default_value=(*col,1); s=t.m('MULTIPLY',t.m('MULTIPLY',g,f),k)
        if weave: s=t.m('MULTIPLY',s,t.rng(t.noise(t.n('TexCoord').outputs['UV'],7.,3,.6),.3,.7,1-weave,1+weave))
        t.L.new(s,e.inputs[1])
    o=quad(name,loc,size,target,emitter(name,b),cam,spin); o.visible_shadow=False; return o
def camera(loc,target,lens=100.,sensor=36.,focus=None,fstop=.2,blades=9,ratio=1.,shift=(0,0),roll=0.):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=sensor; c.clip_start=.05; c.clip_end=2000; o=link(bpy.data.objects.new('cam',c)); aim(o,loc,target,roll)
    c.shift_x,c.shift_y=shift
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.aperture_blades=blades; c.dof.aperture_ratio=ratio; c.dof.aperture_rotation=.3; c.dof.focus_distance=focus if isinstance(focus,(int,float)) else plane_dist(o,focus if focus is not None else target)
    bpy.context.scene.camera=o; return o
def aim(o,loc,target,roll=0.):
    q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); o.location=loc; o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
def plane_dist(o,p): M=o.matrix_basis; f=(M.to_3x3()@Vector((0,0,-1))); return (Vector(p)-M.translation).dot(f)
def setup(w,h,spp=64,gpu=False,bounces=10,denoise=True,blur=None,thresh=.01):
    sc=bpy.context.scene; r=sc.render; c=sc.cycles; r.engine='CYCLES'; c.samples=spp; c.use_adaptive_sampling=thresh>0; c.adaptive_threshold=thresh or .01; c.use_denoising=denoise; c.max_bounces=bounces; c.glossy_bounces=min(bounces,8); c.diffuse_bounces=5; c.transmission_bounces=10; c.transparent_max_bounces=12
    c.caustics_reflective=True; c.caustics_refractive=True; c.blur_glossy=.6; c.sample_clamp_indirect=8.; c.sample_clamp_direct=0.
    try: c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'; c.denoising_quality='HIGH'; c.denoising_use_gpu=bool(gpu)
    except Exception as e: print(e)
    r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.film_transparent=bool(sc.get('alpha',0)); r.use_persistent_data=True; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.5
    if blur: r.use_motion_blur=True; r.motion_blur_shutter=blur; r.motion_blur_position='CENTER'
    if gpu: sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu; cgpu.enable(spp)
    return sc
def shoot(path):
    """renders to half float exr, returns linear rgb array (top row first)"""
    sc=bpy.context.scene; r=sc.render; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.image_settings.color_mode='RGB'; r.image_settings.exr_codec='DWAA'; r.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('shot',path,round(time.time()-t,1),'s',flush=True)
    return linear(path)
def linear(path):
    im=bpy.data.images.load(path); im.colorspace_settings.name='Non-Color'; w,h=im.size; a=np.empty(w*h*im.channels,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,-1)[::-1,:,:3].copy(); bpy.data.images.remove(im); return a
def sweep(mat,y=26.,r=9.,w=160.,front=-90.,top=70.,z=0.,right=None):
    """seamless paper: table, curve, wall. right(y) cuts the paper along one side: beyond it the room is dark"""
    ys=[front]+list(np.arange(math.ceil(front),y-r,1.)); P=[(q,z) for q in ys]+[(y-r+r*math.sin(a),z+r-r*math.cos(a)) for a in np.linspace(0,math.pi/2,40)]+[(y,top)]; P=np.array(P); n=len(P)
    R=np.full(n,w) if right is None else np.array([right(q) for q in P[:,0]])
    v=np.concatenate([np.stack([np.full(n,-w),P[:,0],P[:,1]],1),np.stack([R,P[:,0],P[:,1]],1)]); i=np.arange(n-1); f=np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)])
    o=mesh('sweep',v,f,None,mat); return o
def world(col,k):
    w=bpy.context.scene.world; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=k
def groups(D,worldgroup=None):
    """light groups: {name:[objects]}; every group becomes its own pass, so lamps can be dimmed after the shot"""
    vl=bpy.context.view_layer
    for g,os_ in D.items():
        vl.lightgroups.add(name=g)
        for o in os_: o.lightgroup=g
    if worldgroup: vl.lightgroups.add(name=worldgroup); bpy.context.scene.world.lightgroup=worldgroup
def shoot_layers(path,passes=()):
    sc=bpy.context.scene; r=sc.render
    try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception as e: pass
    r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='DWAA'; r.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('shot',path,round(time.time()-t,1),'s',flush=True)
# ---------------------------------------------------------------- filming
def bake(objs,frames,pose):
    """pose(f) sets everything; matrices are keyed so the renderer knows the motion between frames"""
    last={}
    for o in objs: 
        if o.type!='CAMERA' or True: o.rotation_mode='QUATERNION'
    for f in frames:
        pose(f)
        for o in objs:
            m=o.matrix_basis.copy() if not getattr(o,'_m',None) else o._m
            q=m.to_quaternion(); 
            if o.name in last and last[o.name].dot(q)<0: q.negate()
            last[o.name]=q.copy(); o.rotation_quaternion=q; o.location=m.to_translation(); o.keyframe_insert('rotation_quaternion',frame=f); o.keyframe_insert('location',frame=f)
            if o.type=='CAMERA':
                for k in ('lens','shift_x','shift_y'): o.data.keyframe_insert(k,frame=f)
                o.data.dof.keyframe_insert('focus_distance',frame=f); o.data.dof.keyframe_insert('aperture_fstop',frame=f)
    for o in objs:
        for d in (o,o.data if o.type=='CAMERA' else None):
            if d is None or not d.animation_data or not d.animation_data.action: continue
            for c in curves(d.animation_data.action):
                for k in c.keyframe_points: k.interpolation='LINEAR'
def curves(a):
    if hasattr(a,'fcurves'): 
        try: return list(a.fcurves)
        except Exception: pass
    return [c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
def look_matrix(loc,target,roll=0.):
    q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); return Matrix.Translation(loc)@(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_4x4()
def pack(src,dst,vector=True):
    """picture as half float exr, motion as quarter size int16 (1/64 px of the full frame): x, y to the next frame, x, y to the previous"""
    try: import OpenImageIO as oi
    except Exception: import shutil; shutil.move(src,dst); return
    f=oi.ImageInput.open(src); P={}; i=0
    while f.seek_subimage(i,0):
        sp=f.spec(); x=f.read_image(i,0,0,sp.nchannels,oi.FLOAT); x=np.asarray(x).reshape(sp.height,sp.width,-1)
        for c,n in enumerate(sp.channelnames): 
            q=n if '.' in n else (sp.getattribute('oiio:subimagename') or sp.getattribute('name') or '')+'.'+n; P[q.replace('ViewLayer.','')]=x[...,c]
        i+=1
    f.close(); A_='Combined.A' in P and P['Combined.A'].min()<.999; pic=np.stack([P['Combined.'+k] for k in ('RGBA' if A_ else 'RGB')],2); h,w=pic.shape[:2]; sp=oi.ImageSpec(w,h,pic.shape[2],oi.HALF); sp.attribute('compression','dwaa:60'); o=oi.ImageOutput.create(dst+'.t.exr'); o.open(dst+'.t.exr',sp); o.write_image(np.ascontiguousarray(pic.astype(np.float32))); o.close()
    if vector:
        V=np.stack([-P['Vector.Z'],P['Vector.W'],-P['Vector.X'],P['Vector.Y']],2); H,W=h//4*4,w//4*4; q=V[:H,:W].reshape(H//4,4,W//4,4,4); m=np.hypot(q[...,0],q[...,1]).transpose(0,2,1,3).reshape(H//4,W//4,16); k=m.argmax(2); z=q.transpose(0,2,1,3,4).reshape(H//4,W//4,16,4); z=np.take_along_axis(z,k[...,None,None],2)[:,:,0]; np.savez_compressed(dst[:-4]+'.npz',v=np.clip(np.round(z*64),-32767,32767).astype(np.int16))
    os.replace(dst+'.t.exr',dst); os.remove(src)
def film(frames,out,vector=True,skip=True,limit=0,shape=None,steady=False):
    """one multilayer file per frame: picture and motion of every point to the next frame"""
    sc=bpy.context.scene; vl=bpy.context.view_layer; vl.use_pass_vector=vector; vl.use_pass_combined=True; r=sc.render
    try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='DWAA'; t0=time.time(); sc.cycles.seed=0
    for i,f in enumerate(frames):
        p=out%f
        if skip and os.path.exists(p): continue
        if limit and time.time()-t0>limit: print('time is up at',f); break
        shape and shape(f); sc.frame_set(f); sc.cycles.seed=11 if steady else f*7+1; tmp=os.path.join(__import__('tempfile').gettempdir(),'spiko_%d.exr'%os.getpid()); r.filepath=tmp; t=time.time(); bpy.ops.render.render(write_still=True); t1=time.time(); pack(tmp,p,vector); print('frame',f,round(time.time()-t,1),'s  (pack',round(time.time()-t1,1),') total',round(time.time()-t0),flush=True)
def merged(name,parts,mats):
    """many finishes in one mesh, so hundreds of copies stay cheap. parts: [(finish,v,f,n)]"""
    V=[];F=[];N=[];I=[];k=0; order=list(dict.fromkeys(p[0] for p in parts))
    for fin,v,f,n in parts: V.append(v); F.append(f+k); N.append(n); I.append(np.full(len(f),order.index(fin),np.int32)); k+=len(v)
    o=mesh(name,np.concatenate(V),np.concatenate(F),np.concatenate(N),None)
    for q in order: o.data.materials.append(mats[q])
    o.data.polygons.foreach_set('material_index',np.concatenate(I)); return o
def parts_of(path,only=None):
    z=np.load(path); return [(k.split('.')[-1],z[k+'|v'],z[k+'|f'],z[k+'|n']) for k in dict.fromkeys(q.split('|')[0] for q in z.files) if not only or only(k)]

# ---------------------------------------------------------------- one command line for every shot
def cli(argv=None):
    import argparse; p=argparse.ArgumentParser(); A=p.add_argument
    A('--shot'); A('--w',type=int,default=640); A('--h',type=int,default=0); A('--spp',type=int,default=28); A('--thresh',type=float,default=.03); A('--gpu',type=int,default=0); A('--limit',type=float,default=0); A('--out',default='/home/claude/film/out/%s/%04d.exr'); A('--geo',default='/home/claude/film/geo/'); A('--f',default='0'); A('--crop',default=''); A('--still',type=int,default=0); A('--ev',type=float,default=None); A('--set',default='{}'); A('--vec',type=int,default=1)
    a=p.parse_args(argv if argv is not None else sys.argv[1:]); import json; a.set=json.loads(a.set); a.frames=[float(x) for x in a.f.split(',')] if ',' in a.f or '.' in a.f else (list(range(*[int(x) for x in a.f.split(':')])) if ':' in a.f else [int(a.f)]); return a
GRADE=dict(contrast=1.10,tint=(.94,.985,1.07))
def run(a,objs,pose,ev=lambda f:-1.,aspect=827/1512,crop=None,shape=None,steady=True,blur=None):
    """stills for looking (developed to png) or film frames with motion data"""
    w=a.w; h=a.h or int(round(w*aspect/2)*2); sc=setup(w,h,a.spp,thresh=a.thresh,gpu=bool(a.gpu),blur=blur); r=sc.render; c=[float(x) for x in a.crop.split(',')] if a.crop else crop
    if c: r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=c
    name=lambda f:a.out.replace('%s',a.shot)%int(round(f)); os.makedirs(os.path.dirname(name(0)),exist_ok=True)
    if a.still:
        import post
        for f in a.frames:
            pose(f); 
            if shape: shape(f)
            x=shoot(name(f)); np.save(name(f)[:-4]+'.npy',x.astype(np.float16)); print('levels',f,np.percentile(x,[1,25,50,75,99]).round(3)); post.save(name(f)[:-4]+'.png',post.develop(x,ev=ev(f) if a.ev is None else a.ev,grain=.009,**GRADE))
        return
    F=[int(f) for f in a.frames]; todo=[f for f in F if not os.path.exists(name(f))]
    if not todo: print('nothing left'); return
    if objs: bake(objs,range(min(F)-1,max(F)+2),pose)
    else: pose(F[0])
    film(todo,a.out.replace('%s',a.shot),vector=bool(a.vec and objs and not blur),limit=a.limit,shape=shape,steady=steady)
