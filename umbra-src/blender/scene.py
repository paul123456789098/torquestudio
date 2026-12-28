# reference renders of the same set in Cycles, from the same cameras as the page
import bpy, numpy as np, json, math, os, sys, time
from mathutils import Matrix, Vector, Quaternion
A=os.environ.get('UMBRA_A') or os.path.expanduser('~/claude-blend/assets/re_umbra/'); O=os.environ.get('UMBRA_O') or os.path.expanduser('~/claude-blend/out/re_umbra/'); os.makedirs(O,exist_ok=True)
SCALE=float(os.environ.get('UMBRA_S','1')); SPP=int(os.environ.get('UMBRA_N','256')); VIEWS=os.environ.get('UMBRA_V','hero,macro,q').split(','); t0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
try:
    if not os.environ.get('UMBRA_CPU'): sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu; cgpu.enable(SPP)
    else: sc.render.engine='CYCLES'; sc.cycles.samples=SPP
except Exception as e: print('gpu',e); sc.render.engine='CYCLES'; sc.cycles.samples=SPP
sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.cycles.transparent_max_bounces=16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.render.film_transparent=False
G=np.load(A+'umbra_geo.npz')
def mesh(key,name=None):
    v=G[key+'_v']; f=G[key+'_f']; m=bpy.data.meshes.new(name or key); m.vertices.add(len(v)); m.vertices.foreach_set('co',(v*.01).astype(np.float32).ravel()); m.loops.add(len(f)*3); m.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype=np.int32)); m.polygons.foreach_set('loop_total',np.full(len(f),3,np.int32)); m.update(calc_edges=True)
    idx=f.astype(np.int64).ravel()
    for tag,k in(('uv',1.),('uv2',1.)):
        if key+'_'+tag in G.files: u=m.uv_layers.new(name=tag); u.data.foreach_set('uv',(G[key+'_'+tag][idx]*k).astype(np.float32).ravel())
    if key+'_a' in G.files: a=m.attributes.new('misc','FLOAT','POINT'); a.data.foreach_set('value',(G[key+'_a'][:,3]/255.).astype(np.float32))
    n=G[key+'_n'].astype(np.float32); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    try: m.normals_split_custom_set_from_vertices(n.tolist())
    except Exception as e: print('normals',e)
    o=bpy.data.objects.new(name or key,m); sc.collection.objects.link(o); return o
IM={}
def img(n,cs='Non-Color'):
    if n not in IM: i=bpy.data.images.load(A+n); i.colorspace_settings.name=cs; IM[n]=i
    return IM[n]
class N:
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.out=s.t.nodes.new('ShaderNodeOutputMaterial'); s.b=s.t.nodes.new('ShaderNodeBsdfPrincipled'); s.t.links.new(s.b.outputs[0],s.out.inputs[0])
    def n(s,k,**p):
        x=s.t.nodes.new(k)
        for a,b in p.items(): setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def set(s,**k):
        for a,v in k.items(): s.b.inputs[a.replace('_',' ')].default_value=v
        return s
    def tri(s,tile,mm,k,obj='Generated'):
        """box projected tile; returns normal socket, detail socket"""
        c=s.n('ShaderNodeTexCoord'); mp=s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(100/mm,)*3; s.l(c.outputs['Object'],mp.inputs[0]); r=[]
        for suf in('_n.png','_a.png'): t=s.n('ShaderNodeTexImage',projection='BOX',projection_blend=.25); t.image=img(tile+suf); s.l(mp.outputs[0],t.inputs[0]); r.append(t.outputs[0])
        # object space bump from the detail map keeps box seams quiet
        h=s.n('ShaderNodeBump'); h.inputs['Strength'].default_value=k; h.inputs['Distance'].default_value=mm*.01*.012; s.l(r[1],h.inputs['Height']); return h.outputs[0],r[1]
    def uvt(s,tile,uv,sx,sy,k,off=(0,0)):
        c=s.n('ShaderNodeUVMap',uv_map=uv); mp=s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/sx,1/sy,1); mp.inputs['Location'].default_value=(off[0]/sx,off[1]/sy,0); s.l(c.outputs[0],mp.inputs[0]); a=s.n('ShaderNodeTexImage'); a.image=img(tile+'_n.png'); s.l(mp.outputs[0],a.inputs[0]); b=s.n('ShaderNodeTexImage'); b.image=img(tile+'_a.png'); s.l(mp.outputs[0],b.inputs[0]); nm=s.n('ShaderNodeNormalMap',uv_map=uv); nm.inputs['Strength'].default_value=k; s.l(a.outputs[0],nm.inputs['Color']); return nm.outputs[0],b.outputs[0]
    def ramp(s,sock,a,b,ca,cb):
        r=s.n('ShaderNodeMapRange',data_type='FLOAT_VECTOR',interpolation_type='SMOOTHSTEP'); 
        r=s.n('ShaderNodeMix',data_type='RGBA'); q=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.l(sock,q.inputs[0]); q.inputs[1].default_value=a; q.inputs[2].default_value=b; s.l(q.outputs[0],r.inputs[0]); 
        for i,c in((6,ca),(7,cb)):
            if hasattr(c,'is_output'): s.l(c,r.inputs[i])
            else: r.inputs[i].default_value=(*c,1)
        return r.outputs[2]
def foam():
    m=N('foam'); n,h=m.tri('foam',26,.9); m.l(n,m.b.inputs['Normal']); m.l(m.ramp(h,0,1,(.717,.678,.607),(.831,.785,.704)),m.b.inputs['Base Color']); m.set(Roughness=.54,Subsurface_Weight=.75,Subsurface_Scale=.030); m.b.inputs['Subsurface Radius'].default_value=(1,.70,.46); m.b.inputs['IOR'].default_value=1.5; return m.m
def shell():
    m=N('shell'); nM,aM=m.uvt('mesh','uv',4.96,5.04,.95); nK,aK=m.uvt('knit','uv',5,5,.8); z=m.n('ShaderNodeTexImage',extension='EXTEND',interpolation='Linear'); z.image=img('zone.png'); u=m.n('ShaderNodeUVMap',uv_map='uv2'); mp=m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,-1,1); mp.inputs['Location'].default_value=(0,1,0); m.l(u.outputs[0],mp.inputs[0]); m.l(mp.outputs[0],z.inputs[0]); s=m.n('ShaderNodeSeparateColor'); m.l(z.outputs[0],s.inputs[0]); film,navy,pad=s.outputs
    yarn=m.ramp(aM,.15,.95,(.322,.321,.324),(.546,.544,.548)); hole=m.ramp(aM,.05,.16,(.05,.049,.05),yarn); fil=m.ramp(aM,.05,.16,(.50,.497,.496),(.63,.627,.626)); c1=m.ramp(film,.49,.51,hole,fil); kn=m.ramp(aK,0,1,(.009,.011,.017),(.0165,.0195,.030)); c2=m.ramp(navy,.495,.505,c1,kn); inner=m.ramp(aK,0,1,(.010,.012,.017),(.020,.023,.033)); at=m.n('ShaderNodeAttribute',attribute_name='misc'); m.l(m.ramp(at.outputs['Fac'],.45,.55,c2,inner),m.b.inputs['Base Color'])
    mx=m.n('ShaderNodeMix',data_type='VECTOR'); q=m.n('ShaderNodeMath',operation='GREATER_THAN'); m.l(navy,q.inputs[0]); q.inputs[1].default_value=.5; m.l(q.outputs[0],mx.inputs[0]); m.l(nM,mx.inputs[4]); m.l(nK,mx.inputs[5]); m.l(mx.outputs[1],m.b.inputs['Normal']); r=m.n('ShaderNodeMapRange'); m.l(film,r.inputs[0]); r.inputs[1].default_value=.49; r.inputs[2].default_value=.51; r.inputs[3].default_value=.80; r.inputs[4].default_value=.47; r2=m.n('ShaderNodeMix',data_type='FLOAT'); m.l(q.outputs[0],r2.inputs[0]); m.l(r.outputs[0],r2.inputs[2]); r2.inputs[3].default_value=.84; m.l(r2.outputs[0],m.b.inputs['Roughness']); m.set(Sheen_Weight=.10,Sheen_Roughness=.5); return m.m
def simple(name,col,rough,tile=None,mm=9,k=.4,**x):
    m=N(name); m.b.inputs['Base Color'].default_value=(*col,1); m.set(Roughness=rough,**x)
    if tile: n,h=m.tri(tile,mm,k); m.l(n,m.b.inputs['Normal'])
    return m.m
def lace(col,name):
    m=N(name); n,a=m.uvt('lace','uv',5.2,5.2,.95,(0,2.6)); m.l(n,m.b.inputs['Normal']); m.l(m.ramp(a,0,.75,tuple(c*.6 for c in col),col),m.b.inputs['Base Color']); m.set(Roughness=.78,Sheen_Weight=.15); return m.m
def carbon(name):
    m=N(name); n,a=m.tri('carbon',8,.5); m.b.inputs['Base Color'].default_value=(.012,.012,.0125,1); m.set(Roughness=.34,Coat_Weight=1.,Coat_Roughness=.05,Metallic=.0); m.b.inputs['IOR'].default_value=2.1; m.l(n,m.b.inputs['Normal']); return m.m
F=foam(); MAT=dict(lower=F,upper=F,insole=simple('insole',(.020,.023,.033),.86),trim=carbon('trim'),rubber=simple('rubber',(.022,.0225,.024),.55,'rubber',9,.6),plate=carbon('plate'),shell=shell(),tongue=simple('tongue',(.56,.553,.541),.63,'foam',13,.6,Subsurface_Weight=.2,Subsurface_Scale=.02),cagel=simple('tpu',(.43,.056,.014),.43,'foam',7.5,.2),lace=lace((.70,.68,.64),'lace'),tab=lace((.42,.055,.014),'tab')); MAT['cagem']=MAT['cagel']
shoe=[]; piv=bpy.data.objects.new('shoe',None); sc.collection.objects.link(piv)
for k in ('lower','upper','insole','trim','rubber','plate','shell','tongue','cagel','cagem','lace','tab'): o=mesh('s_'+k); o.data.materials.append(MAT[k]); o.parent=piv; shoe.append(o)
L=json.load(open(A+'letters.json')); let=[]
for p in L['place']:
    if p['w']==0: o=mesh('l_g'+p['k']); o.location.x=p['x']*.01; o.data.materials.append(F); let.append(o)
def panel(p,w,h,c,soft=.25,hot=.35,at=(0,0,0),c2=None):
    n=96; u=(np.arange(n)+.5)/n; X,Y=np.meshgrid(u,u); q=np.stack([(.5-abs(X-.5))*w,(.5-abs(Y-.5))*h]); s=min(w,h)*soft+1e-3; ss=lambda v:(lambda t:t*t*(3-2*t))(np.clip(v/s,0,1)); a=ss(q[0])*ss(q[1]); hh=1-hot*(((X-.5)*2)**2+((Y-.5)*2)**2)*.5; E=(np.asarray(c)[None,None]*(1-X[...,None])+np.asarray(c2 or c)[None,None]*X[...,None])*hh[...,None]*a[...,None]; im=bpy.data.images.new('p',n,n,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.dstack([E,np.ones((n,n))]).astype(np.float32).ravel()); im.pack()
    m=bpy.data.materials.new('panel'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); i=t.nodes.new('ShaderNodeTexImage'); i.image=im; t.links.new(i.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0])
    me=bpy.data.meshes.new('panel'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); ob=bpy.data.objects.new('panel',me); sc.collection.objects.link(ob); me.materials.append(m); P=Vector(p); ob.location=P; ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=(Vector(at)-P).to_track_quat('Z','Y'); ob.visible_camera=False; ob.visible_shadow=False; return ob
def sun(d,col,ang):
    e=max(col); l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=[c/e for c in col]; l.angle=ang; o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d).to_track_quat('Z','Y'); return o
def world(top,mid,low):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); q=t.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value=1; q.inputs[2].default_value=-1; t.links.new(g.outputs['Incoming'],s.inputs[0]); t.links.new(s.outputs[2],q.inputs[0]); t.links.new(q.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].color=(*low,1); e[1].color=(*top,1); m=e.new(.5); m.color=(*mid,1); t.links.new(r.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0])
def floor():
    me=bpy.data.meshes.new('floor'); me.from_pydata([(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('floor',me); sc.collection.objects.link(o); me.materials.append(simple('glass',(.0065,.007,.0085),.02)); return o
cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'; cam.clip_end=200
def look(p,t,fov): co.location=p; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(Vector(t)-Vector(p)).to_track_quat('-Z','Y'); cam.angle_y=math.radians(fov); cam.angle=math.radians(fov)
extra=[]
def clear():
    for o in extra: bpy.data.objects.remove(o,do_unlink=True)
    extra.clear()
def render(name,w,h): sc.render.resolution_x=int(w*SCALE); sc.render.resolution_y=int(h*SCALE); sc.render.resolution_percentage=100; sc.render.image_settings.file_format='PNG'; sc.render.filepath=O+name+'.png'; bpy.ops.render.render(write_still=True); print(name,'%.0fs'%(time.time()-t0))
CFG=json.load(open(A+'views.json')) if os.path.exists(A+'views.json') else {}
for v in VIEWS:
    c=CFG[v]; clear(); world(*c['world'])
    for p in c['panels']: extra.append(panel(**p))
    extra.append(sun(c['key'][0],c['key'][1],c['key'][2])); extra.append(sun(c['rim'][0],c['rim'][1],.35)); 
    if c.get('floor',1): extra.append(floor())
    for o in let: o.hide_render=not c.get('letters',0)
    piv.rotation_mode='QUATERNION'; piv.rotation_quaternion=Quaternion(c['q']); piv.location=c['pos']; look(c['cam'][0],c['cam'][1],c['cam'][2]); sc.view_settings.exposure=0; render('ref_'+v,c['size'][0],c['size'][1])
print('done')
