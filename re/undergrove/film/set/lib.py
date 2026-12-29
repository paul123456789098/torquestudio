# Undergrove, the film: shared tools for every set. data is y up in millimetres, Blender is z up in millimetres
import bpy, os, sys, math, time, json
import numpy as np
from mathutils import Vector, Matrix
MAC = sys.platform=='darwin'
ROOT = os.path.expanduser('~/claude-blend') if MAC else '/home/claude/work/mac'
AS = ROOT+'/assets/re_undergrove/film'; OUT = ROOT+'/out/re_undergrove/film'; GEO=AS+'/geo'
os.makedirs(AS,exist_ok=True); os.makedirs(OUT,exist_ok=True); os.makedirs(GEO,exist_ok=True)
T0=time.time()
def log(*a): print('[%.1f]'%(time.time()-T0),*a,flush=True)
D=bpy.data
def E(k,d): v=os.environ.get(k); return type(d)(v) if v is not None else d
def B(v): v=np.asarray(v,np.float64); return np.stack([v[...,0],-v[...,2],v[...,1]],-1)   # y up -> z up
def sm(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(a): return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'
    if MAC:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    else: sc.cycles.device='CPU'
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True
    c=sc.cycles; c.max_bounces=10; c.diffuse_bounces=4; c.glossy_bounces=5; c.transmission_bounces=8; c.transparent_max_bounces=24; c.volume_bounces=1; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.sample_clamp_direct=60; c.blur_glossy=.4
    c.use_light_tree=True
    return sc

# ── noise ──
_P=np.random.default_rng(7).permutation(256); _P=np.concatenate([_P,_P,_P]).astype(np.int32)
_G=np.random.default_rng(9).normal(size=(256,3)); _G/=np.linalg.norm(_G,axis=1,keepdims=True); _G=_G.astype(np.float32)
def _perlin(p):
    p=np.asarray(p,np.float32); i=np.floor(p).astype(np.int32); f=p-i; i&=255; u=f*f*f*(f*(f*6-15)+10)
    def g(dx,dy,dz):
        v=_G[_P[_P[_P[(i[:,0]+dx)&255]+((i[:,1]+dy)&255)]+((i[:,2]+dz)&255)]]; return v[:,0]*(f[:,0]-dx)+v[:,1]*(f[:,1]-dy)+v[:,2]*(f[:,2]-dz)
    l=lambda a,b,t:a+(b-a)*t
    return l(l(l(g(0,0,0),g(1,0,0),u[:,0]),l(g(0,1,0),g(1,1,0),u[:,0]),u[:,1]),l(l(g(0,0,1),g(1,0,1),u[:,0]),l(g(0,1,1),g(1,1,1),u[:,0]),u[:,1]),u[:,2])*1.6
def fbm(co,scale=1.,oct=5,gain=.5,lac=2.03,seed=0,ridged=False):
    co=np.asarray(co,np.float32).reshape(-1,3); out=np.zeros(len(co),np.float32); a=1; f=scale; t=0
    for o in range(oct):
        n=_perlin(co*f+seed*17.13+o*31.7); n=1-2*np.abs(n) if ridged else n; out+=a*n; t+=a; a*=gain; f*=lac
    return out/t

# ── meshes ──
def link(o,coll=None): (coll or bpy.context.scene.collection).objects.link(o); return o
def mesh(name,co,faces,mat=None,uv=None,smooth=True,coll=None,attrs=None):
    me=D.meshes.new(name); co=np.asarray(co,np.float32); f=np.asarray(faces,np.int32); k=f.shape[1]
    me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32))
    if uv is not None: l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.asarray(uv,np.float32)[f.ravel()].ravel())
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.full(len(me.polygons),bool(smooth))); me.update()
    o=D.objects.new(name,me)
    if mat: me.materials.append(mat)
    for n,(t,d) in (attrs or {}).items(): attr(o,n,d,t)
    return link(o,coll)
def attr(o,name,data,typ='FLOAT'):
    a=o.data.attributes.new(name,typ,'POINT'); a.data.foreach_set({'FLOAT':'value','FLOAT_VECTOR':'vector','INT':'value','QUATERNION':'value'}[typ],np.asarray(data,np.int32 if typ=='INT' else np.float32).ravel())
def grid(nu,nv,wrap=False):
    I,J=np.meshgrid(np.arange(nu if wrap else nu-1),np.arange(nv-1),indexing='ij'); I=I.ravel(); J=J.ravel(); K=(I+1)%nu; return np.stack([I*nv+J,K*nv+J,K*nv+J+1,I*nv+J+1],1)
def ico(sub):
    import bmesh
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1); v=np.array([x.co[:] for x in b.verts],np.float32); f=np.array([[a.index for a in p.verts] for p in b.faces],np.int32); b.free(); return v,f
def lathe(prof,n=256,a0=-180,a1=180):
    p=np.asarray(prof,float); t=np.radians(np.linspace(a0,a1,n)); co=np.stack([p[:,0][:,None]*np.sin(t),np.repeat(p[:,1][:,None],n,1),p[:,0][:,None]*np.cos(t)],-1).reshape(-1,3); uv=np.stack([np.tile(.5+t/(2*np.pi),len(p)),np.repeat(p[:,1],n)],1); return co,grid(len(p),n)[:,::-1],uv
def curve(pts,n):
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,40,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(p[-2]); o=np.array(o); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]; q=np.linspace(0,L[-1],n); return np.stack([np.interp(q,L,o[:,k]) for k in range(3)],1)
def tube(P,r,sides=8,up=(0.13,.97,.2)):
    P=np.asarray(P,float); T=nz(np.gradient(P,axis=0)); S=np.zeros_like(P); u=np.array(up,float)
    for i in range(len(P)): s=np.cross(T[i],u); s/=np.linalg.norm(s)+1e-9; S[i]=s; u=np.cross(s,T[i])
    Bn=np.cross(S,T); th=np.arange(sides)/sides*2*np.pi; r=np.asarray(r)*np.ones(len(P)); v=(P[:,None]+(np.cos(th)[None,:,None]*S[:,None]+np.sin(th)[None,:,None]*Bn[:,None])*r[:,None,None]).reshape(-1,3)
    i,j=np.meshgrid(np.arange(len(P)-1),np.arange(sides),indexing='ij'); i=i.ravel();j=j.ravel();k=(j+1)%sides; return v,np.stack([i*sides+j,i*sides+k,(i+1)*sides+k,(i+1)*sides+j],1)
class Bag:   # many small meshes in one object
    def __init__(s): s.v=[];s.f=[];s.a={};s.n=0
    def add(s,v,f,**a):
        s.v.append(np.asarray(v,float)); s.f.append(np.asarray(f)+s.n); s.n+=len(v)
        for k,x in a.items(): x=np.asarray(x,float); s.a.setdefault(k,[]).append(np.broadcast_to(x,(len(v),)+x.shape[-1:]) if x.ndim==1 and x.shape[0]==3 and len(v)!=3 else (np.broadcast_to(x,(len(v),)) if x.ndim==0 else x))
    def obj(s,name,mat,coll=None,smooth=True,flip=True):
        v=np.concatenate(s.v); at={k:('FLOAT_VECTOR' if np.concatenate(x).ndim==2 else 'FLOAT',np.concatenate(x)) for k,x in s.a.items()}; return mesh(name,B(v) if flip else v,np.concatenate(s.f),mat,smooth=smooth,coll=coll,attrs=at)

# ── scattering: points with scale, rotation, colour and variant; instances through geometry nodes ──
def coll(name,objs=()):
    c=D.collections.new(name)
    for o in objs:
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o)
    return c
def scatter(name,c,pos,scale,quat=None,col=None,vi=None,seed=0,k=None):
    """pos already in Blender axes. quat: wxyz"""
    r=np.random.default_rng(seed); n=len(pos); me=D.meshes.new(name); me.vertices.add(n); me.vertices.foreach_set('co',np.asarray(pos,np.float32).ravel()); o=link(D.objects.new(name,me)); nv=len(c.objects)
    s=np.asarray(scale,np.float32); s=np.repeat(s[:,None],3,1) if s.ndim==1 else s; attr(o,'s',s,'FLOAT_VECTOR')
    if quat is None: quat=rquat(n,r)
    attr(o,'q',quat,'QUATERNION'); attr(o,'vi',r.integers(0,nv,n) if vi is None else vi,'INT')
    if col is not None: attr(o,'c',col,'FLOAT_VECTOR')
    if k is not None: attr(o,'k',k)
    g=D.node_groups.new(name,'GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=g.nodes; L=g.links; gi=N.new('NodeGroupInput'); go=N.new('NodeGroupOutput'); ip=N.new('GeometryNodeInstanceOnPoints'); ci=N.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value=c; ci.inputs['Separate Children'].default_value=True; ci.inputs['Reset Children'].default_value=True
    def na(n_,t): a=N.new('GeometryNodeInputNamedAttribute'); a.data_type=t; a.inputs['Name'].default_value=n_; return a.outputs['Attribute']
    m=N.new('GeometryNodeMeshToPoints'); L.new(gi.outputs[0],m.inputs[0]); L.new(m.outputs[0],ip.inputs['Points']); L.new(ci.outputs[0],ip.inputs['Instance']); ip.inputs['Pick Instance'].default_value=True
    L.new(na('vi','INT'),ip.inputs['Instance Index']); L.new(na('s','FLOAT_VECTOR'),ip.inputs['Scale']); L.new(na('q','QUATERNION'),ip.inputs['Rotation']); L.new(ip.outputs[0],go.inputs[0]); md=o.modifiers.new('gn','NODES'); md.node_group=g; return o
def rquat(n,r): q=r.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def quat_z(nrm,spin=None,r=None):
    """rotation that takes +Z to nrm, with a turn round it"""
    n=nz(np.asarray(nrm,float)); k=len(n); w=1+n[:,2]; q=np.stack([w,-n[:,1],n[:,0],np.zeros(k)],1); bad=w<1e-6; q[bad]=[0,1,0,0]; q=nz(q); a=(r.uniform(0,2*np.pi,k) if spin is None else np.asarray(spin))*.5; z=np.stack([np.cos(a),0*a,0*a,np.sin(a)],1)
    return qmul(q,z)
def qmul(a,b): w,x,y,z=a.T; W,X,Y,Z=b.T; return np.stack([w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W],1)
def quat_m(M):
    """rotation matrices (n,3,3) whose columns are the new axes -> wxyz"""
    out=np.empty((len(M),4))
    t=M[:,0,0]+M[:,1,1]+M[:,2,2]; w=np.sqrt(np.maximum(1+t,1e-9))/2; out[:,0]=w; out[:,1]=(M[:,2,1]-M[:,1,2])/(4*w); out[:,2]=(M[:,0,2]-M[:,2,0])/(4*w); out[:,3]=(M[:,1,0]-M[:,0,1])/(4*w); return nz(out)

# ── materials: a tiny language over nodes ──
class Mat:
    def __init__(s,name,disp=False):
        s.m=D.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
        if disp: s.m.displacement_method='BOTH'
    def n(s,typ,ins=None,**p):
        x=s.t.nodes.new('ShaderNode'+typ)
        for k,v in p.items(): setattr(x,k,v)
        for k,v in (ins or {}).items(): s.set(x.inputs[k],v)
        return x
    def set(s,sock,v):
        if hasattr(v,'is_output') or hasattr(v,'links'): s.t.links.new(v,sock)
        elif hasattr(v,'outputs'): s.t.links.new(v.outputs[0],sock)
        else:
            try: sock.default_value=v
            except Exception: sock.default_value=(*v,1) if len(v)==3 else v
    def math(s,op,a,b=0.,c=0.,clamp=False): return s.n('Math',{0:a,1:b,2:c},operation=op,use_clamp=clamp).outputs[0]
    def mix(s,f,a,b): x=s.n('Mix',data_type='RGBA'); s.set(x.inputs[0],f); s.set(x.inputs[6],a); s.set(x.inputs[7],b); return x.outputs[2]
    def mixf(s,f,a,b): x=s.n('Mix',data_type='FLOAT'); s.set(x.inputs[0],f); s.set(x.inputs[2],a); s.set(x.inputs[3],b); return x.outputs[0]
    def ramp(s,v,a,b,c=0.,d=1.,smooth=True): return s.n('MapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':c,'To Max':d},interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR').outputs[0]
    def noise(s,vec,scale,detail=5.,rough=.55,dist=0.,dim='3D'): return s.n('TexNoise',{'Vector':vec,'Scale':scale,'Detail':detail,'Roughness':rough,'Distortion':dist},noise_dimensions=dim)
    def scaled(s,vec,xyz,loc=(0,0,0)): return s.n('Mapping',{'Vector':vec,'Scale':xyz,'Location':loc}).outputs[0]
    def attr(s,name,inst=False): return s.n('Attribute',attribute_name=name,attribute_type='INSTANCER' if inst else 'GEOMETRY')
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def obj(s): return s.n('TexCoord').outputs['Object']
    def uv(s): return s.n('TexCoord').outputs['UV']
    def mul(s,c,f): return s.n('VectorMath',{0:c,'Scale':f},operation='SCALE').outputs[0]
    def bump(s,h,dist,strength=1.,nrm=None): x=s.n('Bump',{'Height':h,'Distance':dist,'Strength':strength}); (nrm is not None) and s.set(x.inputs['Normal'],nrm); return x.outputs[0]
    def bsdf(s,**k): return s.n('BsdfPrincipled',{a.replace('_',' '):v for a,v in k.items()})
    def shmix(s,f,a,b): x=s.n('MixShader'); s.set(x.inputs[0],f); s.set(x.inputs[1],a); s.set(x.inputs[2],b); return x
    def done(s,sh,disp=None): s.set(s.out.inputs['Surface'],sh); (disp is not None) and s.set(s.out.inputs['Displacement'],disp); return s.m
def image(path,cs='Non-Color'): i=D.images.load(path,check_existing=True); i.colorspace_settings.name=cs; return i
def water(name='water',tint=(1,1,1),rough=0.):
    """clear water that lets the light through to what it sits on"""
    m=Mat(name); g=m.bsdf(Base_Color=(*tint,1),Roughness=rough,IOR=1.333,Transmission_Weight=1.); lp=m.n('LightPath'); t=m.n('BsdfTransparent',{0:(.97,.98,.98,1)}); f=m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']); return m.done(m.shmix(f,g,t))

# ── lens and light ──
def camera(loc,target,lens=50.,fstop=4.,focus=None,w=1920,h=1080,roll=0.,blades=9,ratio=1.,name='cam',shift=(0,0)):
    sc=bpy.context.scene; c=D.cameras.new(name); c.lens=lens; c.sensor_width=36; c.sensor_fit='HORIZONTAL'; c.clip_start=.5; c.clip_end=3e6; c.shift_x,c.shift_y=shift
    o=link(D.objects.new(name,c)); l=Vector(B(loc)); t=Vector(B(target)); o.location=l; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(t-l).to_track_quat('-Z','Y');
    if roll: o.rotation_quaternion=o.rotation_quaternion@__import__('mathutils').Quaternion((0,0,1),math.radians(roll))
    d=c.dof; d.use_dof=fstop is not None
    if fstop: d.aperture_fstop=fstop/1000.; d.focus_distance=float(np.linalg.norm(np.array(focus)-np.array(loc))) if np.ndim(focus) else (focus or (t-l).length); d.aperture_blades=blades; d.aperture_rotation=.3; d.aperture_ratio=ratio
    sc.camera=o; r=sc.render; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; return o
def sun(dirv,power,angle=.6,col=(1,1,1)):
    l=D.lights.new('sun','SUN'); l.energy=power; l.angle=math.radians(angle); l.color=col; o=link(D.objects.new('sun',l)); o.rotation_euler=(-Vector(B(dirv))).to_track_quat('-Z','Y').to_euler(); return o
def area(loc,target,size,power,col=(1,1,1),spread=180,cam=False,shape='RECTANGLE'):
    l=D.lights.new('area','AREA'); l.shape=shape; l.size,l.size_y=size; l.energy=power; l.color=col; l.spread=math.radians(spread); o=link(D.objects.new('area',l)); a=Vector(B(loc)); o.location=a; o.rotation_euler=(Vector(B(target))-a).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def sky(elev=8.,azim=0.,strength=.1,alt=300.,air=1.,dust=2.,ozone=1.,size=.6,disc=False):
    """azim: where the sun stands, degrees from the viewing axis, plus is right"""
    w=bpy.context.scene.world; t=w.node_tree; bg=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); s=t.nodes.new('ShaderNodeTexSky'); types=[x.identifier for x in s.bl_rna.properties['sky_type'].enum_items]; s.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in types else 'NISHITA'
    s.sun_elevation=math.radians(elev); s.sun_rotation=math.radians(azim); s.sun_disc=disc; s.sun_size=math.radians(size); s.altitude=alt
    for k,v in(('air_density',air),('dust_density',dust),('aerosol_density',dust),('ozone_density',ozone)):
        if hasattr(s,k): setattr(s,k,v)
    t.links.new(s.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength; return s,bg

# ── render ──
def shrink(src,dst):
    """keep what the grading room needs and nothing more: light as half floats, depth in halves, motion at quarter size with the nearest thing winning"""
    import OpenImageIO as oi; f=oi.ImageInput.open(src); P={}; i=0; LT=bool(os.environ.get('LITE'))   # LITE: a set where only the camera moves needs no traced motion, and distance to one part in two hundred will do
    while f.seek_subimage(i,0):
        sp=f.spec(); x=np.asarray(f.read_image(i,0,0,sp.nchannels,oi.FLOAT)).reshape(sp.height,sp.width,-1)
        for c,n in enumerate(sp.channelnames): q=n if '.' in n else str(sp.getattribute('oiio:subimagename') or sp.getattribute('name') or '')+'.'+n; P[q if q.startswith('ViewLayer.') else 'ViewLayer.'+q]=x[...,c]
        i+=1
    f.close(); N=[n for n in P if 'Noisy' not in n and not n.endswith('.A') and ('Combined' in n or 'Denoising Albedo' in n or 'Denoising Normal' in n or 'Depth' in n)]
    if not any(n.endswith('Combined.R') for n in N): raise ValueError(str(list(P)))
    for n in N:
        if 'Depth' in n:
            P[n]=np.clip(P[n],0,65000)
            if LT: a=np.maximum(P[n],1.); m=2.**np.floor(np.log2(a)); P[n]=(np.round(a/m*128)/128*m).astype(np.float32)
    h,w=P[N[0]].shape; s=oi.ImageSpec(w,h,len(N),oi.HALF); s.channelnames=tuple(N); s.attribute('compression',os.environ.get('DWA','dwaa:110' if LT else 'dwaa:75')); o=oi.ImageOutput.create(dst)
    if not o.open(dst,s): raise ValueError(o.geterror())
    if not o.write_image(np.ascontiguousarray(np.stack([P[n] for n in N],-1).astype(np.float32))): raise ValueError(o.geterror())
    o.close(); V=[next((P[n] for n in P if n.endswith('Vector.'+c)),None) for c in 'XYZW']
    if V[0] is not None:
        z=next(P[n] for n in P if 'Depth' in n); k=max(1,int(round(w/384))); H_,W_=h-h%k,w-w%k; g=lambda a:a[:H_,:W_].reshape(H_//k,k,W_//k,k).transpose(0,2,1,3).reshape(H_//k,W_//k,k*k); zz=g(z); m=zz.min(-1,keepdims=True); q=(zz<m*1.06).astype(np.float32); t=q.sum(-1); np.savez_compressed(dst[:-4]+'.npz',v=np.stack([(g(a)*q).sum(-1)/t*(0. if LT else 1.) for a in V],-1).astype(np.float16),z=np.minimum(m[...,0],65000).astype(np.float16))
def out(path,spp=64,thr=.02,denoise=True,passes=('z',),guide=True,codec='DWAA'):
    sc=bpy.context.scene; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=thr>0; c.adaptive_threshold=thr if thr>0 else .01; c.adaptive_min_samples=min(spp,16); c.use_denoising=denoise
    if denoise:
        c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
        try: c.denoising_use_gpu=MAC; c.denoising_quality='HIGH'
        except Exception: pass
    vl=sc.view_layers[0]; vl.use_pass_z='z' in passes; vl.use_pass_mist='mist' in passes; vl.use_pass_vector='v' in passes; vl.use_pass_object_index='id' in passes; vl.use_pass_normal='n' in passes; vl.cycles.denoising_store_passes='alb' in passes
    s=sc.render.image_settings
    try: s.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    s.file_format='OPEN_EXR_MULTILAYER'; s.color_mode='RGBA'; s.color_depth='16'; s.exr_codec=codec; sc.render.use_persistent_data=True; sc.render.filepath=path; sc.render.use_file_extension=False
    t=time.time(); bpy.ops.render.render(write_still=True); log('render %s %dx%d %.1fs'%(os.path.basename(path),sc.render.resolution_x,sc.render.resolution_y,time.time()-t))
