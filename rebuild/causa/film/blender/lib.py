# Causa Prima, the film. One world for every shot: a tidal flat, pigmented concrete the size of buildings, a real sun
# units are metres, x right, y away from the first camera, z up
import bpy, os, sys, math, time, json, numpy as np
from mathutils import Vector, Matrix
ROOT=os.path.expanduser('~/claude-blend'); AS=ROOT+'/assets/re_causa/film/'; OUT=ROOT+'/out/re_causa/film/'
T0=time.time()
def log(*a): print('[%.1f]'%(time.time()-T0),*a,flush=True)
f32=np.float32
# ---------------------------------------------------------------- setup
def reset(gpu=True,spp=96,thr=.015):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    else: sc.cycles.device='CPU'
    c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.adaptive_min_samples=16; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    try: c.denoising_use_gpu=gpu
    except Exception: pass
    c.max_bounces=7; c.diffuse_bounces=3; c.glossy_bounces=4; c.transmission_bounces=4; c.transparent_max_bounces=12; c.volume_bounces=0; c.sample_clamp_indirect=8; c.sample_clamp_direct=0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.4
    sc.render.film_transparent=False; sc.view_settings.view_transform='Raw'; sc.render.use_persistent_data=True; sc.render.threads_mode='AUTO'
    return sc
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
# ---------------------------------------------------------------- noise, plain numpy so that it runs inside Blender
def _h(i,j,s):
    n=(i.astype(np.uint32)*np.uint32(374761393)+j.astype(np.uint32)*np.uint32(668265263)+np.uint32(s*1274126177&0xffffffff)); n=(n^(n>>np.uint32(13)))*np.uint32(1274126177); return n^(n>>np.uint32(16))
def noise(x,y,s=0):
    xi=np.floor(x).astype(np.int64); yi=np.floor(y).astype(np.int64); fx=(x-xi).astype(f32); fy=(y-yi).astype(f32); u=fx*fx*fx*(fx*(fx*6-15)+10); v=fy*fy*fy*(fy*(fy*6-15)+10)
    def g(a,b): h=_h(xi+a,yi+b,s).astype(f32)*(2*np.pi/4294967296); return np.cos(h)*(fx-a)+np.sin(h)*(fy-b)
    return ((g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v)*1.45
def fbm(x,y,s=0,o=5,r=.5,l=2.03):
    a=1.; t=0.; n=0.
    for i in range(o): t=t+a*noise(x,y,s+i*13); n+=a; a*=r; x=x*l+1.7; y=y*l-3.1
    return t/n
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def bil(img,x,y): # tileable lookup, x and y in tiles
    H,W=img.shape; px=(x%1)*W; py=(y%1)*H; i=np.floor(px).astype(np.int64); j=np.floor(py).astype(np.int64); fx=(px-i).astype(f32); fy=(py-j).astype(f32); i%=W; j%=H; i1=(i+1)%W; j1=(j+1)%H
    return (img[j,i]*(1-fx)+img[j,i1]*fx)*(1-fy)+(img[j1,i]*(1-fx)+img[j1,i1]*fx)*fy
def phasor(n,waves,spread,turn,seed): # sand ripples as nature makes them: one direction, wandering crests, forks where the phase breaks
    r=np.random.default_rng(seed); k=np.fft.fftfreq(n)*n; kx,ky=np.meshgrid(k,k); th=np.arctan2(kx,ky); m=np.hypot(kx,ky); th=np.where(ky<0,np.pi,th)
    g=np.exp(-.5*((m-waves)/(waves*spread))**2-.5*(th/turn)**2)*(ky>0); z=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))*g); return np.angle(z).astype(f32),(np.abs(z)/np.abs(z).mean()).astype(f32)
_RP={}
def ripple(x,y,tile=6.4,waves=66,seed=3): # height 0..1
    k=(waves,seed)
    if k not in _RP:
        a,b=phasor(1536,waves,.13,.21,seed); h=.5+.5*np.sin(a+.55*np.sin(a)); h=h**1.25*np.clip(b*1.1,0,1); _RP[k]=h.astype(f32)
    return bil(_RP[k],x/tile,y/tile)
# ---------------------------------------------------------------- meshes
def mesh(name,co,faces=None,grid=None,smooth=True,attrs=None):
    me=bpy.data.meshes.new(name); co=np.asarray(co,f32); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel())
    if grid: # quads of a regular grid, rows by columns
        R,C=grid; i=np.arange(R*C,dtype=np.int32).reshape(R,C); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    else: q=np.asarray(faces,np.int32)
    n,k=q.shape; me.loops.add(n*k); me.loops.foreach_set('vertex_index',q.ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n,dtype=np.int32)*k)
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(n,bool))
    me.update(calc_edges=True)
    for a,v in (attrs or {}).items():
        v=np.asarray(v,f32); t=me.attributes.new(a,'FLOAT' if v.ndim==1 else 'FLOAT_VECTOR','POINT'); t.data.foreach_set('value' if v.ndim==1 else 'vector',v.ravel())
    return me
def obj(name,me,mat=None,loc=(0,0,0),rot=(0,0,0),sc=1.):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(sc,)*3 if np.isscalar(sc) else sc
    if mat is not None: me.materials.clear(); me.materials.append(mat)
    return o
def move(me,co): me.vertices.foreach_set('co',np.asarray(co,f32).ravel()); me.update()
# ---------------------------------------------------------------- shader helper
class Mt:
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def put(s,sock,v):
        if isinstance(v,(int,float)): sock.default_value=v
        elif isinstance(v,(list,tuple)): sock.default_value=(list(v)+[1])[:4] if len(sock.default_value)==4 else list(v)[:3]
        else: s.l(v,sock)
    def math(s,op,a,b=None,c=None,clamp=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is not None: s.put(x.inputs[i],v)
        return x.outputs[0]
    def add(s,a,b): return s.math('ADD',a,b)
    def mul(s,a,b): return s.math('MULTIPLY',a,b)
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode,clamp_factor=True); s.put(x.inputs[0],f); s.put(x.inputs[6],a); s.put(x.inputs[7],b); return x.outputs[2]
    def ramp(s,f,a,b,c0=0.,c1=1.): x=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.put(x.inputs[0],f); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=c0; x.inputs[4].default_value=c1; return x.outputs[0]
    def noise(s,vec,sc_,det=5,rough=.55,dist=0.): x=s.n('ShaderNodeTexNoise'); s.l(vec,x.inputs['Vector']); x.inputs['Scale'].default_value=sc_; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def vor(s,vec,sc_,feat='F1',rnd=1.,out=0): x=s.n('ShaderNodeTexVoronoi',feature=feat); s.l(vec,x.inputs['Vector']); x.inputs['Scale'].default_value=sc_; x.inputs['Randomness'].default_value=rnd; return x.outputs[out]
    def scale(s,vec,k,off=(0,0,0)): x=s.n('ShaderNodeMapping'); s.l(vec,x.inputs[0]); x.inputs[1].default_value=off; x.inputs[3].default_value=k; return x.outputs[0]
    def attr(s,name,vec=False): x=s.n('ShaderNodeAttribute',attribute_name=name); return x.outputs['Vector' if vec else 'Fac']
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def bump(s,h,dist,strength=1.,normal=None): x=s.n('ShaderNodeBump'); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist; s.l(h,x.inputs['Height']); (s.l(normal,x.inputs['Normal']) if normal is not None else None); return x.outputs[0]
    def pos(s): return s.n('ShaderNodeNewGeometry').outputs['Position']
    def obj(s): return s.n('ShaderNodeTexCoord').outputs['Object']
