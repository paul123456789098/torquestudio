"""Formula Spin: three racing slicks as slot reels, night pit lane. Runs in Blender 5.x (Metal) or as the bpy module (cpu)."""
import bpy,sys,os,math,time,json
import numpy as np
from mathutils import Vector,Matrix,Euler
HERE=os.path.dirname(os.path.abspath(globals().get('SRC',__file__) if '__file__' in globals() else SRC)); sys.path.insert(0,HERE)
from glb import read
D2R=math.pi/180
def reset(gpu=False,spp=64):
    IMG.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.sample_clamp_indirect=6
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.0012,.0012,.0014,1); return sc
IMG={}
def img(n,data=False):
    if (n,data) not in IMG:
        im=bpy.data.images.load(os.path.join(HERE,n)); im.colorspace_settings.name='Non-Color' if data else 'sRGB'; IMG[(n,data)]=im
    return IMG[(n,data)]
class NT:
    """tiny node-graph helper"""
    def __init__(s,m): s.m=m; m.use_nodes=True; s.t=m.node_tree; s.N=s.t.nodes; s.L=s.t.links; s.b=s.N.get('Principled BSDF')
    def n(s,ty,**k):
        x=s.N.new(ty)
        for a,b in k.items():
            if a=='i':
                for q,v in b.items():
                    if isinstance(v,bpy.types.NodeSocket): s.L.new(v,x.inputs[q])
                    else: x.inputs[q].default_value=v
            else: setattr(x,a,b)
        return x
    def math(s,op,a,b=0.,c=None,clamp=False): 
        i={0:a,1:b}; 
        if c is not None: i[2]=c
        return s.n('ShaderNodeMath',operation=op,use_clamp=clamp,i=i).outputs[0]
    def mix(s,f,a,b): 
        x=s.n('ShaderNodeMix',data_type='RGBA'); 
        for q,v in((0,f),(6,a),(7,b)):
            if isinstance(v,bpy.types.NodeSocket): s.L.new(v,x.inputs[q])
            else: x.inputs[q].default_value=v if q==0 else (*v,1)
        return x.outputs[2]
    def mixf(s,f,a,b): return s.math('ADD',s.math('MULTIPLY',a,s.math('SUBTRACT',1.,f)),s.math('MULTIPLY',b,f))
    def ss(s,v,a,b): return s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',i={0:v,1:a,2:b,3:0.,4:1.}).outputs[0]
    def noise(s,v,sc,det=2.,ro=.5): return s.n('ShaderNodeTexNoise',i={'Vector':v,'Scale':sc,'Detail':det,'Roughness':ro}).outputs[0]
    def tex(s,im,v,ext='REPEAT'): return s.n('ShaderNodeTexImage',image=im,extension=ext,i={0:v})
    def set(s,**k):
        for a,v in k.items():
            q=s.b.inputs[a.replace('_',' ')]
            if isinstance(v,bpy.types.NodeSocket): s.L.new(v,q)
            else: q.default_value=v if not isinstance(v,tuple) or len(v)!=3 or q.type!='RGBA' else (*v,1)
def M(name): m=bpy.data.materials.new(name); return NT(m)
def mesh(name,v,f,n=None,mat=None,loc=(0,0,0),rot=0.,c=None):
    me=bpy.data.meshes.new(name); v=np.asarray(v,np.float32); f=np.asarray(f,np.int32); k=f.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32)); me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if n is not None: me.normals_split_custom_set_from_vertices(np.asarray(n,float).tolist())
    if c is not None:
        at=me.color_attributes.new('curv','FLOAT_COLOR','POINT'); q=np.ones((len(v),4),np.float32); q[:,:3]=np.asarray(c,np.float32)[:,:1]; at.data.foreach_set('color',q.ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(rot,0,0)
    if mat: me.materials.append(mat.m if isinstance(mat,NT) else mat)
    return o
def dup(o,loc,rot=0.): q=o.copy(); bpy.context.scene.collection.objects.link(q); q.location=loc; q.rotation_euler=(rot,0,0); return q
def cyl(name,r,x0,x1,y,z,mat,seg=96):
    a=np.linspace(0,2*np.pi,seg,endpoint=False); v=np.concatenate([np.stack([np.full(seg,x),y+r*np.sin(a),z+r*np.cos(a)],1) for x in(x0,x1)]); n=np.concatenate([np.stack([a*0,np.sin(a),np.cos(a)],1)]*2); i=np.arange(seg)
    return mesh(name,v,np.stack([i,i+seg,(i+1)%seg+seg,(i+1)%seg],1),n,mat)
def box(name,lo,hi,mat):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(a+b)/2 for a,b in zip(lo,hi)]); o=bpy.context.object; o.name=name; o.scale=[b-a for a,b in zip(lo,hi)]; bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat.m); return o
def area(name,loc,size,e,col,tgt,spread=180.,cam=False):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=e; l.color=col; l.spread=spread*D2R
    o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
# ------------------------------------------------------------------ materials
def rubber(i,strip=None):
    """x across the tyre, angle around it. Tread and side detail come from the same maps the page uses."""
    m=M(f'rubber{i}'); g=m.n('ShaderNodeTexCoord').outputs['Object']; s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,z=s.outputs
    turn=m.math('DIVIDE',m.math('ARCTAN2',y,z),2*math.pi); u=m.math('ADD',turn,.25+1/12); rad=m.math('SQRT',m.math('ADD',m.math('MULTIPLY',y,y),m.math('MULTIPLY',z,z)))
    uv=m.n('ShaderNodeCombineXYZ',i={0:m.math('ADD',m.math('DIVIDE',x,.405),.5),1:u}).outputs[0]
    t=m.tex(img(strip or f'strip_{i}.png'),uv); side=m.ss(m.math('ABSOLUTE',x),.176,.181); tread=m.math('SUBTRACT',1.,side)
    # tread coordinates: 256 mm tiles, 9 around; the side reuses them by radius
    tu=m.n('ShaderNodeCombineXYZ',i={0:m.mixf(side,m.math('DIVIDE',x,.256),m.math('DIVIDE',rad,.256)),1:m.math('MULTIPLY',turn,9.)}).outputs[0]
    H=m.tex(img('rub_h.png',True),tu).outputs[0]; D=m.tex(img('rub_d.png',True),tu).outputs[0]; G=m.tex(img('rub_g.png',True),tu).outputs[0]
    B=m.tex(img('noise.png',True),m.n('ShaderNodeCombineXYZ',i={0:m.math('DIVIDE',x,.8),1:m.math('MULTIPLY',turn,3.)}).outputs[0]).outputs[0]
    # sidewall
    sg=m.math('SIGN',x); su=m.n('ShaderNodeCombineXYZ',i={0:m.math('MULTIPLY',turn,sg),1:m.math('SUBTRACT',1.,m.math('DIVIDE',m.math('SUBTRACT',.358,rad),.118))}).outputs[0]
    SP=m.math('MULTIPLY',m.tex(img('side.png',True),su,'EXTEND').outputs[1] if False else m.n('ShaderNodeSeparateColor',i={0:m.tex(img('side.png',True),su).outputs[0]}).outputs[2],side); SH=m.math('MULTIPLY',m.tex(img('side_h.png',True),su).outputs[0],side)
    # paint sits on the ridges and rubs off with use
    use=m.math('ADD',m.math('MULTIPLY',H,.85),m.math('ADD',m.math('MULTIPLY',D,.45),m.math('MULTIPLY',B,.55))); keep=m.math('SUBTRACT',1.,m.ss(use,.93,1.10)); p=m.math('MULTIPLY',m.math('MULTIPLY',tread,t.outputs[1]),m.mixf(keep,.10,1.))
    band=m.math('MULTIPLY',m.math('MULTIPLY',m.ss(rad,.3245,.3250),m.math('SUBTRACT',1.,m.ss(rad,.3345,.3350))),side)
    dust=m.math('MULTIPLY',m.ss(D,.35,.95),m.mixf(side,m.math('ADD',.35,m.math('MULTIPLY',m.ss(B,.45,.75),.65)),.35))
    base=m.mix(dust,(.0075,.0073,.0072),(.036,.0343,.0328))
    pc=m.mix(m.math('MULTIPLY',m.ss(D,.45,1.),.30),t.outputs[0],(.09,.085,.08))
    col=m.mix(p,base,pc); col=m.mix(m.math('MULTIPLY',band,.96),col,m.mix(m.math('MULTIPLY',dust,.6),(.70,.010,.010),(.16,.03,.03))); col=m.mix(SP,col,m.mix(m.math('MULTIPLY',dust,.8),(.78,.77,.74),(.30,.29,.28)))
    ro=m.math('ADD',.66,m.math('MULTIPLY',m.math('SUBTRACT',G,.5),-.42)); ro=m.mixf(p,ro,m.math('ADD',.40,m.math('MULTIPLY',m.math('SUBTRACT',G,.5),-.22))); ro=m.mixf(m.math('MAXIMUM',band,SP),ro,.45)
    h=m.math('ADD',m.math('MULTIPLY',H,m.mixf(side,.62,.16)),m.math('ADD',m.math('MULTIPLY',p,.10),m.math('MULTIPLY',SH,1.6)))          # millimetres
    b=m.n('ShaderNodeBump',i={'Strength':1.,'Distance':.001,'Height':h})
    m.set(Base_Color=col,Roughness=ro,Normal=b.outputs[0],Specular_IOR_Level=.5); return m
def metal(name,col,ro,edge=None,coat=0.,tile=.16,scr=.5,dirt=.35):
    m=M(name); g=m.n('ShaderNodeTexCoord').outputs['Object']; uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':1/tile}).outputs[0]
    def bx(n): t=m.tex(img(n,True),uv); t.projection='BOX'; t.projection_blend=.3; return t.outputs[0]
    S=bx('met_s.png'); C=bx('met_c.png'); k=m.n('ShaderNodeSeparateColor',i={0:m.n('ShaderNodeAttribute',attribute_name='curv').outputs[0]}).outputs[0]
    e=m.ss(k,.56,.74); cav=m.math('SUBTRACT',1.,m.ss(k,.30,.47))                               # worn edges, dirty corners
    c=m.mix(m.math('MULTIPLY',e,.85),col,edge or tuple(min(1,q*1.6+.05) for q in col)); c=m.mix(m.math('MULTIPLY',cav,dirt),c,(.012,.011,.010))
    r=m.math('ADD',ro,m.math('MULTIPLY',m.math('SUBTRACT',S,.5),.34)); r=m.math('ADD',r,m.math('MULTIPLY',cav,.22)); r=m.math('ADD',r,m.math('MULTIPLY',C,.12))
    b=m.n('ShaderNodeBump',i={'Strength':scr,'Distance':.00003,'Height':m.math('MULTIPLY',C,-1.)})
    m.set(Base_Color=c,Metallic=1.,Roughness=r,Normal=b.outputs[0],Coat_Weight=coat,Coat_Roughness=.10); return m
def asphalt():
    word=WORD
    m=M('asphalt'); g=m.n('ShaderNodeTexCoord').outputs['Object']; s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,_=s.outputs
    uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':2.}).outputs[0]
    c=m.tex(img('asphalt_c.png'),uv).outputs[0]; o=m.n('ShaderNodeSeparateColor',i={0:m.tex(img('asphalt_orh.png',True),uv).outputs[0]}); ao,ro,h=o.outputs[:3]; nt=m.tex(img('asphalt_n.png',True),uv).outputs[0]
    cx,cy,ww,wd,yaw=word; ca,sa=math.cos(yaw*D2R),math.sin(yaw*D2R); dx=m.math('SUBTRACT',x,cx); dy=m.math('SUBTRACT',y,cy)
    wu=m.n('ShaderNodeCombineXYZ',i={0:m.math('ADD',m.math('DIVIDE',m.math('ADD',m.math('MULTIPLY',dx,ca),m.math('MULTIPLY',dy,sa)),ww),.5),1:m.math('ADD',m.math('DIVIDE',m.math('SUBTRACT',m.math('MULTIPLY',dy,ca),m.math('MULTIPLY',dx,sa)),wd),.5)}).outputs[0]
    hs=m.n('ShaderNodeHueSaturation',i={'Saturation':.35,'Color':c}); c=hs.outputs[0]
    w=m.tex(img('word.png',True),wu,'CLIP').outputs[0]
    n1=m.noise(g,3.1,4,.62); n2=m.noise(g,22,4,.65)
    worn=m.ss(m.math('ADD',m.math('MULTIPLY',h,.55),m.math('ADD',m.math('MULTIPLY',n1,.55),m.math('MULTIPLY',n2,.45))),.80,1.02)
    p=m.math('MULTIPLY',w,m.math('SUBTRACT',1.,worn))
    n3=m.noise(g,.85,3,.55); lvl=m.math('ADD',m.math('MULTIPLY',m.ss(m.math('ADD',m.math('MULTIPLY',n3,.8),m.math('MULTIPLY',n1,.2)),.38,.62),.95),-.12); wet=m.ss(m.math('SUBTRACT',lvl,h),-.22,.16)
    col=m.mix(p,c,(.74,.73,.70)); col=m.mix(m.math('MULTIPLY',wet,.45),col,(.006,.006,.006))
    r=m.mixf(p,m.math('MULTIPLY',ro,.72),.42); r=m.mixf(wet,r,.10)
    nm=m.n('ShaderNodeNormalMap',i={'Strength':m.math('MULTIPLY',m.math('SUBTRACT',1.,wet),m.mixf(p,1.,.55)),'Color':nt})
    m.set(Base_Color=col,Roughness=r,Normal=nm.outputs[0],Specular_IOR_Level=.5); return m
def emis(name,col,e,dots=False):
    m=M(name); m.N.remove(m.b); em=m.n('ShaderNodeEmission',i={'Color':(*col,1),'Strength':e})
    if dots:
        g=m.n('ShaderNodeTexCoord').outputs['Object']; v=m.n('ShaderNodeTexVoronoi',voronoi_dimensions='3D',i={'Vector':g,'Scale':92.,'Randomness':0.}); k=m.ss(v.outputs[0],.36,.16)
        m.L.new(m.math('MULTIPLY',m.math('ADD',m.math('MULTIPLY',k,1.),.10),e),em.inputs['Strength'])
    m.L.new(em.outputs[0],m.N['Material Output'].inputs[0]); return m
# ------------------------------------------------------------------ the set
def lampl(j,e):
    l=bpy.data.lights.new(f'L{j}','AREA'); l.shape='DISK'; l.size=.225; l.energy=e; l.color=(1,.022,.010); l.spread=math.pi*.92; o=bpy.data.objects.new(f'L{j}',l); bpy.context.scene.collection.objects.link(o)
    a=LAMP['tilt']*D2R; o.location=((j-2)*LAMP['x'],LAMP['y']-.012*math.cos(a),LAMP['z']-.012*math.sin(a)); o.rotation_euler=(-(math.pi/2-a),0,0); o.visible_camera=False; return o
LED=2.6; LAMPW=5.; WORD=(-1.02,-.92,2.02,.44,36.); AX=.395; PITCH=.465; LAMP=dict(x=.345,y=.62,z=.985,tilt=6.)
def parts():
    out={}
    for n in('rim','nut','axle','disc','bell','bobbins','caliper','plate','lamp'): a=read(os.path.join(HERE,f'lo_{n}.glb'))[0]; out[n]=a
    return out
def build(lamps=(1,1,1,1,1),rot=(0,0,0),k=1.):
    P=parts(); T=np.load(os.path.join(HERE,'tyre.npz'))
    al=metal('rim',(.30,.30,.315),.33,(.86,.86,.87)); red=metal('anod',(.62,.010,.012),.27,(.95,.30,.26),coat=.35); st=metal('steel',(.56,.54,.51),.27); ti=metal('ti',(.34,.31,.28),.32); blk=metal('blk',(.030,.030,.032),.46,(.22,.22,.23))
    cb=M('carbon'); cb.set(Base_Color=(.030,.030,.032),Roughness=.40)
    W=[]
    for i in range(3):
        o=mesh(f'tyre{i}',T['ov']*.001,T['of'],T['on'],rubber(i),((i-1)*PITCH,0,AX),rot[i]); W.append(o)
        cyl(f'barrel{i}',.226,(i-1)*PITCH-.18,(i-1)*PITCH+(.18 if i<2 else .05),0,AX,blk)
    x=PITCH
    for n,mt in(('rim',al),('nut',red),('axle',st),('disc',cb),('bell',ti),('bobbins',st),('caliper',red)):
        a=P[n]; mesh(n,a[1],a[3],a[2],mt,(x,0,AX),rot[2] if n not in('caliper',) else 0,a[4])
    a=P['plate']; o=mesh('plate0',a[1],a[3],a[2],red,(-PITCH/2,0,0),0.,a[4]); dup(o,(PITCH/2,0,0))
    cyl('shaft',.040,-.72,.42,0,AX,st)
    for y in(-.196,.196): cyl(f'rail{y}',.012,-.27,.27,y,.0125,blk)
    a=P['lamp']; hs=[]
    for j in range(5):
        o=mesh(f'lamp{j}',a[1],a[3],a[2],blk,((j-2)*LAMP['x'],LAMP['y'],LAMP['z']),LAMP['tilt']*D2R,a[4]) if j==0 else dup(hs[0],((j-2)*LAMP['x'],LAMP['y'],LAMP['z']),LAMP['tilt']*D2R); hs.append(o)
        bpy.ops.mesh.primitive_circle_add(vertices=96,radius=.1165,fill_type='NGON',location=(0,0,0),rotation=(math.pi/2,0,0)); d=bpy.context.object; bpy.ops.object.transform_apply(rotation=True); d.data.materials.append(emis(f'led{j}',(1,.010,.004),LED*k*lamps[j]+.02,True).m)
        d.parent=o; d.location=(0,.0065,0)
        if lamps[j]: lampl(j,LAMPW*lamps[j]*k)
    for z in(-.09,.09): cyl('truss',.024,-5,5,LAMP['y']+.075,LAMP['z']+z,blk)
    bpy.ops.mesh.primitive_plane_add(size=1); f=bpy.context.object; f.scale=(18,14,1); bpy.ops.object.transform_apply(scale=True); f.name='floor'; f.data.materials.append(asphalt().m)
    kerb(1.02,.46); shutter(2.9)
    return W
def kerb(y0,w):
    kr=M('kr'); g=kr.n('ShaderNodeTexCoord').outputs['Object']; s=kr.n('ShaderNodeSeparateXYZ',i={0:g}); x=s.outputs[0]
    st=kr.math('GREATER_THAN',kr.math('FRACT',kr.math('DIVIDE',x,1.4)),.5); n=kr.noise(g,9,5,.7); n2=kr.noise(g,70,4,.7); wear=kr.ss(kr.math('ADD',kr.math('MULTIPLY',n,.7),kr.math('MULTIPLY',n2,.4)),.58,.72)
    c=kr.mix(st,(.66,.65,.62),(.58,.012,.012)); c=kr.mix(wear,c,(.10,.095,.09)); c=kr.mix(kr.ss(kr.noise(g,2.2,3),.5,.72),c,(.03,.03,.03)); b=kr.n('ShaderNodeBump',i={'Strength':.5,'Distance':.002,'Height':n2}); kr.set(Base_Color=c,Roughness=.52,Normal=b.outputs[0])
    prof=[(0,0),(.012,.010)]+[(w*(.06+.82*t),.012+.040*t+.007*abs(math.sin(t*math.pi*6))) for t in np.linspace(0,1,60)]+[(w*.92,.050),(w,.004),(w,0)]
    X=np.array([-7.,7.]); m=len(prof); v=np.array([(xx,y0+a,b) for xx in X for a,b in prof]); j=np.arange(m-1); f=np.stack([j,j+m,j+m+1,j+1],1); o=mesh('kerb',v,f,None,kr)
    try:
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_auto_smooth(angle=.6)
    except Exception: pass
def shutter(y):
    m=M('shut'); g=m.n('ShaderNodeTexCoord').outputs['Object']; n=m.noise(g,5,5,.65); n2=m.noise(g,160,3,.6); m.set(Base_Color=m.mix(n,(.030,.030,.032),(.075,.072,.070)),Roughness=m.math('ADD',.34,m.math('MULTIPLY',n,.22)),Normal=m.n('ShaderNodeBump',i={'Strength':.12,'Distance':.001,'Height':n2}).outputs[0])
    pr=[]; p=.095
    for i in range(44):
        z=i*p
        for t in np.linspace(0,1,9)[:-1]: pr.append((y-.020*math.sin(t*math.pi)**.7,z+t*p*.88))
        pr.append((y+.006,z+p*.94))
    pr=np.array(pr); X=np.array([-8.,8.]); k=len(pr); v=np.array([(xx,a,b) for xx in X for a,b in pr]); j=np.arange(k-1); o=mesh('shutter',v,np.stack([j,j+k,j+k+1,j+1],1),None,m)
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_auto_smooth(angle=.7)
def lights(w=1.,r=1.):
    c=(.86,.93,1.)
    if w:
        area('key',(.10,-.62,1.95),(2.3,.16),70*w,c,(0,-.05,.45)); area('left',(-2.4,-1.2,1.0),(.22,1.9),30*w,c,(-.2,0,.4)); area('right',(2.9,-1.5,1.25),(1.3,1.5),85*w,c,(.62,0,.40)); area('back',(-1.9,2.1,2.3),(1.6,.3),26*w,c,(0,0,.6))
    if r:
        area('wash',(0,2.35,.07),(5.2,.12),46*r,(1,.03,.016),(0,3.0,1.0)); area('wash2',(0,2.3,3.3),(4.2,.2),34*r,(1,.03,.016),(0,3.0,1.2))
def ground(cam,w,h,px,py):
    """screen pixel to the floor"""
    c=cam.data; q=cam.matrix_world; k=c.sensor_width/c.lens; d=Vector(((px/w-.5+c.shift_x)*k,((.5-py/h)*h/w+c.shift_y)*k,-1)); d=q.to_3x3()@d; o=q.translation; t=-o.z/d.z; return o+d*t
def camera(yaw=30.,dist=3.7,h=.90,tgt=(.05,0,.45),lens=44.,shift=(0,0)):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.clip_end=60; c.shift_x,c.shift_y=shift; o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o)
    o.location=(tgt[0]+dist*math.sin(yaw*D2R),tgt[1]-dist*math.cos(yaw*D2R),h); o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def render(path,w,h,exp=0.):
    sc=bpy.context.scene; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.view_settings.exposure=exp; sc.render.filepath=path; sc.render.image_settings.file_format='PNG' if path.endswith('png') else 'JPEG'; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',path,round(time.time()-t,1),flush=True)
