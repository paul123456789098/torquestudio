# Vera, the film: set, paper, cloth, lamps, lens. runs in blender on the mac and in bpy here
import bpy,os,sys,math,time,json
import numpy as np
from mathutils import Vector,Matrix
MAC=sys.platform=='darwin'
GEO=os.path.expanduser('~/claude-blend/assets/re_vera/film/data') if MAC else '/home/claude/film/geo'
TEX=GEO if MAC else '/home/claude/film/tex'
def srgb(h,k=1.):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)*k for x in c)
def kelvin(T):
    t=T/100.; r=255 if t<=66 else 329.7*(t-60)**-.1332; g=99.47*math.log(t)-161.12 if t<=66 else 288.12*(t-60)**-.0755; b=255 if t>=66 else (0 if t<=19 else 138.52*math.log(t-10)-305.04); c=[min(255,max(0,q))/255 for q in (r,g,b)]; c=[q**2.2 for q in c]; m=max(c); return tuple(q/m for q in c)
def start(w,h,spp,denoise=True,bounces=9,transparent=False,passes=()):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles
    if MAC:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        c.device='GPU'
    else: c.device='CPU'; sc.render.threads_mode='FIXED'; sc.render.threads=2
    c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.015; c.use_denoising=denoise; c.denoiser='OPENIMAGEDENOISE'
    if MAC:
        try: c.denoising_use_gpu=True
        except Exception as e: print(e)
    c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    c.max_bounces=bounces; c.diffuse_bounces=bounces-1; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6.; c.blur_glossy=.5; c.use_light_tree=True
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100; sc.render.film_transparent=transparent; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.4
    sc.view_settings.view_transform='Raw' if 'Raw' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else sc.view_settings.view_transform
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1); sc.render.use_persistent_data=True
    return sc
def link(o): bpy.context.scene.collection.objects.link(o); return o
def rawmesh(name,V,T,U=None,A=None,mats=(),mi=None,smooth=True):
    me=bpy.data.meshes.new(name); V=np.asarray(V,np.float32); T=np.asarray(T,np.int32); k=T.shape[1]
    me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(T.size); me.loops.foreach_set('vertex_index',T.ravel()); me.polygons.add(len(T)); me.polygons.foreach_set('loop_start',np.arange(0,T.size,k,dtype=np.int32))
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(T),bool))
    if U is not None: a=me.attributes.new('uv0','FLOAT2','POINT'); a.data.foreach_set('vector',np.asarray(U,np.float32).ravel())
    if A is not None: a=me.attributes.new('info','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.asarray(A,np.float32).ravel())
    for m in mats: me.materials.append(m)
    me.update(calc_edges=False); return link(bpy.data.objects.new(name,me))
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.n('OutputMaterial')
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def set(s,node,**k):
        for a,v in k.items():
            i=node.inputs[a.replace('_',' ')]
            if hasattr(v,'is_linked'): s.t.links.new(v,i)
            else: i.default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 and i.type=='RGBA' else v
        return node
    def l(s,a,b): s.t.links.new(a,b); return a
    def math(s,op,a,b=None,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'is_linked'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=v
        return x.outputs[0]
    def mix(s,f,a,b,bt='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=bt)
        for i,v in ((0,f),(6,a),(7,b)):
            if hasattr(v,'is_linked'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 else v
        return x.outputs[2]
    def noise(s,vec,scale,detail=4,rough=.55,dim='3D',dist=0.):
        x=s.n('TexNoise',noise_dimensions=dim); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist
        if vec is not None: s.l(vec,x.inputs['Vector'])
        return x.outputs[0]
    def ramp(s,f,stops,interp='LINEAR'):
        x=s.n('ValToRGB'); r=x.color_ramp; r.interpolation=interp
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; e.color=((c,)*3+(1,)) if isinstance(c,(int,float)) else ((*c,1) if len(c)==3 else c)
        s.l(f,x.inputs[0]); return x.outputs[0]
    def vec(s,x=0.,y=0.,z=0.):
        c=s.n('CombineXYZ')
        for i,v in enumerate((x,y,z)):
            if hasattr(v,'is_linked'): s.l(v,c.inputs[i])
            else: c.inputs[i].default_value=v
        return c.outputs[0]
    def sep(s,v): x=s.n('SeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def scale(s,v,k):
        x=s.n('VectorMath',operation='MULTIPLY'); s.l(v,x.inputs[0]); x.inputs[1].default_value=(k,k,k) if isinstance(k,(int,float)) else k; return x.outputs[0]
    def bump(s,h,strength,dist,normal=None):
        x=s.n('Bump'); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist; s.l(h,x.inputs['Height'])
        if normal is not None: s.l(normal,x.inputs['Normal'])
        return x.outputs[0]
    def attr(s,name): return s.n('Attribute',attribute_name=name)
    def img(s,path,vec,nc=False,ext='REPEAT'):
        im=bpy.data.images.load(path,check_existing=True)
        if nc: im.colorspace_settings.name='Non-Color'
        x=s.n('TexImage',image=im,extension=ext,interpolation='Cubic'); s.l(vec,x.inputs[0]); return x
    def end(s,sh,disp=None): s.l(sh,s.out.inputs[0]); return s.m
# ---------------------------------------------------------------- materials
TONE=[(.735,.675,.555),(.71,.675,.595),(.74,.655,.50),(.77,.735,.65),(.69,.60,.46),(.745,.705,.61),(.75,.69,.575),(.72,.67,.56)]
CLOTH=[srgb('#1f3f78'),srgb('#23262d'),srgb('#23483c'),srgb('#5d7183'),srgb('#26272c'),srgb('#7a2a2f'),srgb('#2a4a68'),srgb('#3b2a24')]
def pick(s,f,L):
    """a colour per volume"""
    x=s.n('ValToRGB'); r=x.color_ramp; r.interpolation='CONSTANT'
    while len(r.elements)<len(L): r.elements.new(.5)
    for i,(e,c) in enumerate(zip(r.elements,L)): e.position=i/len(L); e.color=(*c,1)
    s.l(s.math('MULTIPLY_ADD',f,1./len(L),.02),x.inputs[0]); return x.outputs[0]
def paper(name='paper',prn=None,cm=16.,trans=.28,fresh=1.):
    s=N(name); a=s.attr('info'); c=s.sep(a.outputs['Color']); lid,kind,vol=c[0],c[1],c[2]; gid=a.outputs['Alpha']; uv=s.attr('uv0').outputs['Vector']; q=s.sep(uv); tone=pick(s,vol,TONE); P=s.n('TexCoord').outputs['Object']
    # broad ageing that lives in the block, not in the leaf
    age=s.noise(P,.55,5,.6); spot=s.noise(P,2.3,4,.7); tone=s.mix(1.,tone,s.ramp(age,[(.28,(.80,.74,.62)),(.55,(1.,1.,1.)),(.8,(1.04,1.03,1.01))]),'MULTIPLY')
    lf=s.ramp(lid,[(0.,(.74,.70,.63)),(.18,(.90,.875,.83)),(.55,(1.,.99,.965)),(1.,(1.07,1.06,1.05))]); gf=s.ramp(gid,[(0.,(.83,.80,.75)),(.4,(.96,.95,.93)),(1.,(1.05,1.05,1.05))]); body=s.mix(1.,s.mix(1.,tone,lf,'MULTIPLY'),gf,'MULTIPLY')
    # rim: fibres along the leaf, dirt that got into the gaps, singed and rubbed places
    fb=s.noise(s.vec(s.math('MULTIPLY_ADD',q[0],14.,s.math('MULTIPLY',lid,310.)),s.math('MULTIPLY_ADD',q[1],1.6,s.math('MULTIPLY',lid,77.)),0.),1.,5,.65,'2D')
    rim=s.mix(1.,body,s.ramp(fb,[(.25,(.66,.62,.55)),(.5,(.95,.93,.90)),(.75,(1.10,1.09,1.07))]),'MULTIPLY'); rim=s.mix(s.ramp(spot,[(.52,0.),(.75,.42)]),rim,(.36,.27,.17))
    old=s.mix(1.,rim,(.80,.74,.64),'MULTIPLY'); old=s.mix(s.ramp(s.noise(P,1.1,6,.7),[(.45,0.),(.8,.5)]),old,(.30,.25,.20))
    face=body; fib=s.noise(uv,42.,6,.72); face=s.mix(1.,face,s.ramp(fib,[(.2,(.90,.885,.86)),(.8,(1.05,1.045,1.04))]),'MULTIPLY')
    if prn:
        off=s.vec(s.math('MULTIPLY',lid,37.),s.math('MULTIPLY',lid,91.),0.); ad=s.n('VectorMath',operation='ADD'); s.l(s.scale(uv,1./cm),ad.inputs[0]); s.l(off,ad.inputs[1]); tx=s.img(prn,ad.outputs[0]).outputs[0]; face=s.mix(1.,face,tx,'MULTIPLY')
    fox=s.noise(s.vec(q[0],q[1],s.math('MULTIPLY',lid,40.)),1.9,5,.7); face=s.mix(s.ramp(fox,[(.62,0.),(.80,.45)]),face,(.42,.27,.13))
    isrim=s.math('MULTIPLY',s.math('GREATER_THAN',kind,.5),s.math('LESS_THAN',kind,1.5)); istrim=s.math('GREATER_THAN',kind,5.5); col=s.mix(istrim,s.mix(isrim,face,rim),old); edge=s.math('ADD',isrim,istrim,clamp=True)
    nb=s.bump(s.math('ADD',s.math('MULTIPLY',fb,edge),s.math('MULTIPLY',fib,.35)),.55,.006)
    d=s.set(s.n('BsdfDiffuse'),Color=col,Roughness=.6,Normal=nb); tr=s.set(s.n('BsdfTranslucent'),Color=s.mix(1.,col,(1.,.90,.74),'MULTIPLY'),Normal=nb); gl=s.set(s.n('BsdfAnisotropic'),Color=(1.,.98,.95),Roughness=.55,Normal=nb)
    m1=s.n('MixShader'); s.l(s.math('MULTIPLY_ADD',edge,-trans*.6,trans),m1.inputs[0]); s.l(d.outputs[0],m1.inputs[1]); s.l(tr.outputs[0],m1.inputs[2]); m2=s.n('MixShader'); m2.inputs[0].default_value=.022; s.l(m1.outputs[0],m2.inputs[1]); s.l(gl.outputs[0],m2.inputs[2]); return s.end(m2.outputs[0])
def board(name='board'):
    s=N(name); a=s.attr('info'); vol=s.sep(a.outputs['Color'])[2]; uv=s.attr('uv0').outputs['Vector']; q=s.sep(uv); P=s.n('TexCoord').outputs['Object']; n1=s.noise(s.vec(s.math('MULTIPLY',q[0],3.),s.math('MULTIPLY',q[1],9.),0.),1.,7,.72); n2=s.noise(P,26.,4,.7)
    c=s.ramp(n1,[(.25,(.16,.125,.085)),(.5,(.33,.265,.185)),(.75,(.48,.40,.29))]); c=s.mix(1.,c,s.ramp(n2,[(.2,.72),(.8,1.15)]),'MULTIPLY'); e=s.math('MAXIMUM',s.math('GREATER_THAN',q[1],.925),s.math('LESS_THAN',q[1],.075)); c=s.mix(e,c,pick(s,vol,[tuple(min(1,x*1.5+.02) for x in k) for k in CLOTH]))
    b=s.set(s.n('BsdfDiffuse'),Color=c,Roughness=.7,Normal=s.bump(s.math('ADD',n1,s.math('MULTIPLY',n2,.5)),.9,.05)); return s.end(b.outputs[0])
def weave(s,vec,pitch):
    v=s.scale(vec,1./pitch); w=s.noise(vec,2.6,3); w2=s.noise(vec,.7,3); ad=s.n('VectorMath',operation='ADD'); s.l(v,ad.inputs[0]); s.l(s.vec(s.math('MULTIPLY',w,1.6),s.math('MULTIPLY',w2,-2.4),0.),ad.inputs[1]); q=s.sep(ad.outputs[0]); x,y=q[0],q[1]
    sx=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',x,math.pi))); sy=s.math('ABSOLUTE',s.math('SINE',s.math('MULTIPLY',y,math.pi))); par=s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',s.math('ADD',s.math('FLOOR',x),s.math('FLOOR',y)),.5)),2.)
    a=s.math('MULTIPLY',sx,s.math('MULTIPLY_ADD',sy,.55,.45)); b=s.math('MULTIPLY',sy,s.math('MULTIPLY_ADD',sx,.55,.45)); h=s.math('ADD',s.math('MULTIPLY',a,par),s.math('MULTIPLY',b,s.math('SUBTRACT',1.,par)))
    # every yarn has its own thickness
    yx=s.noise(s.vec(s.math('MULTIPLY',x,.9),s.math('MULTIPLY',y,.03),0.),1.,2,.5,'2D'); yy=s.noise(s.vec(s.math('MULTIPLY',x,.03),s.math('MULTIPLY',y,.9),5.),1.,2,.5,'2D'); yarn=s.math('ADD',s.math('MULTIPLY',yx,par),s.math('MULTIPLY',yy,s.math('SUBTRACT',1.,par)))
    return s.math('MULTIPLY',h,s.math('MULTIPLY_ADD',yarn,.9,.5)),yarn
def cloth(name,col,pitch=.05,byvol=False,sheen=.35,bumpk=.8,wear=.3,attr='uv0',stamp=None,rough=.85,dust=.12,soft=1.,ink=None,metal=False):
    """soft: how much of the weave is seen, 1 coarse buckram, .2 a fine smooth cloth. ink: the stamp is solid colour that always reads, metal: with a sheen on it"""
    q_=lambda v:tuple(1-(1-x)*soft for x in v)
    s=N(name); uv=s.attr(attr).outputs['Vector']; h,yarn=weave(s,uv,pitch); P=s.n('TexCoord').outputs['Object']; base=pick(s,s.sep(s.attr('info').outputs['Color'])[2],CLOTH) if byvol else col
    dk=s.mix(1.,base,q_((.45,.45,.47)),'MULTIPLY'); lt=s.mix(1.,base,q_((1.45,1.45,1.42)),'MULTIPLY'); c=s.mix(s.math('MULTIPLY',h,s.math('MULTIPLY_ADD',yarn,.8,.6),clamp=True),dk,lt)
    pt=s.ramp(s.n('NewGeometry').outputs['Pointiness'],[(.505,0.),(.60,1.)]); nw=s.noise(P,1.3,6,.68); w=s.math('MULTIPLY',pt,s.ramp(nw,[(.38,0.),(.62,1.)])); c=s.mix(s.math('MULTIPLY',w,wear),c,s.mix(.6,base,(.62,.58,.52))); c=s.mix(s.ramp(s.noise(P,.35,6,.62),[(.35,0.),(.85,dust)]),c,(.60,.58,.55))
    st=s.ramp(s.noise(P,.18,5,.6),[(.35,q_((.86,.86,.88))),(.65,q_((1.06,1.06,1.05)))]); c=s.mix(1.,c,st,'MULTIPLY'); nb=s.bump(h,bumpk*soft,pitch*.45)
    p=s.set(s.n('BsdfPrincipled'),Base_Color=c,Roughness=rough,Normal=nb); p.inputs['Specular IOR Level'].default_value=.25; p.inputs['Sheen Weight'].default_value=sheen; p.inputs['Sheen Roughness'].default_value=.4; p.inputs['Sheen Tint'].default_value=(.75,.86,1.,1)
    if stamp and ink is not None:
        t=s.img(stamp,s.attr('st').outputs['Vector'],True,'CLIP').outputs[0]; nt=s.bump(s.math('MULTIPLY_ADD',h,.12*soft,s.math('MULTIPLY',t,-1.)),.35,.012); d=s.set(s.n('BsdfDiffuse'),Color=ink,Roughness=.4,Normal=nt); m=s.n('MixShader')
        if metal: g=s.set(s.n('BsdfAnisotropic'),Color=tuple(min(1.,x*1.15) for x in ink),Roughness=.34,Normal=nt); k=s.n('MixShader'); k.inputs[0].default_value=.38; s.l(d.outputs[0],k.inputs[1]); s.l(g.outputs[0],k.inputs[2]); d=k
        s.l(t,m.inputs[0]); s.l(p.outputs[0],m.inputs[1]); s.l(d.outputs[0],m.inputs[2]); return s.end(m.outputs[0])
    if stamp:
        t=s.img(stamp,s.attr('st').outputs['Vector'],True,'CLIP').outputs[0]; rub=s.ramp(s.math('MULTIPLY_ADD',h,-.5,s.noise(P,3.,6,.75)),[(.12,1.),(.30,.12)]) ; k=s.math('MULTIPLY',t,s.ramp(s.math('ADD',s.noise(P,2.2,6,.72),s.math('MULTIPLY',h,.35)),[(.50,.25),(.66,1.)]))
        g=s.set(s.n('BsdfAnisotropic'),Color=(.93,.70,.36),Roughness=.30,Normal=s.bump(s.math('MULTIPLY_ADD',h,.45,s.math('MULTIPLY',t,-1.6)),.7,.02)); m=s.n('MixShader'); s.l(k,m.inputs[0]); s.l(p.outputs[0],m.inputs[1]); s.l(g.outputs[0],m.inputs[2]); return s.end(m.outputs[0])
    return s.end(p.outputs[0])
def emit(name,col,k,seen=None):
    """seen: strength the lens gets, so that the tube keeps its colour while it lights the room"""
    s=N(name); e=s.n('Emission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k
    if seen is not None: lp=s.n('LightPath').outputs['Is Camera Ray']; s.l(s.math('MULTIPLY_ADD',lp,seen-k,k),e.inputs[1])
    return s.end(e.outputs[0])
def plain(name,col,rough=.5,metal=0.,spec=.5,bumpn=None):
    s=N(name); p=s.set(s.n('BsdfPrincipled'),Base_Color=(*col,1),Roughness=rough,Metallic=metal); p.inputs['Specular IOR Level'].default_value=spec
    if bumpn: s.l(s.bump(s.noise(s.n('TexCoord').outputs['Object'],bumpn[0],6,.6),bumpn[1],bumpn[2]),p.inputs['Normal'])
    return s.end(p.outputs[0])
def steel(name='steel',rough=.24):
    s=N(name); P=s.n('TexCoord').outputs['Object']; q=s.sep(P); br=s.noise(s.vec(s.math('MULTIPLY',q[0],1.2),s.math('MULTIPLY',q[1],70.),s.math('MULTIPLY',q[2],70.)),1.,4,.6); sm=s.noise(P,1.6,6,.7); r=s.math('ADD',s.math('MULTIPLY_ADD',br,.16,rough-.08),s.ramp(sm,[(.45,0.),(.75,.22)]))
    p=s.set(s.n('BsdfPrincipled'),Base_Color=(.60,.61,.63,1),Roughness=r,Metallic=1.,Normal=s.bump(br,.12,.004)); return s.end(p.outputs[0])
# ---------------------------------------------------------------- things
def unpack(path):
    f=np.load(path); un=lambda b:b[0].astype(np.int32)|(b[1].astype(np.int32)<<8); cs=lambda b:np.cumsum(un(b).astype(np.int64)); w=lambda a:((a+32768)%65536-32768); V=np.stack([w(cs(f[k])) for k in 'xyz'],1).astype(np.float32)/2048; V[:,2]=np.where(V[:,2]<-.5,V[:,2]+32,V[:,2]); U=np.stack([w(cs(f[k])) for k in 'uv'],1).astype(np.float32)/512
    d=(un(f['tl'])|(f['th'].astype(np.int64)<<16)); d=np.where(d>=2**31,d-2**32,d); T=np.cumsum(d).reshape(-1,3).astype(np.int32); A=np.stack([f['lid']/65535.,f['kind'],f['vol'],f['gid']/255.],1).astype(np.float32); return V,T,U,A
def carved(file,mp,mb,mc,only=None):
    V,T,U,A=unpack(GEO+'/'+file); k=A[T[:,0],1]; mi=np.where(k==3,1,np.where((k==4)|(k==5),2,0)); return rawmesh('block',V,T,U,A,(mp,mb,mc),mi)
def cloth_sheet(file,mat,sub=1):
    P=np.load(GEO+'/'+file).astype(np.float32); ny,nx=P.shape[:2]; I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); V=P.reshape(-1,3); return rawmesh('drape',V,F,V[:,:2],None,(mat,))
def spine(v,mat,front=-7.7,bulge=.62,n=60):
    """rounded back of the bottom volume with joints; st = stamping coordinates 0..1 over the flat back"""
    t,W=v['t'],v['W']; z=lambda q:q; prof=[(front+1.15,t+.012),(front+.72,t+.012),(front+.50,t-.03),(front+.36,t-.115),(front+.22,t-.10),(front+.10,t-.02),(front-.02,t+.015)]; c=t/2; R=((t/2+.02)**2+bulge**2)/(2*bulge); a0=math.asin(min(1,(t/2+.02)/R)); arc=[(front-.02+R*math.cos(a0)-R*math.cos(a),c+R*math.sin(a)) for a in np.linspace(a0,-a0,46)]
    low=[(p[0],t-p[1]) for p in prof[::-1]]; pr=np.array(prof+arc[1:-1]+low); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]); i0,i1=len(prof)-1,len(prof)+44; xs=np.linspace(-W/2-.02,W/2+.02,n*4); m=len(pr); V=[];U=[];S=[]
    for x in xs:
        e=1-np.clip((W/2+.02-abs(x))/.25,0,1); k=.06*e*e; wv=.010*np.sin(x*2.1)+.008*np.sin(x*5.3+1)
        for j,(y,zz) in enumerate(pr): V.append((x,y+k+wv*(i0<=j<=i1),zz)); U.append((x,d[j])); S.append(((x+W/2)/W,1-(d[j]-d[i0])/(d[i1]-d[i0])))
    q=len(xs); I=np.arange(q*m).reshape(q,m); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh('spine',V,F,U,None,(mat,)); a=o.data.attributes.new('st','FLOAT2','POINT'); a.data.foreach_set('vector',np.array(S,np.float32).ravel())
    md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.07; md.offset=-1; return o
def shavings(mat,drape,seed=4,n=90,crumbs=1500,box=((-30,24),(-30,-10)),book=(10.4,7.4,3.63)):
    """strips and crumbs of paper that the blade left behind: most lie flat, a few curl"""
    rng=np.random.default_rng(seed); D=np.load(GEO+'/'+drape).astype(np.float32); gx,gy=D[0,:,0],D[:,0,1]; Z=D[...,2]; hz=lambda x,y:float(Z[int(np.clip(np.searchsorted(gy,y),0,len(gy)-1)),int(np.clip(np.searchsorted(gx,x),0,len(gx)-1))]); V=[];F=[];U=[];A=[]; nv=0
    def strip(p,a,L,w,bend,curl,tw,lid,vol,dz,rg):
        nonlocal nv
        m=max(8,int(L/.06)); t=np.linspace(0,L,m); dt=t[1]; th=np.cumsum(np.full(m,dt)*bend*(1+.6*np.sin(t*1.7+lid*9))); ph=curl*np.clip((t-L*.45)/(L*.55),0,1)**1.5*3.2+.10*np.sin(t*2.3+lid*20)
        x=np.cumsum(np.cos(th)*np.cos(ph))*dt; y=np.cumsum(np.sin(th)*np.cos(ph))*dt; z=np.cumsum(np.sin(ph))*dt; z=np.maximum(z-z.min(),0)+dz; ww=w*(.4+.6*np.sin(np.clip(t/L*np.pi,.2,np.pi-.2))**.6)*(1+.10*np.sin(t*11+lid*40)+.06*np.sin(t*27+lid*70)); nx,ny=-np.sin(th),np.cos(th); ca,sa=math.cos(a),math.sin(a); rl=tw*np.sin(t*1.3+lid*6)
        for s in (-.5,.5):
            X=x+nx*s*ww*np.cos(rl); Y=y+ny*s*ww*np.cos(rl); zz=z+np.abs(np.sin(rl))*ww*(.5+s*np.sign(np.sin(rl)+1e-6)); V.append(np.stack([p[0]+X*ca-Y*sa,p[1]+X*sa+Y*ca,p[2]+zz],1)); U.append(np.stack([X+rg[0],Y+rg[1]],1)); A.append(np.tile([lid,0,vol,.6],(m,1)))
        i=np.arange(m-1); F.append(np.stack([nv+i,nv+i+1,nv+m+i+1,nv+m+i],1)); nv+=2*m
    for k in range(n):
        if rng.random()<.62: x=rng.normal(-14,4.2); y=rng.normal(-13.5,3.2)
        else: x=rng.uniform(*box[0]); y=rng.uniform(*box[1])
        on=abs(x)<book[0] and abs(y)<book[1]+1.3
        if on: continue
        if k%6==0: x=rng.uniform(-9.5,9.5); y=rng.uniform(-7.0,-5.6); z=book[2]
        else: z=hz(x,y)+.01
        a=rng.uniform(0,6.28); L=rng.uniform(.8,4.6); w=rng.uniform(.07,.36); c=int(rng.choice([1,1,1,2,3,5])); curl=rng.choice([0,0,.15,.4,1.])*rng.choice([1,1,.6]); bend=rng.normal()*.35; vol=rng.integers(0,6); tw=rng.uniform(0,.5); rg=rng.uniform(0,16,2)
        for q in range(c): strip((x,y,z+.01),a+q*rng.normal()*.05,L*(1-.05*q*rng.random()),w*rng.uniform(.8,1.),bend,curl*(1-.08*q),tw,float(rng.random()),vol,q*.018,rg)
    for k in range(crumbs):
        r=abs(rng.normal(0,6)); x=rng.normal(-5,9); y=-9.0-r*.9
        if rng.random()<.3: x=rng.uniform(-10,10); y=rng.uniform(-7.4,-5.6); z=book[2]
        else: z=hz(x,y)
        s=rng.lognormal(-3.1,.55); p=rng.normal(size=(4,3))*s; p[:,2]=abs(p[:,2])*.6; V.append(p+np.array([x,y,z+.006])); U.append(p[:,:2]*4); A.append(np.tile([rng.random(),0,rng.integers(0,6),.6],(4,1))); F.append(np.array([[nv,nv+1,nv+2,nv+3]])); nv+=4
    o=rawmesh('shavings',np.vstack(V),np.vstack(F),np.vstack(U),np.vstack(A),(mat,)); return o
def scalpel(ms,loc,rot,tilt=(0,0)):
    """no. 3 handle with a no. 10 blade"""
    def slab(P,t,z,name,bev,seg=3):
        n=len(P); V=[(x,y,z-t/2) for x,y in P]+[(x,y,z+t/2) for x,y in P]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); o=link(bpy.data.objects.new(name,me)); me.materials.append(ms); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(40); [setattr(p,'use_smooth',True) for p in me.polygons]
        try: o.modifiers.new('w','WEIGHTED_NORMAL')
        except Exception: pass
        return o
    t=np.linspace(0,1,40); up=np.interp(t,[0,.04,.12,.45,.62,.80,.92,1],[.18,.40,.47,.36,.39,.46,.30,.22]); L=12.2; top=[(a*L,b) for a,b in zip(t,up)]; O=top+[(x,-y) for x,y in top[::-1]]; h=slab(O,.34,0,'handle',.05)
    obs=[h]
    for k in range(11): g=slab([(8.0+k*.16,-.52),(8.07+k*.16,-.52),(8.07+k*.16,.52),(8.0+k*.16,.52)],.375,0,'rib',.015,2); obs.append(g)
    B=[(11.4,.20),(12.9,.26),(14.6,.27),(15.6,.22),(15.95,.10)]; a=np.linspace(0,1,16); B+= [(15.95-2.9*q-.15*np.sin(q*3.14),.10-.62*np.sin(q*1.45)) for q in a[1:]]; B+=[(12.6,-.30),(11.4,-.20)]; bl=slab(B,.045,0,'blade',.012,1); obs.append(bl)
    e=link(bpy.data.objects.new('scalpel',None))
    for o in obs: o.parent=e
    e.location=loc; e.rotation_euler=(tilt[0],tilt[1],rot); return e
def torus(name,R,r,loc,rot,mat,n=300,k=28):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=n,minor_segments=k,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(mat); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
# ---------------------------------------------------------------- light and lens
def area(loc,at,size,power,col,group=None,spread=math.pi,shape='RECTANGLE',vis=False):
    L=bpy.data.lights.new('a','AREA'); L.shape=shape; L.size,L.size_y=size; L.energy=power; L.color=col; L.spread=spread; o=link(bpy.data.objects.new('a',L)); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis
    if group: o.lightgroup=group
    return o
def cam(loc,at,mm=100.,f=2.8,focus=None,roll=0.,shift=(0,0),blades=9,near=.5,far=2000):
    c=bpy.data.cameras.new('cam'); c.sensor_width=36.; c.sensor_fit='HORIZONTAL'; c.lens=mm; c.clip_start=near; c.clip_end=far; o=link(bpy.data.objects.new('cam',c)); aim(o,loc,at,roll); c.shift_x,c.shift_y=shift
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f/100.; c.dof.aperture_blades=blades; c.dof.aperture_rotation=.3; c.dof.focus_distance=focus if isinstance(focus,(int,float)) else (Vector(focus or at)-Vector(loc)).dot((Vector(at)-Vector(loc)).normalized())
    bpy.context.scene.camera=o; return o
def aim(o,loc,at,roll=0.):
    o.location=loc; q=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Matrix.Rotation(roll,3,'Z').to_quaternion()
def shoot(path,multi=False,half=True):
    r=bpy.context.scene.render; r.image_settings.media_type='MULTI_LAYER_IMAGE' if multi and hasattr(r.image_settings,'media_type') else 'IMAGE'; r.image_settings.file_format='OPEN_EXR_MULTILAYER' if multi else 'OPEN_EXR'; r.image_settings.color_depth='16' if half else '32'; r.image_settings.exr_codec='DWAA' if not multi else 'ZIP'; r.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('SHOT',os.path.basename(path),'%.1fs'%(time.time()-t),flush=True)
