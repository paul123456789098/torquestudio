# Umbra, the film: shared stage. 1 unit = 100 mm, z up, the shoe runs along +x, its outer side looks at -y
import bpy, numpy as np, json, math, os, sys, time
from mathutils import Matrix, Vector, Quaternion, Euler
ROOT=os.environ.get('UMBRA_ROOT','/home/claude/umbra/'); RAW=ROOT+'out/raw/'; TEX=os.environ.get('UMBRA_TEX','/mnt/user-data/outputs/mac/'); T0=time.time()
def log(*a): print('%6.1f'%(time.time()-T0),*a,flush=True)
sc=None
def init(spp=64,w=1512,h=827,scale=1.,bounces=8,denoise=True,blur=False):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=float(os.environ.get('ADAPT','.05')); c.adaptive_min_samples=min(int(os.environ.get('AMIN','8')),spp); c.use_denoising=denoise
    if os.environ.get('UMBRA_GPU'):
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=os.environ['UMBRA_GPU']; p.get_devices(); c.device='GPU'
        for d in p.devices: d.use=d.type==os.environ['UMBRA_GPU']
    if denoise: c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter=os.environ.get('PREF','FAST')
    c.max_bounces=bounces; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=int(os.environ.get('TB','5')); c.transparent_max_bounces=10; c.volume_bounces=0; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.sample_clamp_direct=0; c.blur_glossy=.4; c.light_sampling_threshold=.01; r.use_persistent_data=True
    r.resolution_x=int(w*scale); r.resolution_y=int(h*scale); r.resolution_percentage=100; r.film_transparent=False; sc.view_settings.view_transform='Raw'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='DWAA'; r.use_motion_blur=blur; r.motion_blur_shutter=.5; return sc
def link(o,p=None): sc.collection.objects.link(o); o.parent=p; return o
def mesh(name,v,f,uv=None,uv2=None,n=None,attr=None,mat=None,parent=None,smooth=True):
    v=np.asarray(v,np.float32); f=np.asarray(f); k=f.shape[1]; m=bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co',v.ravel()); m.loops.add(len(f)*k); m.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start',np.arange(0,len(f)*k,k,dtype=np.int32)); m.polygons.foreach_set('loop_total',np.full(len(f),k,np.int32)); m.update(calc_edges=True); idx=f.astype(np.int64).ravel()
    for tag,u in (('uv',uv),('uv2',uv2)):
        if u is not None: l=m.uv_layers.new(name=tag); l.data.foreach_set('uv',np.asarray(u)[idx].astype(np.float32).ravel())
    for t,a in (attr or {}).items(): q=m.attributes.new(t,'FLOAT','POINT'); q.data.foreach_set('value',np.asarray(a,np.float32))
    if smooth: m.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if n is not None: n=np.asarray(n,np.float32); n=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9); m.normals_split_custom_set_from_vertices(n.tolist())
    o=bpy.data.objects.new(name,m); link(o,parent)
    if mat: m.materials.append(mat)
    return o
IM={}
def img(n,cs='Non-Color'):
    if n not in IM: i=bpy.data.images.load(n if n.startswith('/') else TEX+n); i.colorspace_settings.name=cs; IM[n]=i
    return IM[n]
class N:
    """a material, written as nodes"""
    def __init__(s,name,bsdf=True):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
        if bsdf: s.b=s.t.nodes.new('ShaderNodeBsdfPrincipled'); s.t.links.new(s.b.outputs[0],s.out.inputs[0])
    def n(s,k,inp=None,**p):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,b in p.items(): setattr(x,a,b)
        for a,b in (inp or {}).items(): s.put(x.inputs[a],b)
        return x
    def put(s,i,v):
        if hasattr(v,'is_output') and v.is_output: s.t.links.new(v,i)
        else:
            if hasattr(i.default_value,'__len__') and not hasattr(v,'__len__'): v=(v,)*len(i.default_value)
            if hasattr(i.default_value,'__len__') and len(i.default_value)==4 and len(v)==3: v=(*v,1)
            i.default_value=v
    def set(s,**k):
        for a,v in k.items(): s.put(s.b.inputs[a.replace('_',' ')],v)
        return s
    def math(s,op,a,b=0.,c=0.,clamp=False): x=s.n('Math',operation=op,use_clamp=clamp); s.put(x.inputs[0],a); s.put(x.inputs[1],b); s.put(x.inputs[2],c); return x.outputs[0]
    def mix(s,f,a,b,kind='RGBA',blend='MIX'):
        x=s.n('Mix',data_type=kind); 
        if kind=='RGBA': x.blend_type=blend; i=(6,7); o=2
        elif kind=='FLOAT': i=(2,3); o=0
        else: i=(4,5); o=1
        s.put(x.inputs[0],f); s.put(x.inputs[i[0]],a); s.put(x.inputs[i[1]],b); return x.outputs[o]
    def step(s,v,a,b,lo=0.,hi=1.): x=s.n('MapRange',interpolation_type='SMOOTHSTEP'); s.put(x.inputs[0],v); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=lo; x.inputs[4].default_value=hi; return x.outputs[0]
    def ramp(s,v,a,b,ca,cb): return s.mix(s.step(v,a,b),ca,cb)
    def obj(s): return s.n('TexCoord').outputs['Object']
    def noise(s,scale,detail=3,rough=.5,vec=None,out=0): x=s.n('TexNoise'); s.put(x.inputs['Vector'],vec if vec is not None else s.obj()); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; return x.outputs[out]
    def bump(s,h,dist,k=1.,n=None): x=s.n('Bump'); x.inputs['Strength'].default_value=k; x.inputs['Distance'].default_value=dist; s.put(x.inputs['Height'],h); 
    def bumps(s,*l):
        """l: (height, millimetres); heights are 0..1"""
        prev=None
        for h,mm in l:
            x=s.n('Bump'); x.inputs['Strength'].default_value=1; x.inputs['Distance'].default_value=mm*.01; s.put(x.inputs['Height'],h)
            if prev: s.t.links.new(prev,x.inputs['Normal'])
            prev=x.outputs[0]
        return prev
    def box(s,tile,mm,suf='_a.png'): mp=s.n('Mapping'); s.put(mp.inputs[0],s.obj()); mp.inputs['Scale'].default_value=(100/mm,)*3; t=s.n('TexImage',projection='BOX',projection_blend=.25); t.image=img(tile+suf); s.t.links.new(mp.outputs[0],t.inputs[0]); return t.outputs[0]
    def uvt(s,tile,uv,sx,sy,off=(0,0),suf='_a.png',**k): c=s.n('UVMap',uv_map=uv); mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(1/sx,1/sy,1); mp.inputs['Location'].default_value=(off[0]/sx,off[1]/sy,0); s.t.links.new(c.outputs[0],mp.inputs[0]); a=s.n('TexImage',**k); a.image=img(tile+suf); s.t.links.new(mp.outputs[0],a.inputs[0]); return a.outputs[0]
    def nmap(s,col,uv,k): x=s.n('NormalMap',uv_map=uv); x.inputs['Strength'].default_value=k; s.t.links.new(col,x.inputs['Color']); return x.outputs[0]
    def attr(s,n): return s.n('Attribute',attribute_name=n).outputs['Fac']
    def sep(s,v): x=s.n('SeparateXYZ'); s.put(x.inputs[0],v); return x.outputs
def emit(name,c,k=1.,lamp=True):
    """lamp=False: a light that is only looked at; nothing is lit by it on purpose, which keeps the frame clean and quick"""
    m=N(name,False); e=m.n('Emission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=k; m.t.links.new(e.outputs[0],m.out.inputs[0]); m.m.cycles.emission_sampling='AUTO' if lamp else 'NONE'; return m.m
# ---------------------------------------------------------------- the shoe
def wetmask(m,z0=.02,z1=.62):
    """how wet a point is: soaked at the ground, specks further up"""
    z=m.attr('rz'); low=m.step(z,z1,z0); n=m.noise(9,4,.6); sp=m.noise(46,2,.5); a=m.math('MULTIPLY',low,m.step(n,.30,.62)); return m.math('MAXIMUM',a,m.math('MULTIPLY',m.math('MULTIPLY',m.step(sp,.60,.70),m.step(z,1.5,.3)),.20),clamp=True)
def foam():
    m=N('foam'); a=m.box('foam',26); f=m.noise(210,2,.6); big=m.noise(14,3,.55); wet=wetmask(m); col=m.ramp(a,0,1,(.60,.565,.50),(.735,.695,.625)); col=m.mix(m.math('MULTIPLY',m.step(big,.45,.75),.10),col,(.50,.46,.40)); col=m.mix(m.math('MULTIPLY',wet,.42),col,(.30,.28,.245)); g=m.attr('rz'); lowz=m.step(g,.62,.05); sp1=m.step(m.noise(38,4,.62),.56,.66); sp2=m.step(m.noise(150,2,.5),.60,.68); st=m.step(m.noise(7,4,.7,m.n('Mapping',{0:m.obj(),'Scale':(3.2,3.2,.5)}).outputs[0]),.50,.72); dirt=m.math('MULTIPLY',lowz,m.math('MAXIMUM',m.math('MULTIPLY',sp1,.55),m.math('MAXIMUM',m.math('MULTIPLY',sp2,.62),m.math('MULTIPLY',st,.30))),clamp=True); col=m.mix(dirt,col,(.060,.050,.040)); m.set(Base_Color=col,Roughness=m.mix(wet,.50,.22,'FLOAT'),Subsurface_Weight=.55,Subsurface_Scale=.018,IOR=1.5,Coat_Weight=m.math('MULTIPLY',wet,.85),Coat_Roughness=.05,Coat_IOR=1.33)
    m.b.inputs['Subsurface Radius'].default_value=(1,.70,.46); m.set(Normal=m.bumps((a,.055),(f,.022),(big,.12))); return m.m
def shell():
    m=N('shell'); nM,aM=m.uvt('mesh','uv',4.96,5.04,suf='_n.png'),m.uvt('mesh','uv',4.96,5.04); nK,aK=m.uvt('knit','uv',5,5,suf='_n.png'),m.uvt('knit','uv',5,5); u=m.n('UVMap',uv_map='uv2'); mp=m.n('Mapping'); mp.inputs['Scale'].default_value=(1,-1,1); mp.inputs['Location'].default_value=(0,1,0); m.t.links.new(u.outputs[0],mp.inputs[0]); z=m.n('TexImage',extension='EXTEND'); z.image=img('zone.png'); m.t.links.new(mp.outputs[0],z.inputs[0]); s=m.n('SeparateColor'); m.t.links.new(z.outputs[0],s.inputs[0]); film,navy,pad=s.outputs
    fz=m.noise(160,3,.6); yarn=m.ramp(aM,.15,.95,(.26,.258,.26),(.50,.498,.50)); hole=m.ramp(aM,.05,.18,(.022,.022,.024),yarn); fil=m.ramp(aM,.05,.16,(.44,.437,.436),(.60,.597,.596)); c1=m.mix(m.step(film,.49,.51),hole,fil); kn=m.ramp(aK,0,1,(.006,.008,.013),(.019,.023,.036)); c2=m.mix(m.step(navy,.495,.505),c1,kn); inner=m.ramp(aK,0,1,(.008,.010,.015),(.020,.023,.033)); c3=m.mix(m.step(m.attr('misc'),.45,.55),c2,inner); wet=wetmask(m,.45,1.05); c3=m.mix(m.math('MULTIPLY',wet,.55),c3,m.mix(1.,c3,(.38,.38,.40),blend='MULTIPLY'))
    q=m.math('GREATER_THAN',navy,.5); nn=m.mix(q,m.nmap(nM,'uv',1.0),m.nmap(nK,'uv',1.0),'VECTOR'); fm=m.step(film,.49,.51); r=m.mix(q,m.mix(fm,.82,.40,'FLOAT'),.86,'FLOAT'); m.set(Base_Color=c3,Roughness=m.mix(wet,r,.34,'FLOAT'),Sheen_Weight=m.mix(fm,.35,.05,'FLOAT'),Sheen_Roughness=.45,Specular_IOR_Level=.45,Normal=nn); return m.m
def simple(name,col,rough,tile=None,mm=9,k=.05,wet=False,**x):
    m=N(name); m.set(Base_Color=col,Roughness=rough,**x); l=[(m.noise(240,2,.6),.015)]
    if tile: l.insert(0,(m.box(tile,mm),k))
    if wet: w=wetmask(m); m.set(Coat_Weight=m.math('MULTIPLY',w,.9),Coat_Roughness=.04,Coat_IOR=1.33)
    m.set(Normal=m.bumps(*l)); return m.m
def lace(col,name): m=N(name); a=m.uvt('lace','uv',5.2,5.2,(0,2.6)); m.set(Base_Color=m.ramp(a,0,.75,tuple(c*.5 for c in col),col),Roughness=.8,Sheen_Weight=.3,Normal=m.nmap(m.uvt('lace','uv',5.2,5.2,(0,2.6),'_n.png'),'uv',.95)); return m.m
def carbon(name): m=N(name); a=m.box('carbon',8); m.set(Base_Color=(.011,.011,.0115),Roughness=.32,Coat_Weight=1.,Coat_Roughness=.045,IOR=2.0,Normal=m.bumps((a,.05))); return m.m
def rubber(): m=N('rubber'); a=m.box('rubber',9); m.set(Base_Color=(.017,.0175,.019),Roughness=.42,Coat_Weight=.8,Coat_Roughness=.08,Coat_IOR=1.33,Normal=m.bumps((a,.07),(m.noise(120,2,.6),.02))); return m.m
def soleB(x): h=np.maximum(0,62-x)/62; t=np.maximum(0,x-206)/99; return 40*h**2.55+57*t**2.05+3*np.exp(-((x-136)/20)**2)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def deform(p,give=0.,x0=150.,w=70.,flat=0.,toe=0.):
    """mm of give under the load, its centre and width; flat: the rocker pressed onto the road; toe: the front bent up, radians"""
    p=p.copy(); x,y,z=p.T; b=soleB(x); top=41+(34-41)*ss(40,190,x)+np.maximum(0,x-200)*.19; f=np.clip((z-b)/(top-b),0,1); g=give*np.exp(-((x-x0)/w)**2); s=f*(1+.35*(1-f)); fl=flat*np.exp(-((x-x0)/(w*1.1))**2)*np.minimum(b,9)*(1-f); bl=g*.30*4*f*(1-f)*(z<=top+20); y=y+np.sign(y)*bl*ss(4,40,np.abs(y)); z=z-g*np.minimum(s,1)-fl
    if toe: a=toe*ss(198,262,x)*1.; px=205.; dx=x-px; k=dx>0; ca,sa=np.cos(a),np.sin(a); z0=20.; X=np.where(k,px+dx*ca-(z-z0)*sa*(dx>0),x); Z=np.where(k,z0+dx*sa+(z-z0)*ca,z); x,z=X,Z
    return np.stack([x,y,z],1)
MAT={}
def shoemats():
    if MAT: return MAT
    F=foam(); MAT.update(lower=F,upper=F,insole=simple('insole',(.020,.023,.033),.86),trim=carbon('trim'),rubber=rubber(),plate=carbon('plate'),shell=shell(),tongue=simple('tongue',(.50,.49,.475),.6,'foam',13,.05),cagel=simple('tpu',(.43,.056,.014),.36,'foam',7.5,.03,wet=True),lace=lace((.66,.64,.60),'lace'),tab=lace((.42,.055,.014),'tab'),sock=simple('sock',(.012,.014,.02),.9)); MAT['cagem']=MAT['cagel']; MAT['tip']=MAT['cagel']; return MAT
def raw(k):
    M=json.load(open(RAW+'meta.json'))[k]; rd=lambda e,t,c: np.fromfile(RAW+k+e,t).reshape(-1,c); d=dict(v=rd('.v',np.float32,3),n=rd('.n',np.float32,3),f=rd('.f',np.uint32,3),a=rd('.a',np.uint8,4)); d['uv']=rd('.uv',np.float32,2) if M.get('uv') else None; d['uv2']=rd('.uv2',np.float32,2) if M.get('uv2') else None; return d
RAWS={}
def shoe(parts=('lower','upper','insole','trim','rubber','plate','shell','tongue','cagel','cagem','lace','tab','sock'),bow=True,name='shoe',**D):
    """one shoe under an empty; D: how it is pressed"""
    M=shoemats(); piv=link(bpy.data.objects.new(name,None)); P={}
    for k in parts:
        if k not in RAWS: RAWS[k]=raw(k)
        d=RAWS[k]; v=deform(d['v'],**D) if D else d['v']; P[k]=mesh(name+'_'+k,v*.01,d['f'],d['uv'],d['uv2'],None if D else d['n'],{'misc':d['a'][:,3]/255.} if k=='shell' else None,M[k],piv)
    if bow:
        b=json.load(open(ROOT+'out/bow.json')); v=np.array(b['pos']).reshape(-1,3); dz=0
        if D: a=np.array([[129.6,0,70.]]); dz=deform(a,**D)[0,2]-70.
        v[:,2]+=dz; P['bow']=mesh(name+'_bow',v*.01,np.array(b['ix']).reshape(-1,3),np.array(b['uv']).reshape(-1,2),None,np.array(b['nor']).reshape(-1,3),None,M['lace'],piv)
        for i,t in enumerate(b['tips']):
            bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.0165,depth=.13); o=bpy.context.object; o.parent=piv; o.location=Vector(t['p'])*.01+Vector((0,0,dz*.01)); q=t['q']; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Quaternion((q[3],q[0],q[1],q[2]))@Quaternion((1,0,0),math.pi/2); o.data.materials.append(M['tip']); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return piv,P
# ---------------------------------------------------------------- light and camera
def world(top,mid,low,k=1.):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); q=t.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value=1; q.inputs[2].default_value=-1; t.links.new(g.outputs['Incoming'],s.inputs[0]); t.links.new(s.outputs[2],q.inputs[0]); t.links.new(q.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*low,1); e[1].color=(*top,1); m=e.new(.5); m.color=(*mid,1); t.links.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; t.links.new(b.outputs[0],o.inputs[0]); return w
def aim(o,p,at): o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(at)-Vector(p)).to_track_quat('-Z','Y'); return o
def area(p,at,w,h,c,k,cam=False,spread=180): l=bpy.data.lights.new('area','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.color=c; l.energy=k; l.spread=math.radians(spread); o=aim(link(bpy.data.objects.new('area',l)),p,at); o.visible_camera=cam; return o
def spot(p,at,c,k,ang=40,blend=.5,r=.1): l=bpy.data.lights.new('spot','SPOT'); l.color=c; l.energy=k; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=aim(link(bpy.data.objects.new('spot',l)),p,at); return o
def glow(p,at,r,c,k,gloss=True):
    """a lamp in wet air: bright in the middle, no edge; the camera itself never sees it"""
    n=48; th=np.linspace(0,2*np.pi,n,endpoint=False); v=np.r_[[[0,0,0]],np.c_[np.cos(th)*r,np.sin(th)*r,th*0]]; f=np.array([(0,i+1,(i+1)%n+1) for i in range(n)]); m=N('glow',False); q=m.sep(m.obj()); d=m.math('MULTIPLY_ADD',q[0],q[0],m.math('MULTIPLY',q[1],q[1])); e=m.n('Emission'); e.inputs[0].default_value=(*c,1); m.put(e.inputs[1],m.math('MULTIPLY',m.math('EXPONENT',m.math('MULTIPLY',d,-5.2/(r*r))),k)); m.t.links.new(e.outputs[0],m.out.inputs[0]); o=mesh('glow',v,f,mat=m.m,smooth=False); aim(o,p,at); o.visible_camera=False; o.visible_shadow=False; o.visible_glossy=gloss; return o
def ball(p,r,c,k,seg=24): bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=p); o=bpy.context.object; o.data.materials.append(emit('ball',c,k,False)); return o
def camera(p,at,lens=75,f=4.,focus=None,roll=0.,blades=0,ratio=1.):
    """lens in mm on a 36 mm frame, f as on a real camera: the stage is ten times smaller than Blender thinks"""
    c=bpy.data.cameras.new('cam'); o=aim(link(bpy.data.objects.new('cam',c)),p,at); sc.camera=o; c.lens=lens; c.sensor_width=36; c.clip_start=.05; c.clip_end=3000; c.dof.use_dof=f is not None
    if roll: o.rotation_quaternion=o.rotation_quaternion@Quaternion((0,0,1),roll)
    if f: v=(Vector(at)-Vector(p)).normalized(); c.dof.aperture_fstop=f*.1; c.dof.focus_distance=(Vector(focus if focus is not None else at)-Vector(p)).dot(v); c.dof.aperture_blades=blades; c.dof.aperture_ratio=ratio; c.dof.aperture_rotation=.3
    return o
def render(path): sc.render.filepath=path; bpy.ops.render.render(write_still=True); log('rendered',path)
