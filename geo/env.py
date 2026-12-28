# what the frames reflect: panoramas taken from where they lie or hang. three.js equirect orientation is handled in the page
import sys, os; HERE=os.path.expanduser('~/claude-blend/assets/re_obskura'); 
if not os.path.exists(HERE): HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy, numpy as np, math
from blkit import *
OUT=os.path.expanduser('~/claude-blend/out/re_obskura') if 'claude-blend' in HERE else '/home/claude/work/prev'
GPU='claude-blend' in HERE; WD=int(os.environ.get('WD', 4096 if GPU else 1024)); SPP=int(os.environ.get('SPP', 256 if GPU else 48))
def pano(path, loc):
    sc=cycles(SPP, WD, WD//2, gpu=GPU, bounces=8); c=bpy.data.cameras.new('p'); c.type='PANO'
    try: c.panorama_type='EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
    o=bpy.data.objects.new('p',c); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(math.radians(90),0,0); sc.camera=o; c.clip_start=.001
    im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='DWAA'; sc.render.filepath=path; bpy.ops.render.render(write_still=True); print('PANO',path,os.path.getsize(path+('' if path.endswith('.exr') else '.exr')))
def emis(name, k, col=(1,1,1)):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=k; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0]); return m
def quad(name, loc, size, mat, target=None, rot=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.scale=(size[0],size[1],1); o.data.materials.append(mat)
    if target is not None: o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if rot: o.rotation_euler=rot
    return o
TUBES=[(-9.6,1.),(-5.2,1.),(-1.6,1.),(2.4,1.),(6.2,1.),(10.4,1.)]
def hall(tray=True):
    """fluorescent ceiling over a black belt, seen from inside a tray"""
    sc=reset(); world((.62,.70,.76),.035)
    for i,(y,k) in enumerate(TUBES):
        for x in range(-9,10):       # 1.2 m tubes in line, with their caps between them
            quad(f't{i}_{x}',(x*12.6+(i%2)*3,y,14.),(11.7,.34),emis('tube%d'%i,26.*k,(1.,.985,.95)),rot=(math.pi,0,0))
            quad(f'r{i}_{x}',(x*12.6+(i%2)*3,y,14.25),(12.3,1.3),principled('refl',(.62,.64,.66),0,.4))
    bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,17)); bpy.context.object.data.materials.append(principled('ceil',(.10,.105,.11),0,.7))
    bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,0)); bpy.context.object.data.materials.append(principled('belt',(.013,.0135,.0145),0,.62))
    for s in (-1,1): quad('wall%d'%s,(0,s*26,8),(400,30),principled('wall',(.34,.36,.37),0,.6),rot=(math.pi/2,0,0))
    if tray:
        pp=principled('pp',(.27,.28,.30),0,.40); load(os.path.join(HERE,'npz/tray.npz'),lambda k:pp)
def soft(name, k, col=(1,1,1), n=5., edge=.10):
    """a softbox: even in the middle, falling off towards the cloth edge"""
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links
    uv=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'],sp.inputs[0]); prev=None
    for ax in (0,1):
        a=nt.nodes.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=.5; L.new(sp.outputs[ax],a.inputs[0])
        b=nt.nodes.new('ShaderNodeMath'); b.operation='ABSOLUTE'; L.new(a.outputs[0],b.inputs[0]); c=nt.nodes.new('ShaderNodeMath'); c.operation='MULTIPLY'; c.inputs[1].default_value=2.; L.new(b.outputs[0],c.inputs[0])
        d=nt.nodes.new('ShaderNodeMath'); d.operation='POWER'; d.inputs[1].default_value=n; L.new(c.outputs[0],d.inputs[0]); e=nt.nodes.new('ShaderNodeMath'); e.operation='MULTIPLY_ADD'; e.inputs[1].default_value=-(1-edge); e.inputs[2].default_value=1.; L.new(d.outputs[0],e.inputs[0])
        if prev is None: prev=e
        else: q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(prev.outputs[0],q.inputs[0]); L.new(e.outputs[0],q.inputs[1]); prev=q
    k2=nt.nodes.new('ShaderNodeMath'); k2.operation='MULTIPLY'; k2.inputs[1].default_value=k; L.new(prev.outputs[0],k2.inputs[0]); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); L.new(k2.outputs[0],em.inputs[1]); o=nt.nodes.new('ShaderNodeOutputMaterial'); L.new(em.outputs[0],o.inputs[0]); return m
def studio():
    """product table: a wide ceiling cloth, a key window with a cross bar, one strip on each side, black everywhere else"""
    sc=reset(); world((.80,.88,1.),.13)
    quad('ceil',(0,1.2,11),(24,9),soft('ceil',5.0,(1.,.99,.97),3.),target=(0,0,0))
    def strip(name, az, dist, w, h, z, k, tilt=0.):      # az: degrees from the front, minus is left
        a=math.radians(az); quad(name,(math.sin(a)*dist,-math.cos(a)*dist,z),(w,h),soft(name,k,(1.,.99,.975),7.,.35),target=(0,0,tilt))
    strip('s0',-64,12.5,1.5,13,2.6,11.); strip('s1',-37,13.,2.5,6.4,4.6,7.5); strip('s1b',-24,13.,2.5,6.4,4.6,7.5); strip('s2',27,13.5,.9,11,1.6,8.); strip('s3',58,12.5,1.9,13,2.4,8.5); strip('s4',112,12.,1.4,13,2.2,8.); strip('s5',-118,12.,1.2,13,2.2,7.)
    quad('front',(1.0,-15.,1.0),(15.,9.),soft('front',.62,(1.,.99,.975),2.,.1),target=(0,0,0))
    quad('low',(0,-7,-9.5),(12,2.0),soft('low',.5,(.9,.95,1.),2.),target=(0,0,0)); quad('back',(0,13,5),(20,3.),soft('bk',1.5,(1,1,1),2.),target=(0,0,0))
    bpy.ops.mesh.primitive_plane_add(size=160,location=(0,0,-12)); bpy.context.object.data.materials.append(principled('floor',(.10,.105,.115),0,.6))
def dark():
    """night: two strips behind, one weak slit in front"""
    sc=reset(); world((.4,.5,.62),.006); quad('b1',(-5,8,3.4),(1.,12),emis('b1',22.,(.93,.97,1.)),target=(0,0,0)); quad('b2',(6.5,7,2.6),(.7,12),emis('b2',16.,(.93,.97,1.)),target=(0,0,0)); quad('tp',(0,1.5,10),(12,.5),emis('tp',14.),target=(0,0,0)); quad('fr',(-3.4,-10,.4),(.35,4),emis('fr',3.2),target=(0,0,0))
if __name__=='__main__':
    what=(os.environ.get('WHAT') or 'hall,studio,dark').split(',')
    if 'hall' in what: hall(); pano(OUT+'/env_hall.exr',(0,0,.32))
    if 'studio' in what: studio(); pano(OUT+'/env_studio.exr',(0,0,0))
    if 'dark' in what: dark(); pano(OUT+'/env_dark.exr',(0,0,0))
