# the set: an old street after rain at blue hour (street: Amazon Lumberyard Bistro, CC BY 4.0), the lantern machine, the light sign over the street
import bpy,sys,os,json,math,random,time
import numpy as np
from mathutils import Vector,Matrix
HERE=os.path.dirname(os.path.abspath(__file__))
def P_(*c):
    for p in c:
        if os.path.exists(p): return p
    return c[0]
sys.path[:0]=[HERE,P_('/home/claude/work/blend',HERE)]
LIB=P_('/home/claude/lib',HERE); TEX=os.environ.get('LL_TEX','t512'); SKY=LIB+'/sky/'
import mats; from mats import img
import kit; from kit import Geo,N,MAT,text_mesh
import lantern
def start():
    bpy.ops.wm.open_mainfile(filepath=LIB+'/street.blend'); kit._M.clear(); mats.TD=LIB+'/'+TEX+'/'
    for M in bpy.data.materials:
        if 'll' in M: mats.build(M)
def col(o): return (o.users_collection[0].name if o.users_collection else '')
def kill(*words):
    n=0
    for o in list(bpy.data.objects):
        p=o.get('path') or o.name
        if any(w in p for w in words): bpy.data.objects.remove(o); n+=1
    return n
GROUND=('Cobble','Pavement','Ground_Wet','Curbstones','Manhole','bricks_red_small')
def wet():
    """rain on the ground: dark stones under a film of water, puddles in the low places"""
    for M in bpy.data.materials:
        if 'll' not in M or not any(w in M.name for w in GROUND): continue
        nt=M.node_tree; nn=nt.nodes; L=nt.links; b=[n for n in nn if n.type=='BSDF_PRINCIPLED'][0]; c=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None; nm=[n for n in nn if n.type=='NORMAL_MAP']
        def n(t,**k):
            q=nn.new('ShaderNode'+t)
            for a,v in k.items(): setattr(q,a,v)
            return q
        def m(op,a,b_,cl=False):
            q=n('Math',operation=op,use_clamp=cl)
            for i,v in enumerate((a,b_)):
                if v is None: continue
                if hasattr(v,'is_output'): L.new(v,q.inputs[i])
                else: q.inputs[i].default_value=v
            return q.outputs[0]
        def rng(v,a,b_,c_,d,smooth=True):
            q=n('MapRange',interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'); L.new(v,q.inputs[0])
            for i,x in enumerate((a,b_,c_,d)): q.inputs[1+i].default_value=x
            return q.outputs[0]
        g=n('NewGeometry'); 
        def noise(s,d,r=.55): q=n('TexNoise'); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=r; L.new(g.outputs['Position'],q.inputs['Vector']); return q.outputs[0]
        big=noise(.42,3); med=noise(2.6,4); f=m('ADD',m('MULTIPLY',big,.72),m('MULTIPLY',med,.28))
        if c: lum=n('RGBToBW'); L.new(c,lum.inputs[0]); h=lum.outputs[0]
        else: h=None
        joint=rng(h,.045,.16,1,0) if h else None
        pud=rng(f,.515,.575,0,1); k=m('ADD',pud,m('MULTIPLY',joint,.35),True) if joint else pud
        if c:
            mx=n('Mix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; L.new(c,mx.inputs[6]); q=n('Mix',data_type='RGBA'); L.new(k,q.inputs[0]); q.inputs[6].default_value=(.50,.47,.45,1); q.inputs[7].default_value=(.27,.255,.25,1); L.new(q.outputs[2],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
        r=m('ADD',rng(k,0,1,.46,.12,False),m('MULTIPLY',m('SUBTRACT',med,.5),.22)); L.new(r,b.inputs['Roughness'])
        b.inputs['Coat Weight'].default_value=1; b.inputs['Coat IOR'].default_value=1.33; L.new(m('ADD',rng(k,0,1,.16,.012,False),m('MULTIPLY',m('SUBTRACT',med,.5),.08),True),b.inputs['Coat Roughness'])
        if nm:
            L.new(rng(k,0,1,1.0,.35,False),nm[0].inputs['Strength']); t=nm[0].inputs['Color'].links[0].from_socket; q=n('NormalMap'); L.new(t,q.inputs['Color']); L.new(rng(k,0,1,.62,.035,False),q.inputs['Strength']); L.new(q.outputs[0],b.inputs['Coat Normal'])
WARM=(1,.60,.27); 
def emis(M,c,s):
    b=[n for n in M.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; e=b.inputs['Emission Color']
    if c is not None:
        for l in list(e.links): M.node_tree.links.remove(l)
        e.default_value=(*c,1)
    b.inputs['Emission Strength'].default_value=s; return b
def centre(o,mat=None):
    me=o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    if mat is not None:
        k=[i for i,q in enumerate(me.materials) if q and mat in q.name]
        if not k: return None
        mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); v=v[np.unique(li.reshape(-1,3)[np.isin(mi,k)])]
    lo,hi=v.min(0),v.max(0); return o.matrix_world@Vector((lo+hi)/2)
def light(p,c,w,r=.06,g='lamps',kind='POINT',name='L'):
    l=bpy.data.lights.new(name,kind); l.color=c; l.energy=w
    if kind=='POINT': l.shadow_soft_size=r
    o=bpy.data.objects.new(name,l); o.location=p; o.lightgroup=g; bpy.context.scene.collection.objects.link(o); return o
def lamps(k=1.0):
    B=bpy.data.materials; got={}
    for o in list(bpy.data.objects):
        if o.type!='MESH' or not o.data.materials: continue
        nm=[q.name if q else '' for q in o.data.materials]; p=o.get('path','')
        if any('000018b_bulb' in q for q in nm):
            c=centre(o,'000018b_bulb'); big='streetlight_01' in p; got.setdefault('street',[]).append(c); light(c,WARM,(330 if big else 120)*k,.05,'lamps')
        elif any('000019f_Mesh' in q for q in nm): c=centre(o); light(c-Vector((0,0,.05)),(1,.56,.24),26*k,.07,'lamps')
        elif any('00000e2_emissive' in q for q in nm): got.setdefault('spot',[]).append(centre(o,'00000e2_emissive'))
        elif any('0000185_Paris_Wall_Bulb' in q for q in nm): light(centre(o,'0000185'),(1,.55,.22),30*k,.05,'shop')
        elif any('00001a5_Paris_Ceiling_Lamp' in q for q in nm): light(centre(o)-Vector((0,0,.25)),(1,.58,.26),60*k,.12,'shop')
        elif any('StringLights' in q for q in nm): o.lightgroup='lamps'
    for q in B:
        n=q.name
        if '000018b_bulb' in n: emis(q,(1,.66,.32),70*k)
        elif 'StringLights_01_' in n and 'Color' in n: emis(q,(1,.55,.22),34*k)
        elif '000019f_Mesh' in n: emis(q,None,9*k)
        elif '00000e2_emissive' in n: emis(q,(1,.62,.30),30*k)
        elif '000006b_bulb' in n: emis(q,(1,.62,.30),30*k)
        elif '0000185_Paris_Wall_Bulb' in n or '0000159_Light_Bulb' in n: emis(q,(1,.60,.28),30*k)
        elif '0000184_Paris_Wall_Light' in n: emis(q,None,6*k)
        elif '00001a5_Paris_Ceiling_Lamp' in n or '00001a2_Mesh' in n: emis(q,None,7*k)
        elif '00001bb_Paris_Lantern' in n: emis(q,None,6*k)
        elif 'bakery' in n or 'book_store' in n: emis(q,None,1.6*k)
        elif 'pharmacy' in n: emis(q,None,2.2*k)
    return got
def windows(share=.42,s=1.6,seed=0.0):
    """people are at home: some of the windows are lit from inside, each in its own warm tone"""
    for M in bpy.data.materials:
        n=M.name.lower()
        if 'll' not in M or not any(w in n for w in('curtains_01','room_interior','frosted_glass')): continue
        nt=M.node_tree; N_=nt.nodes; L=nt.links; b=[q for q in N_ if q.type=='BSDF_PRINCIPLED'][0]; g=N_.new('ShaderNodeNewGeometry'); a=N_.new('ShaderNodeMath'); a.operation='ADD'; L.new(g.outputs['Random Per Island'],a.inputs[0]); a.inputs[1].default_value=seed; f=N_.new('ShaderNodeMath'); f.operation='FRACT'; L.new(a.outputs[0],f.inputs[0])
        r=N_.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].position=0; e[0].color=(1,.50,.18,1); e[1].position=share*.45; e[1].color=(1,.62,.30,1); q=e.new(share*.8); q.color=(.8,.42,.17,1); q=e.new(share); q.color=(0,0,0,1); L.new(f.outputs[0],r.inputs[0])
        c=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None; o=r.outputs[0]
        if c: m=N_.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; L.new(c,m.inputs[6]); L.new(o,m.inputs[7]); o=m.outputs[2]
        L.new(o,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=s*(1 if 'frost' not in n else .5); b.inputs['Transmission Weight'].default_value=0; b.inputs['Roughness'].default_value=.5
def sky(f='EveningSkyHDRI022B_2K_HDR.exr',rot=0,s=1.0,tint=(1,1,1)):
    w=bpy.data.worlds.new('sky'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(SKY+f); t.image.colorspace_settings.name='Linear Rec.709'
    mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); nt.links.new(mp.outputs[0],t.inputs[0])
    m=nt.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; nt.links.new(t.outputs[0],m.inputs[6]); m.inputs[7].default_value=(*tint,1); nt.links.new(m.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=s; w.lightgroup='sky'
def machine(loc,turn=0,pics=('g_velvet-sevens.jpg',)*3,e=.5,k=1.6,rain=5000):
    """the lantern: iron foot, brass cage, midnight blue roof"""
    kit._M['L_brass']=lantern.l_brass('L_brass',(.78,.49,.19),.17); kit._M['L_iron']=lantern.l_paint('L_iron',(.010,.011,.012),.20); P=lantern.make(); E=bpy.data.objects.new('turn',None); bpy.context.scene.collection.objects.link(E); E.location=loc; E.rotation_euler=(0,0,math.radians(turn)); E.scale=(k,k,k)
    ped=P.pop('pedestal_top'); bpy.data.objects.remove(ped)
    br=lantern.l_brass('L_cage',(.62,.36,.13),.24); en=lantern.l_paint('L_roof',(.012,.020,.052),.13)
    for n,o in P.items():
        o.parent=E
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith('L_iron'):
                if n in('cage','bracket') or n.startswith('drum'): sl.material=br
                elif n=='roof': sl.material=en
    P['arm'].rotation_euler=(math.radians(8),0,0)
    for i in range(3): P['skin%d'%i].data.materials.clear(); P['skin%d'%i].data.materials.append(lantern.l_skin('sk%d'%i,file=pics[i],col=i,e=e)); P['skin%d'%i].lightgroup='drums'
    P['mantle'].lightgroup='drums'; P['roof'].lightgroup='drums'; bpy.context.view_layer.update()
    if rain:
        import dress; dress.drops([P[q] for q in('roof','cage','glass','base','arm','bracket')],rain,r=(.0016,.0058)).parent=None
    return P,E
def camera(p,t,mm=28,focus=None,f=2.8,shift=(0,0),roll=0):
    sc=bpy.context.scene; c=bpy.data.cameras.get('film') or bpy.data.cameras.new('film'); o=bpy.data.objects.get('film') or bpy.data.objects.new('film',c)
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    sc.camera=o; p,t=Vector(p),Vector(t); o.location=p; q=(t-p).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix().to_4x4()@Matrix.Rotation(math.radians(roll),4,'Z')).to_euler(); c.sensor_width=36; c.lens=mm; c.clip_start=.02; c.clip_end=900; c.shift_x,c.shift_y=shift
    c.dof.use_dof=bool(focus)
    if focus: c.dof.focus_distance=focus; c.dof.aperture_fstop=f; c.dof.aperture_blades=9; c.dof.aperture_rotation=.3
    return o
def engine(W,H,spp,gpu=False,ev=0,denoise=True):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='GPU' if gpu else 'CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=denoise; c.max_bounces=10; c.diffuse_bounces=4; c.glossy_bounces=5; c.transmission_bounces=6; c.transparent_max_bounces=24; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=0; c.blur_glossy=.6; c.use_light_tree=True
    sc.render.resolution_x,sc.render.resolution_y=W,H; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.view_settings.exposure=ev; sc.render.film_transparent=False
