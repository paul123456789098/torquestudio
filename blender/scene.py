import bpy, os, sys, math, numpy as np, time
from mathutils import Vector, Matrix
ROOT=os.path.expanduser('~/claude-blend') if os.path.isdir(os.path.expanduser('~/claude-blend')) else None
SRC=(ROOT+'/assets/re_lucky') if ROOT else os.path.dirname(os.path.abspath(__file__))
OUT=(ROOT+'/out/re_lucky') if ROOT else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../bakes')
os.makedirs(OUT,exist_ok=True)
MM=.001; TAU=2*math.pi
def gpu(spp):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp
    if ROOT:
        sys.path.append(ROOT+'/assets'); import cgpu; cgpu.enable(spp)
    else: sc.cycles.device='CPU'
    return sc
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o,c=None): (c or bpy.context.scene.collection).objects.link(o); return o
def col(name):
    c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c
def img(n,cs='sRGB'):
    i=bpy.data.images.load(SRC+'/'+n,check_existing=True); i.colorspace_settings.name=cs; return i
class Mat:
    """tiny helper around a Principled material"""
    def __init__(s,name,**kw):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.N=s.m.node_tree.nodes; s.L=s.m.node_tree.links; s.b=s.N['Principled BSDF']; s.set(**kw)
    def set(s,**kw):
        nm=dict(base='Base Color',metal='Metallic',rough='Roughness',ior='IOR',coat='Coat Weight',coatr='Coat Roughness',coatior='Coat IOR',sheen='Sheen Weight',sheenr='Sheen Roughness',sheent='Sheen Tint',sss='Subsurface Weight',sssr='Subsurface Radius',ssss='Subsurface Scale',aniso='Anisotropic',anisor='Anisotropic Rotation',trans='Transmission Weight',emit='Emission Color',es='Emission Strength',spec='Specular IOR Level')
        for k,v in kw.items():
            i=s.b.inputs[nm[k]]
            if hasattr(v,'is_output'): s.L.new(v,i)
            else: i.default_value=(*v,1) if (isinstance(v,(tuple,list)) and len(v)==3 and len(i.default_value)==4) else v
        return s
    def node(s,t,**kw):
        n=s.N.new(t)
        for k,v in kw.items(): setattr(n,k,v)
        return n
    def tex(s,n,cs='sRGB',ext='REPEAT'):
        t=s.node('ShaderNodeTexImage'); t.image=img(n,cs); t.extension=ext; return t
    def noise(s,scale,detail=4,rough=.5,coord='Object',vec=(1,1,1),dist=0):
        tc=s.node('ShaderNodeTexCoord'); mp=s.node('ShaderNodeMapping'); mp.inputs['Scale'].default_value=vec; s.L.new(tc.outputs[coord],mp.inputs[0])
        n=s.node('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; s.L.new(mp.outputs[0],n.inputs['Vector']); return n.outputs['Fac' if 'Fac' in n.outputs else 0]
    def rng(s,v,a,b,c,d):
        r=s.node('ShaderNodeMapRange'); r.inputs[1].default_value=a; r.inputs[2].default_value=b; r.inputs[3].default_value=c; r.inputs[4].default_value=d; s.L.new(v,r.inputs[0]); return r.outputs[0]
    def bump(s,h,strength,dist,to='Normal'):
        b=s.node('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; s.L.new(h,b.inputs['Height']); s.L.new(b.outputs[0],s.b.inputs[to]); return b
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)

def cloth(name,c0,c1,pr):
    """wool baize: soft nap, woven relief, gold ink printed into the weave"""
    m=Mat(name,rough=.92,sheen=.55,sheenr=.38,sheent=srgb('#c9a0ea'),spec=.12); L=m.L
    tc=m.node('ShaderNodeTexCoord'); n=m.noise(3.2,5,.62,vec=(1,.55,1)); n2=m.noise(900,3,.75)
    mx=m.node('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*srgb(c0),1); mx.inputs[7].default_value=(*srgb(c1),1); f=m.rng(n,.28,.75,0.05,.62); L.new(f,mx.inputs[0]); colr=mx.outputs[2]
    fl=m.node('ShaderNodeMix'); fl.data_type='RGBA'; fl.blend_type='MULTIPLY'; fl.inputs[0].default_value=1; L.new(colr,fl.inputs[6]); g=m.node('ShaderNodeCombineColor'); q=m.rng(n2,.2,.8,.74,1.24); [L.new(q,g.inputs[i]) for i in range(3)]; L.new(g.outputs[0],fl.inputs[7]); colr=fl.outputs[2]
    if pr:
        mp=m.node('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.5,2.75/3.37,0); mp.inputs['Scale'].default_value=(1/1.32,1/3.37,1); L.new(tc.outputs['Object'],mp.inputs[0]); t=m.tex(pr,'Non-Color','CLIP'); L.new(mp.outputs[0],t.inputs[0])
        wear=m.rng(m.noise(1400,2,.7),.30,.52,.55,1); w2=m.node('ShaderNodeMath',operation='MULTIPLY'); L.new(t.outputs[0],w2.inputs[0]); L.new(wear,w2.inputs[1])
        k=m.node('ShaderNodeMix'); k.data_type='RGBA'; L.new(w2.outputs[0],k.inputs[0]); L.new(colr,k.inputs[6]); k.inputs[7].default_value=(.60,.345,.085,1); colr=k.outputs[2]
        L.new(m.rng(w2.outputs[0],0,1,.92,.46),m.b.inputs['Roughness']); L.new(m.rng(w2.outputs[0],0,1,.55,.05),m.b.inputs['Sheen Weight']); L.new(m.rng(w2.outputs[0],0,1,0,.35),m.b.inputs['Metallic'])
    L.new(colr,m.b.inputs['Base Color'])
    wv=m.node('ShaderNodeTexWave'); wv.wave_type='BANDS'; wv.bands_direction='DIAGONAL'; wv.inputs['Scale'].default_value=420; wv.inputs['Distortion'].default_value=1.2; L.new(tc.outputs['Object'],wv.inputs[0]); m.bump(wv.outputs[0],.10,.0002); return m.m
def materials():
    M={}
    m=Mat('lacquer',base=(.0045,.0040,.0050),rough=.35,coat=1,coatr=.018); m.bump(m.noise(38,2),.012,.004,'Coat Normal'); M['lacquer']=m.m
    for w in ('cone','apron','rimwood'):
        m=Mat('wood_'+w,rough=.42,coat=1,coatr=.016,coatior=1.52,spec=.35); t=m.tex(w+'_c.png'); m.L.new(t.outputs[0],m.b.inputs['Base Color'])
        k=m.tex(w+'_m.png','Non-Color'); m.L.new(k.outputs[0],m.b.inputs['Metallic']); m.bump(m.noise(30,2),.014,.004,'Coat Normal'); M['wood_'+w]=m.m
    BR=(.905,.640,.285)
    m=Mat('brass',base=BR,metal=1); n=m.noise(55,6,.62); m.set(rough=m.rng(n,.35,.75,.055,.15)); m.bump(m.noise(22,2),.010,.004); M['brass']=m.m
    m=Mat('brassring',base=(.86,.62,.30),metal=1,aniso=.75); n=m.noise(70,5,.6); m.set(rough=m.rng(n,.3,.8,.20,.30)); tg=m.node('ShaderNodeTangent'); tg.direction_type='RADIAL'; tg.axis='Z'; m.L.new(tg.outputs[0],m.b.inputs['Tangent']); M['brassring']=m.m
    m=Mat('goldleaf',base=(.93,.66,.27),metal=1,rough=.34,coat=1,coatr=.02); M['goldleaf']=m.m
    for n,c in (('red',(.500,.008,.060)),('black',(.0062,.0058,.0072)),('green',(.006,.165,.085))):
        M['num_'+n]=Mat('num_'+n,base=c,rough=.4,coat=1,coatr=.02).m
        q=Mat('pk_'+n,base=tuple(x*.9 for x in c),rough=.34,spec=.5); q.bump(q.noise(420,2),.04,.0004); M['pk_'+n]=q.m
    m=Mat('ball',base=(.80,.755,.655),rough=.2,sss=.25,sssr=(.9,.55,.35),ssss=.004,spec=.5); n=m.noise(120,5,.6); m.set(rough=m.rng(n,.3,.75,.14,.34)); M['ball']=m.m
    M['cloth']=cloth('cloth','#470f5e','#65207d','print_live.png'); M['cloth2']=cloth('cloth2','#470f5e','#65207d',None)
    M['skirt']=Mat('skirt',base=(.008,.007,.009),rough=.8).m
    m=Mat('leather',base=(.008,.007,.009),rough=.38,spec=.5); v=m.node('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=520; tc=m.node('ShaderNodeTexCoord'); m.L.new(tc.outputs['Object'],v.inputs['Vector']); m.bump(v.outputs[0],.22,.0006); M['leather']=m.m
    return M
def add_mesh(name,z,mats,parent=None,coll=None,scale=MM):
    v=z[name+'_v']*scale; f=z[name+'_f']; me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist()); 
    uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',z[name+'_uv'][f.ravel()].ravel())
    me.shade_smooth(); me.normals_split_custom_set_from_vertices(z[name+'_n'].tolist())
    for m in mats: me.materials.append(m)
    o=link(bpy.data.objects.new(name,me),coll); 
    if parent: o.parent=parent
    return o
ORDER=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
RED={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
ANG=[ORDER[(-j)%37] for j in range(37)]
def ci(n): return 2 if n==0 else (0 if n in RED else 1)
def wheel(M,ballpos=None):
    z=np.load(SRC+'/wheel.npz'); W=bpy.data.objects.new('stator',None); link(W); R=bpy.data.objects.new('rotor',None); link(R)
    add_mesh('body',z,[M['lacquer']],W); add_mesh('track',z,[M['lacquer']],W); add_mesh('rimwood',z,[M['wood_rimwood']],W); add_mesh('apron',z,[M['wood_apron']],W); add_mesh('stops',z,[M['brass']],W)
    add_mesh('ring',z,[M['brassring']],R); add_mesh('ring2',z,[M['brassring']],R); add_mesh('ring3',z,[M['brass']],R); add_mesh('cone',z,[M['wood_cone']],R); add_mesh('turret',z,[M['brass']],R); add_mesh('frets',z,[M['brass']],R); add_mesh('numerals',z,[M['goldleaf']],R)
    o=add_mesh('num',z,[M['num_red'],M['num_black'],M['num_green']],R); v=z['num_v']; f=z['num_f']; c=v[f].mean(1); s=np.floor(((np.arctan2(c[:,1],c[:,0])+TAU/74)%TAU)/(TAU/37)).astype(int)%37
    o.data.polygons.foreach_set('material_index',np.array([ci(ANG[i]) for i in s],np.int32))
    o=add_mesh('floors',z,[M['pk_red'],M['pk_black'],M['pk_green']],R); s=z['floors_sec'][z['floors_f'][:,0]]; o.data.polygons.foreach_set('material_index',np.array([ci(ANG[i]) for i in s],np.int32))
    b=add_mesh('ball',z,[M['ball']]); b.location=ballpos or (-.236,-.250,.1291)
    return W,R,b
def octa(name,loc,size,target,strength,c=(1,.965,.92),coll=None):
    """octabox: eight-sided front with a hot centre, black shell"""
    import bmesh
    o=bpy.data.objects.new(name,None); link(o,coll); d=(Vector(target)-Vector(loc)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); o.location=loc
    me=bpy.data.meshes.new(name+'f'); r=size/2/math.cos(math.pi/8); vs=[(0,0,0)]+[(r*math.cos(TAU*(i+.5)/8),r*math.sin(TAU*(i+.5)/8),0) for i in range(8)]; me.from_pydata(vs,[],[(0,(i+1)%8+1,i+1) for i in range(8)])
    m=Mat(name+'e'); N=m.N; N.remove(m.b); e=m.node('ShaderNodeEmission'); g=m.node('ShaderNodeTexCoord'); ln=m.node('ShaderNodeVectorMath',operation='LENGTH'); m.L.new(g.outputs['Object'],ln.inputs[0])
    mr=m.node('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=0; mr.inputs[2].default_value=r; mr.inputs[3].default_value=strength*1.35; mr.inputs[4].default_value=strength*.62; m.L.new(ln.outputs['Value'],mr.inputs[0]); m.L.new(mr.outputs[0],e.inputs[1]); e.inputs[0].default_value=(*c,1); m.L.new(e.outputs[0],N['Material Output'].inputs[0]); me.materials.append(m.m)
    f=link(bpy.data.objects.new(name+'f',me),coll); f.parent=o
    k=Mat(name+'k',base=(.006,.006,.007),rough=.6).m; me=bpy.data.meshes.new(name+'s'); n=8; v=[(r*1.02*math.cos(TAU*(i+.5)/8),r*1.02*math.sin(TAU*(i+.5)/8),-.03) for i in range(8)]+[(r*1.02*math.cos(TAU*(i+.5)/8),r*1.02*math.sin(TAU*(i+.5)/8),.05) for i in range(8)]+[(.09*math.cos(TAU*(i+.5)/8),.09*math.sin(TAU*(i+.5)/8),.46*size) for i in range(8)]
    fs=[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[(8+i,8+(i+1)%8,16+(i+1)%8,16+i) for i in range(8)]+[tuple(range(16,24))]; me.from_pydata(v,[],fs); me.materials.append(k); s=link(bpy.data.objects.new(name+'s',me),coll); s.parent=o
    return o
def box(name,size,loc,mat,rot=(0,0,0),coll=None,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=name; o.scale=size; o.location=loc; o.rotation_euler=rot; o.data.materials.append(mat)
    if coll: bpy.context.scene.collection.objects.unlink(o); coll.objects.link(o)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3
    return o
def emis(name,c,s,tex=None):
    m=Mat(name); m.N.remove(m.b); e=m.node('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s
    if tex: t=m.tex(tex); m.L.new(t.outputs[0],e.inputs[0])
    m.L.new(e.outputs[0],m.N['Material Output'].inputs[0]); return m.m
TB=dict(hw=.66,n=.62,s=-2.75,r=.30)   # table: half width, north and south ends, corner radius (metres)
def rr_outline(hw,n,s,r,k=24):
    P=[]
    for cx,cy,a in ((hw-r,n-r,0),(-(hw-r),n-r,90),(-(hw-r),s+r,180),(hw-r,s+r,270)):
        for i in range(k+1): t=math.radians(a+90*i/k); P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def table(M,coll=None):
    P=rr_outline(TB['hw'],TB['n'],TB['s'],TB['r'],32); me=bpy.data.meshes.new('cloth'); me.from_pydata([(x,y,0) for x,y in P],[],[tuple(range(len(P)))]); me.materials.append(M['cloth']); c=link(bpy.data.objects.new('cloth',me),coll)
    # padded leather rail swept round the outline
    prof=[(-.004,-.012),(.000,.004),(.004,.014),(.012,.0245),(.024,.0325),(.040,.0365),(.058,.0365),(.075,.0325),(.089,.0225),(.097,.008),(.099,-.010),(.095,-.030),(.082,-.046),(.06,-.054)]
    n=len(P); V=[];F=[]
    for i,(x,y) in enumerate(P):
        a=Vector(P[i-1]);b=Vector(P[(i+1)%n]); t=(b-a).normalized(); nx,ny=t.y,-t.x
        for u,h in prof: V.append((x+nx*u,y+ny*u,h))
    m=len(prof)
    for i in range(n):
        for j in range(m-1): F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    me=bpy.data.meshes.new('rail'); me.from_pydata(V,[],F); me.materials.append(M['leather']); me.shade_smooth(); r=link(bpy.data.objects.new('rail',me),coll); md=r.modifiers.new('s','SUBSURF'); md.levels=2; md.render_levels=3
    P2=rr_outline(TB['hw']-.02,TB['n']-.02,TB['s']+.02,TB['r'],24); n=len(P2); me=bpy.data.meshes.new('apron2'); me.from_pydata([(x,y,-.03) for x,y in P2]+[(x*.93,y*.97,-.74) for x,y in P2],[],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(Mat('tbody',base=(.012,.008,.016),rough=.5).m); link(bpy.data.objects.new('tbody',me),coll)
    return c,r
def person(loc,rz,i,M,coll=None):
    """a dealer standing at a far table: only ever seen well out of focus"""
    hair=[(.012,.007,.005),(.30,.17,.065),(.05,.018,.010),(.02,.012,.009)][i%4]; skin=[(.52,.27,.17),(.60,.34,.23),(.42,.21,.13)][i%3]
    def meta(name,els,mat):
        mb=bpy.data.metaballs.new(name); mb.resolution=.035; mb.render_resolution=.02; mb.threshold=.35
        for (x,y,z),(a,b,c),q in els:
            e=mb.elements.new(type='ELLIPSOID'); e.co=(x,y,z); e.size_x,e.size_y,e.size_z=a,b,c; e.radius=1.0; e.stiffness=2.2
            if q: e.rotation=Vector((0,0,1)).rotation_difference(Vector(q).normalized())
        o=link(bpy.data.objects.new(name,mb),coll); o.location=loc; o.rotation_euler=(0,0,rz); mb.materials.append(mat); return o
    k=str(i)+'_'
    ms=Mat('skin'+k,base=skin,rough=.5,sss=.1,sssr=(.5,.2,.1),ssss=.02).m; mh=Mat('hair'+k,base=hair,rough=.45).m; md=M['skirt']
    meta('sk'+k,[((0,0,.80),(.095,.115,.145),None),((0,0,.62),(.06,.06,.11),None),((.17,.03,.42),(.065,.065,.16),(.35,.2,-1)),((-.17,.03,.42),(.065,.065,.16),(-.35,.2,-1)),((.23,.24,.18),(.055,.055,.19),(-.15,1,-.75)),((-.23,.24,.18),(.055,.055,.19),(.15,1,-.75)),((.17,.44,.06),(.05,.08,.035),None),((-.17,.44,.06),(.05,.08,.035),None),((0,.05,.52),(.13,.08,.06),None)],ms)
    meta('dr'+k,[((0,0,.36),(.19,.125,.20),None),((0,0,.10),(.165,.12,.22),None),((0,0,-.25),(.20,.16,.35),None)],md)
    meta('hr'+k,[((0,-.045,.845),(.115,.125,.14),None),((.075,-.05,.66),(.06,.075,.20),None),((-.075,-.05,.66),(.06,.075,.20),None),((0,-.09,.62),(.10,.06,.22),None)],mh)
def studio(M,coll=None,keys=True,amb=1.0):
    fm=Mat('floor',base=(.010,.007,.012),rough=.16,spec=.6); fm.set(rough=fm.rng(fm.noise(1.3,4,.6),.3,.7,.10,.24)); fl=fm.m; box('floor',(16,15,.02),(0,1,-.76),fl,coll=coll)
    bk=Mat('dark',base=(.010,.010,.012),rough=.8).m; box('ceil',(16,15,.02),(0,1,3.1),bk,coll=coll)
    wl=Mat('wall',rough=.6); t=wl.tex('wall.png'); wl.L.new(t.outputs[0],wl.b.inputs['Base Color'])
    def plane(name,w,h,loc,rz,mat):
        me=bpy.data.meshes.new(name); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
        for l,q in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=q
        me.materials.append(mat); o=link(bpy.data.objects.new(name,me),coll); o.location=loc; o.rotation_euler=(0,0,rz); return o
    plane('wN',11,3.6,(0,7.2,1.0),0,wl.m); plane('wE',9,3.6,(6.6,3,1.0),-math.pi/2,wl.m)
    plane('wW',7.5,3.0,(-6.6,3.2,.75),math.pi/2,emis('slots',(1,1,1),1.1,'slots.png')); plane('wS',14,3.8,(0,-6.4,1.1),math.pi,Mat('dk2',base=(.012,.010,.016),rough=.7).m)
    # warm wash on the walls from hidden strips on the floor
    def wash(loc,size,tgt,e,c):
        l=bpy.data.lights.new('wash','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=e; l.color=c; o=link(bpy.data.objects.new('wash',l),coll); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False
    wash((0,6.2,-.6),(10,.2),(0,7.2,.7),260,(1,.60,.27)); wash((5.7,3,-.6),(.2,8),(6.6,3,.7),200,(1,.60,.27))
    tr=Mat('truss',base=(.02,.02,.022),rough=.4,metal=.6).m
    for x in (-3.4,-1.2,1.2,3.4):
        for dz in (0,.24): box('t',(.045,13,.045),(x,.8,2.55+dz),tr,coll=coll)
    for y in (-3.5,-1.2,1.1,3.4,5.7): box('t2',(9,.045,.045),(0,y,2.8),tr,coll=coll)
    S=1.0
    if keys: octa('key',(.18,.40,1.62),1.25,(0,.02,.05),13*S,coll=coll); octa('south',(-.10,-1.75,1.70),1.25,(0,-1.7,0),11*S,coll=coll)
    S*=amb; tp=M['cloth2']; lt=M['leather']
    for i,(x,y) in enumerate(((-2.75,2.3),(2.75,2.55),(-1.35,4.6),(1.55,4.75),(4.4,4.9),(-4.3,4.5),(-3.3,-1.6),(3.4,-1.5))):
        octa('o%d'%i,(x,y+.1,1.62+.13*((i*7)%3)),1.1,(x,y,0),9*S,coll=coll)
        bpy.ops.mesh.primitive_cylinder_add(radius=.95,depth=.05,vertices=64,location=(x,y,-.03)); o=bpy.context.object; o.scale=(1,.72,1); o.data.materials.append(tp); 
        bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.70,vertices=32,location=(x,y,-.41)); sk=bpy.context.object; sk.data.materials.append(M['brass'])
        if coll: bpy.context.scene.collection.objects.unlink(sk); coll.objects.link(sk)
        if y>0: person((x+.05*((i*5)%3-1),y+.86,0),math.pi+.12*((i*3)%3-1),i,M,coll)
        bpy.ops.mesh.primitive_torus_add(major_radius=.96,minor_radius=.05,location=(x,y,0),major_segments=64); r=bpy.context.object; r.scale=(1,.73,1); r.data.materials.append(lt); bpy.ops.object.shade_smooth()
        for q in (o,r):
            if coll: bpy.context.scene.collection.objects.unlink(q); coll.objects.link(q)
LIGHTS=dict(key=((-.92,1.10,.98),.98,(.02,.02,.06),24),top=((.22,-.32,1.50),.56,(0,-.22,0),15),south=((-.12,-1.72,1.62),.92,(0,-1.62,0),8.5))
STRIPS=dict(warm=((1.9,.9,.55),(.12,1.4),(0,0,.1),100,(1,.62,.28)),pink=((-2.1,-.7,.7),(.14,1.6),(0,-.3,.05),14,(1,.10,.36)))
def strip(name,loc,size,tgt,s,c):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=s; l.color=c; o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def final_lights(coll=None):
    L=[octa(k,*v,coll=coll) for k,v in LIGHTS.items()]; S=[strip(k,*v) for k,v in STRIPS.items()]; return L,S
def hero_cam(e=22,D=1.86,ty=-.155,tz=.085,ln=42,f=None):
    e=math.radians(e); return camera((0,-D*math.cos(e),.05+D*math.sin(e)),(0,ty,tz),ln,f,D-.04)
def camera(loc,tgt,lens=50,fstop=None,focus=None,shift=(0,0)):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=36; c.clip_start=.01; o=link(bpy.data.objects.new('cam',c)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.shift_x,c.shift_y=shift
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def world(c=(.004,.003,.007),s=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1); w.node_tree.nodes['Background'].inputs[1].default_value=s
def render(name,rx,ry,spp,exposure=0,fmt='PNG',denoise=True):
    sc=gpu(spp); sc.render.resolution_x=rx; sc.render.resolution_y=ry; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.view_settings.exposure=exposure; sc.cycles.use_denoising=denoise; sc.cycles.max_bounces=10; sc.cycles.glossy_bounces=8; sc.cycles.sample_clamp_indirect=6; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.012
    sc.render.image_settings.file_format=fmt
    if fmt=='OPEN_EXR': sc.render.image_settings.color_mode='RGB'; sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='DWAA'
    sc.render.filepath=f'{OUT}/{name}'+('.exr' if fmt=='OPEN_EXR' else '.png'); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,rx,ry,spp,'%.1fs'%(time.time()-t),flush=True)
