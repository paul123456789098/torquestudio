# materials as they are met in life: worn, dusty, touched. shared by all filmed scenes. Blender 5.x
import bpy, numpy as np, math, os, sys
from mathutils import Vector, Matrix
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(H,'tex')
S=.01
def B(v): v=np.asarray(v,float); return np.stack([v[...,0],-v[...,2],v[...,1]],-1)
class G:
    """a short way to write node graphs"""
    def __init__(s,name):
        m=bpy.data.materials.new(name); m.use_nodes=True; s.m=m; s.t=m.node_tree; s.t.nodes.clear(); s.o=s.n('OutputMaterial')
    def n(s,k,**kw):
        q=s.t.nodes.new('ShaderNode'+k)
        for a,b in kw.items(): setattr(q,a,b)
        return q
    def put(s,i,v):
        if v is None: return
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,i)
        elif isinstance(v,(tuple,list)) and len(v)==3 and i.type=='RGBA': i.default_value=(*v,1)
        else: i.default_value=v
    def op(s,f,*a,clamp=False):
        q=s.n('Math',operation=f,use_clamp=clamp)
        for i,x in enumerate(a): s.put(q.inputs[i],x)
        return q.outputs[0]
    def add(s,a,b): return s.op('ADD',a,b)
    def mul(s,a,b): return s.op('MULTIPLY',a,b)
    def mad(s,a,b,c): return s.op('MULTIPLY_ADD',a,b,c)
    def mix(s,f,a,b):
        q=s.n('Mix',data_type='RGBA'); s.put(q.inputs[0],f); s.put(q.inputs[6],a); s.put(q.inputs[7],b); return q.outputs[2]
    def lerp(s,f,a,b):
        q=s.n('Mix',data_type='FLOAT'); s.put(q.inputs[0],f); s.put(q.inputs[2],a); s.put(q.inputs[3],b); return q.outputs[0]
    def ramp(s,x,a,b,c=0.,d=1.):
        q=s.n('MapRange',clamp=True); s.put(q.inputs[0],x); 
        for i,v in enumerate((a,b,c,d)): s.put(q.inputs[1+i],v)
        return q.outputs[0]
    def co(s,k='Object'): return s.n('TexCoord').outputs[k]
    def uv(s,name='mm'): return s.n('UVMap',uv_map=name).outputs[0]
    def map(s,v,sc=(1,1,1),lo=(0,0,0),ro=(0,0,0)):
        q=s.n('Mapping'); s.put(q.inputs[0],v); q.inputs[1].default_value=lo; q.inputs[2].default_value=ro; q.inputs[3].default_value=sc; return q.outputs[0]
    def img(s,name,v,interp='Linear',box=0.):
        q=s.n('TexImage'); k=os.path.join(T,name); im=bpy.data.images.get(name) or bpy.data.images.load(k); im.name=name; 
        im.colorspace_settings.name='Non-Color' if not name.startswith('c_') else 'sRGB'
        q.image=im; q.interpolation=interp; s.put(q.inputs[0],v)
        if box: q.projection='BOX'; q.projection_blend=box
        return q.outputs[0]
    def noise(s,v,scale,detail=4.,rough=.55,dist=0.):
        q=s.n('TexNoise'); s.put(q.inputs['Vector'],v); q.inputs['Scale'].default_value=scale; q.inputs['Detail'].default_value=detail; q.inputs['Roughness'].default_value=rough; q.inputs['Distortion'].default_value=dist; return q.outputs[0]
    def bump(s,h,dist,k=1.,n=None):
        q=s.n('Bump'); q.inputs['Strength'].default_value=k; q.inputs['Distance'].default_value=dist; s.put(q.inputs['Height'],h); 
        if n is not None: s.put(q.inputs['Normal'],n)
        return q.outputs[0]
    def pbr(s,col,rough,metal=0.,nor=None,**kw):
        q=s.n('BsdfPrincipled'); s.put(q.inputs['Base Color'],col); s.put(q.inputs['Roughness'],rough); s.put(q.inputs['Metallic'],metal); s.put(q.inputs['Normal'],nor)
        for k,v in kw.items(): s.put(q.inputs[k.replace('_',' ')],v)
        return q.outputs[0]
    def out(s,b): s.t.links.new(b,s.o.inputs[0]); return s.m
    def shmix(s,f,a,b): q=s.n('MixShader'); s.put(q.inputs[0],f); s.t.links.new(a,q.inputs[1]); s.t.links.new(b,q.inputs[2]); return q.outputs[0]
MM=1/S   # object coordinates to millimetres
_c={}
def once(f):
    def g(*a,**k):
        key=(f.__name__,a,tuple(sorted(k.items())))
        if key not in _c or _c[key].name not in bpy.data.materials: _c[key]=f(*a,**k)
        return _c[key]
    return g
@once
def steel(tile=170.,col=(.60,.592,.575),r=.20,wear=1.,seed=0.):
    """brushed stainless sheet. uv 'mm': u goes along the grain"""
    g=G('steel'); u=g.uv(); b=g.img('brushed.jpg',g.map(u,(1/tile,1/(tile*.8),1),(seed*.37,seed*.61,0))); b2=g.img('brushed.jpg',g.map(u,(1/(tile*3.1),1/(tile*.9),1),(.3+seed,.1,0))); sc=g.img('scratch.jpg',g.map(u,(1/210,1/210,1),(seed*.21,seed*.43,0))); sm=g.img('smudge.jpg',g.map(u,(1/260,1/260,1),(seed*.5,.2,0)))
    br=g.mad(b,.7,g.mul(b2,.3)); ro=g.add(g.mad(g.op('SUBTRACT',br,.5),.26,r),g.mad(sm,.17*wear,g.mul(sc,.22*wear))); c=g.mix(g.mul(sm,.07*wear),col,(.36,.35,.33)); c=g.mix(g.mul(sc,.35),c,(.80,.79,.77)); 
    t=g.n('Tangent',direction_type='UV_MAP',uv_map='mm'); h=g.mad(br,1.,g.mul(sc,-1.1)); q=g.pbr(c,g.op('MINIMUM',ro,.75),1.,g.bump(h,.00045,.5),Anisotropic=.72); p=q.node; g.t.links.new(t.outputs[0],p.inputs['Tangent']); return g.out(q)
@once
def paint(col=(.05,.055,.06),r=.42):
    """powder coated sheet"""
    g=G('paint'); u=g.uv(); n=g.noise(g.map(u,(1,1,1)),1.7,2.); sc=g.img('scratch.jpg',g.map(u,(1/300,1/300,1))); sm=g.img('smudge.jpg',g.map(u,(1/400,1/400,1),(.3,.4,0))); return g.out(g.pbr(g.mix(g.mul(sc,.5),col,(.30,.30,.30)),g.add(r,g.mul(sm,.2)),0.,g.bump(n,.0006,.5)))
@once
def strip_rubber():
    """lead rubber of the curtain. uv 'mm': u across, v down"""
    g=G('strip'); u=g.uv(); at=g.n('ObjectInfo').outputs['Random']; cb=g.n('CombineXYZ'); g.put(cb.inputs[0],g.mul(at,7.3)); g.put(cb.inputs[1],g.mul(at,3.1)); q=g.n('VectorMath',operation='ADD'); g.put(q.inputs[0],g.map(u,(1/190,1/190,1))); g.put(q.inputs[1],cb.outputs[0]); v=q.outputs[0]
    sm=g.img('smudge.jpg',v); sc=g.img('travel.jpg',g.map(v,(1.3,.8,1))); n=g.noise(g.map(v,(26,9,1)),1.,5.); du=g.img('dust.jpg',g.map(v,(1.3,1.3,1))); sx=g.n('SeparateXYZ'); g.put(sx.inputs[0],u); low=g.ramp(sx.outputs[1],55.,135.)      # rubbed where the trays pass
    c=g.mix(g.ramp(n,.42,.75,0.,.55),(.0085,.0088,.0095),(.0170,.0175,.0180)); c=g.mix(g.mul(sm,.16),c,(.060,.060,.058)); c=g.mix(g.op('MULTIPLY',sc,g.mad(low,.42,.05)),c,(.19,.19,.185)); c=g.mix(g.mul(du,.32),c,(.40,.39,.37))
    ro=g.add(g.mad(n,.16,.235),g.mad(sm,.20,g.mul(low,.06))); return g.out(g.pbr(c,ro,0.,g.bump(g.mad(n,.7,g.mul(sc,-.5)),.0032,.5),Specular_IOR_Level=.5))
@once
def belt(names=(),wear=1.):
    """black conveyor rubber with an impression of cloth. uv 'mm': v along the travel. names: (picture, v0, height), painted on"""
    g=G('belt'); u=g.uv(); sx=g.n('SeparateXYZ'); g.put(sx.inputs[0],u); x,y=sx.outputs[0],sx.outputs[1]; w=2*math.pi/1.55; a=g.op('SINE',g.mul(g.add(x,y),w*.7071)); b=g.op('SINE',g.mul(g.op('SUBTRACT',x,y),w*.7071)); we=g.mul(g.op('ABSOLUTE',a),g.op('ABSOLUTE',b))
    sc=g.img('travel.jpg',g.map(u,(1/330,1/760,1))); s2=g.img('scratch.jpg',g.map(u,(1/420,1/420,1),(.2,.7,0))); du=g.img('dust.jpg',g.map(u,(1/230,1/230,1))); n=g.noise(g.map(u,(1/60,1/170,1)),1.,6.,.6); n2=g.noise(g.map(u,(1/8,1/8,1)),1.,4.)
    c=g.mix(g.ramp(n,.36,.72),(.0125,.0130,.0140),(.034,.034,.034)); c=g.mix(g.mul(sc,.42),c,(.24,.235,.225)); c=g.mix(g.mul(s2,.22),c,(.2,.2,.2)); c=g.mix(g.mul(du,.62),c,(.46,.44,.41))
    ro=g.mad(n,.28,.40); h=g.add(g.mad(we,1.,g.mul(sc,-.55)),g.mul(n2,.35))
    if names:
        a=None
        for im,v0,hh,W in names:
            q=g.map(u,(1/W,-1/hh,1),(0,1+v0/hh,0)); i=g.img(im,q); i.node.extension='CLIP'; a=i if a is None else g.add(a,i)
        w1=g.noise(g.map(u,(1/3.2,1/6.5,1)),1.,6.,.72); w2=g.noise(g.map(u,(1/40,1/90,1)),1.,4.); th=g.mad(w2,.55*wear,.16-.22*(1-wear)); worn=g.ramp(g.op('SUBTRACT',w1,th),-.12,.02); a=g.op('MULTIPLY',a,g.mul(worn,g.ramp(sc,.05,.45,1.,.12+.6*(1-wear))),clamp=True)
        pc=g.mix(g.ramp(n,.35,.7),(.62+.16*(1-wear),.615+.16*(1-wear),.60+.16*(1-wear)),tuple(q+.30*(1-wear) for q in(.36,.355,.345))); c=g.mix(a,c,pc); ro=g.lerp(a,ro,.46); h=g.add(h,g.mul(a,.45))
    return g.out(g.pbr(c,ro,0.,g.bump(h,.0028,.85),Specular_IOR_Level=.42))
@once
def tray_pp(col=(.215,.225,.235),seed=0.):
    """grey polypropylene that has been round the belt a few thousand times"""
    g=G('tray'); u=g.uv(); p=g.map(g.co(),(MM,MM,MM)); off=(seed*.37,seed*.71,0)
    gr=g.n('TexVoronoi',feature='SMOOTH_F1'); g.put(gr.inputs['Vector'],p); gr.inputs['Scale'].default_value=1.15; gr=gr.outputs[0]; n=g.noise(p,.028,5.,.6); 
    sc=g.img('scratch.jpg',g.map(p,(1/260,1/260,1/260),off),box=.25); s2=g.img('travel.jpg',g.map(p,(1/300,1/420,1/300),(seed*.13+.4,.3,0)),box=.25); sm=g.img('smudge.jpg',g.map(p,(1/330,1/330,1/330),(.1+seed,.6,0)),box=.25); du=g.img('dust.jpg',g.map(p,(1/250,1/250,1/250),(.6,seed,0)),box=.25)
    sz=g.n('SeparateXYZ'); g.put(sz.inputs[0],p); y=sz.outputs[2]; low=g.ramp(y,2.,12.,1.,0.)
    dirt=g.mul(g.ramp(n,.40,.70),g.mad(low,.55,.18)); c=g.mix(dirt,col,(.085,.082,.076)); c=g.mix(g.mul(sm,.20),c,(.12,.12,.12)); w=g.op('MAXIMUM',g.mul(sc,.62),g.mul(s2,.40)); c=g.mix(w,c,(.50,.51,.52)); c=g.mix(g.mul(du,.45),c,(.62,.60,.56)); 
    ro=g.add(g.mad(n,.16,.33),g.mad(sm,.16,g.mul(w,.16))); h=g.add(g.mul(gr,.55),g.mul(w,-.8)); return g.out(g.pbr(c,ro,0.,g.bump(h,.0022,.55),Specular_IOR_Level=.5,Subsurface_Weight=.12,Subsurface_Radius=(.03,.03,.03),Subsurface_Scale=.6))
def emis(k,col=(1,1,1),name='em'):
    g=G(name); e=g.n('Emission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; return g.out(e.outputs[0])
@once
def sticker(img,r=.38):
    g=G('sticker'); u=g.uv('UVMap'); c=g.img(img,u); n=g.noise(g.map(g.co(),(MM,MM,MM)),.09,5.); sc=g.img('scratch.jpg',g.map(g.co(),(MM/90,MM/90,MM/90)),box=.2); c=g.mix(g.ramp(n,.45,.75,0.,.28),c,(.32,.29,.24)); c=g.mix(g.mul(sc,.4),c,(.3,.3,.3)); return g.out(g.pbr(c,g.mad(n,.2,r-.05)))
# ---------- the frames ----------
def frame_mats(dirty=1.,seed=0.):
    C={}
    def metal(k,col,r,an,scale=1.,grain=1.,seed=seed):
        g=G('f_'+k); u=g.uv(); p=g.map(g.co(),(MM,MM,MM)); b=g.img('brushed.jpg',g.map(u,(1/62,1/30,1))) if grain else None
        sc=g.img('scratch.jpg',g.map(p,(1/95,1/95,1/95),(seed*.3,.2,.5)),box=.3); sm=g.img('smudge.jpg',g.map(p,(1/105,1/105,1/105),(seed*.7,.1,.3)),box=.3); du=g.img('dust.jpg',g.map(p,(1/120,1/120,1/120),(.2,seed,.1)),box=.3)
        ro=g.add(r,g.mad(sm,.22*dirty,g.mul(sc,.16*dirty))); h=g.mul(sc,-.8); 
        if grain: ro=g.add(ro,g.mul(g.op('SUBTRACT',b,.5),.30*grain)); h=g.add(h,g.mul(b,.55*grain))
        c=g.mix(g.mul(sc,.4),col,tuple(min(1,x*1.35+.05) for x in col)); c=g.mix(g.mul(sm,.10*dirty),c,tuple(x*.6 for x in col)); 
        q=g.pbr(c,g.op('MAXIMUM',ro,.03),1.,g.bump(h,.0005,.5),Anisotropic=an)
        if an: t=g.n('Tangent',direction_type='UV_MAP',uv_map='mm'); g.t.links.new(t.outputs[0],q.node.inputs['Tangent'])
        d=g.pbr((.55,.53,.50),.9); return g.out(g.shmix(g.mul(du,.55*dirty),q,d))
    def lens(k,tint,f0=1.52,coat=(.80,.88,1.)):
        g=G('f_'+k); p=g.map(g.co(),(MM,MM,MM)); a=g.n('BsdfTransparent'); a.inputs[0].default_value=(*[c**.5 for c in tint],1); gl=g.n('BsdfGlossy'); gl.inputs['Color'].default_value=(*coat,1); sm=g.img('smudge.jpg',g.map(p,(1/118,1/118,1/118),(seed*.31+.18,.42,.2)),box=.3); du=g.img('dust.jpg',g.map(p,(1/105,1/105,1/105),(.5,seed*.3,.7)),box=.3); sc=g.img('scratch.jpg',g.map(p,(1/160,1/160,1/160),(.1,.6,seed)),box=.3)
        g.put(gl.inputs['Roughness'],g.mad(sm,.045*dirty,.004)); f=g.n('Fresnel'); f.inputs[0].default_value=f0; q=g.shmix(f.outputs[0],a.outputs[0],gl.outputs[0]); d=g.n('BsdfDiffuse'); d.inputs[0].default_value=(.72,.72,.72,1); hz=g.n('BsdfGlossy'); hz.inputs['Color'].default_value=(.5,.5,.5,1); hz.inputs['Roughness'].default_value=.32
        q=g.shmix(g.mul(sm,.085*dirty),q,hz.outputs[0]); q=g.shmix(g.op('MINIMUM',g.mad(du,.75*dirty,g.mul(sc,.05*dirty)),.8),q,d.outputs[0]); return g.out(q)
    def plastic(k,col,r,**kw):
        g=G('f_'+k); p=g.map(g.co(),(MM,MM,MM)); sm=g.img('smudge.jpg',g.map(p,(1/110,1/110,1/110),(seed*.7,.1,.3)),box=.3); sc=g.img('scratch.jpg',g.map(p,(1/100,1/100,1/100),(seed*.3,.2,.5)),box=.3); du=g.img('dust.jpg',g.map(p,(1/110,1/110,1/110),(.2,seed,.1)),box=.3); c=g.mix(g.mul(sc,.25*dirty),col,(.3,.3,.3)); c=g.mix(g.mul(du,.6*dirty),c,(.55,.53,.5)); return g.out(g.pbr(c,g.add(r,g.mul(sm,.18*dirty)),0.,g.bump(g.mul(sc,-1.),.0005,.5),**kw))
    def m(k):
        if k in C: return C[k]
        if k=='alu': r=metal(k,(.80,.803,.808),.20,.72)
        elif k=='aluraw': r=metal(k,(.70,.705,.71),.27,.4)
        elif k=='polished': r=metal(k,(.88,.88,.885),.035,0.,grain=0)
        elif k=='blasted': r=metal(k,(.43,.445,.41),.40,0.,grain=0)
        elif k=='blackened': r=metal(k,(.060,.062,.068),.27,.35,grain=.6)
        elif k=='steel': r=metal(k,(.60,.595,.585),.16,0.,grain=0)
        elif k=='steelp': r=metal(k,(.77,.765,.755),.06,0.,grain=0)
        elif k=='lens': r=lens(k,(.030,.032,.036))
        elif k=='lensdark': r=lens(k,(.022,.023,.027))
        elif k=='lensbrown': r=lens(k,(.085,.040,.014),coat=(1.,.86,.72))
        elif k=='mirror': r=lens(k,(.05,.05,.053),f0=5.5,coat=(.94,.96,1.))
        elif k=='silicone': r=plastic(k,(.86,.88,.88),.24,Transmission_Weight=.85,IOR=1.41)
        elif k=='nylon': r=plastic(k,(.013,.0135,.0145),.34)
        elif k=='rubber': r=plastic(k,(.012,.012,.012),.55)
        else: r=plastic(k,(.011,.011,.012),.36)
        C[k]=r; return r
    return m
# ---------- shapes ----------
def link(name,me,mat=None):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def raw(name,v,f,mat=None,uv=None,smooth=True,uvname='mm',n=None):
    """v in mm (y up), f triangles or quads"""
    me=bpy.data.meshes.new(name); v=B(v)*S; f=np.asarray(f); k=f.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype('f4').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.astype('i4').ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype='i4'))
    try: me.polygons.foreach_set('loop_total',np.full(len(f),k,dtype='i4'))
    except Exception: pass
    if uv is not None: l=me.uv_layers.new(name=uvname); l.data.foreach_set('uv',np.asarray(uv)[f.ravel()].astype('f4').ravel())
    me.update(); me.validate(clean_customdata=False); me.polygons.foreach_set('use_smooth',np.full(len(me.polygons),smooth)); 
    if n is not None: me.normals_split_custom_set_from_vertices(B(n).astype('f4').tolist())
    return link(name,me,mat)
def slab(name,size,at,mat,bev=1.2,grain='x',seg=3,rot=None):
    """a box with real edges, mm, y up; uv in mm with u along the grain"""
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1.); 
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    l=bm.loops.layers.uv.new('mm'); ax='xyz'.index(grain)
    for f in bm.faces:
        n=f.normal; k=max(range(3),key=lambda i:abs(n[i])); a,b=[i for i in range(3) if i!=k]
        if b==ax: a,b=b,a
        for q in f.loops: q[l].uv=(q.vert.co[a]+at[a],q.vert.co[b]+at[b]+37*k)
        f.smooth=True
    for v in bm.verts: c=v.co; v.co=Vector((c.x*S,-c.z*S,c.y*S))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.shade_smooth() if hasattr(me,'shade_smooth') else None; o=link(name,me,mat); o.location=B(np.array(at,float))*S
    try: me.set_sharp_from_angle(angle=math.radians(40))
    except Exception: pass
    if rot: o.rotation_euler=rot
    md=o.modifiers.new('wn','WEIGHTED_NORMAL'); md.keep_sharp=True; return o
def area(name,at,size,power,look,col=(1,1,1),cam=False,spread=180.):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size[0]*S,size[1]*S; l.energy=power; l.color=col; l.spread=math.radians(spread); o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); a,b=Vector(B(np.array(at,float))*S),Vector(B(np.array(look,float))*S); o.location=a; o.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam; return o
def quad(name,at,size,mat,look=None,rot=None):
    me=bpy.data.meshes.new(name); w,h=size[0]*S/2,size[1]*S/2; me.from_pydata([(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],[],[(0,1,2,3)]); l=me.uv_layers.new(name='UVMap'); 
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): l.data[i].uv=q
    l=me.uv_layers.new(name='mm')
    for i,q in enumerate(((0,0),(size[0],0),(size[0],size[1]),(0,size[1]))): l.data[i].uv=q
    o=link(name,me,mat); a=Vector(B(np.array(at,float))*S); o.location=a
    if look is not None: o.rotation_euler=(Vector(B(np.array(look,float))*S)-a).to_track_quat('Z','Y').to_euler()
    if rot is not None: o.rotation_euler=rot
    return o
def camera(at,look,lens,f=None,focus=None,roll=0.,blades=9,ratio=1.):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=36; c.clip_start=.02; c.clip_end=2000; o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); a,b=Vector(B(np.array(at,float))*S),Vector(B(np.array(look,float))*S); o.location=a; q=(b-a).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler(); bpy.context.scene.camera=o
    if f: d=c.dof; d.use_dof=True; d.aperture_fstop=f*.1; d.aperture_blades=blades; d.aperture_rotation=.3; d.aperture_ratio=ratio; fw=(b-a).normalized(); d.focus_distance=(Vector(B(np.array(focus if focus is not None else look,float))*S)-a).dot(fw)
    return o
def frame(nm,mats,fold=0.):
    """one frame of glasses under an empty, in its own millimetres"""
    d=np.load(os.path.join(H,'npz',nm+'.npz')) if os.path.exists(os.path.join(H,'npz',nm+'.npz')) else np.load(os.path.join(H,'..','npz',nm+'.npz')) if os.path.exists(os.path.join(H,'..','npz',nm+'.npz')) else np.load(os.path.join(H,'..','geo','npz',nm+'.npz')); root=bpy.data.objects.new(nm,None); bpy.context.scene.collection.objects.link(root); root.rotation_mode='QUATERNION'; piv=d['pivot']; fd=d['fold']; E={}
    for g,sx,a in(('tl',1,-fd[0]),('tr',-1,fd[1])):
        e=bpy.data.objects.new(nm+g,None); bpy.context.scene.collection.objects.link(e); p=piv*[sx,1,1]; e.location=B(p)*S; e.parent=root; e.rotation_euler=(0,0,math.radians(a*fold)); E[g]=(e,p)
    for i in range(len(d['names'])):
        g=str(d['grps'][i]); v=d[f'v{i}'].astype(float)
        if g in E: v=v-E[g][1]
        o=raw(nm+str(d['names'][i]),v,d[f'f{i}'],mats(str(d['mats'][i])),d[f'uv{i}'],n=d[f'n{i}']); o.parent=E[g][0] if g in E else root
    return root
def put(root,R,t):
    """R: rows are the new axes (new = v R^T + t), mm, y up"""
    C=np.array([[1,0,0],[0,0,-1],[0,1,0.]]); M=C@np.asarray(R)@C.T; m=Matrix(M.tolist()).to_4x4(); m.translation=Vector(B(np.asarray(t,float))*S); root.matrix_world=m
def specks(name,pts,mat,r=(.05,.22),seed=0,n=None):
    """real dust: small stones. pts mm"""
    R=np.random.default_rng(seed); k=len(pts); ico=np.array([[0,1,0],[0,-1,0],[1,0,0],[-1,0,0],[0,0,1],[0,0,-1.]]); F=np.array([[0,4,2],[0,2,5],[0,5,3],[0,3,4],[1,2,4],[1,5,2],[1,3,5],[1,4,3]]); s=(r[0]+(r[1]-r[0])*R.random(k)**4)[:,None,None]*(.5+R.random((k,6,1))); V=(ico[None]*s*np.array([1,.6,1])+np.asarray(pts)[:,None]).reshape(-1,3); FF=(F[None]+6*np.arange(k)[:,None,None]).reshape(-1,3); return raw(name,V,FF,mat,smooth=False)
def fibres(name,pts,mat,L=(1.5,9.),r=.018,seed=0,lift=.4):
    R=np.random.default_rng(seed); V=[];F=[];n=0; m=9
    for p in pts:
        l=L[0]+(L[1]-L[0])*R.random()**2; a=R.random()*6.28; t=np.linspace(-.5,.5,m); c=np.cumsum(R.normal(size=m)*.55); d=np.stack([np.cos(a+c),R.normal(size=m)*.12,np.sin(a+c)],1)*l/m; q=np.cumsum(d,0); q-=q.mean(0); q[:,1]=np.abs(q[:,1])*lift+r; q+=p
        for i in range(m): V+=[q[i]+[r,0,0],q[i]+[-r*.5,r*.87,0],q[i]+[-r*.5,-r*.87,r*.6]]
        for i in range(m-1):
            for k in range(3): a0,b0=n+i*3+k,n+i*3+(k+1)%3; F+=[[a0,b0,b0+3],[a0,b0+3,a0+3]]
        n+=m*3
    return raw(name,np.array(V),np.array(F),mat)
def cycles(spp,w,h,gpu=False,denoise=True,bounces=7,clamp=12.):
    sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=denoise; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; c.max_bounces=bounces; c.diffuse_bounces=3; c.glossy_bounces=5; c.transmission_bounces=6; c.transparent_max_bounces=18; c.sample_clamp_indirect=clamp; c.caustics_reflective=False; c.caustics_refractive=False; r.use_persistent_data=True; c.blur_glossy=.3
    if denoise:
        c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
        try: c.denoising_prefilter='ACCURATE'; c.denoising_use_gpu=gpu
        except Exception: pass
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        c.device='GPU'
    sc.view_settings.view_transform='Raw'; return sc
def exr(sc,path,dw=True):
    im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='DWAB' if dw else 'ZIP'; sc.render.filepath=path
