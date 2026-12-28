# navy atelier seen from the board: panorama for the chrome reflections (Cycles, Metal)
import bpy,os,sys,math
from mathutils import Vector
sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu
OUT=os.path.expanduser('~/claude-blend/out/re_tx/')
bpy.ops.wm.read_factory_settings(use_empty=True); cgpu.enable(384); sc=bpy.context.scene
sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.view_settings.view_transform='Raw' if False else 'AgX'
def mat(n,c,r=.6,m=0,bump=0,scale=40,em=None,es=0,coat=0):
    k=bpy.data.materials.new(n); k.use_nodes=True; N=k.node_tree.nodes; L=k.node_tree.links; b=N['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    if bump:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=8; q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; L.new(t.outputs['Fac'],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
        rr=N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=r*.7; rr.inputs['To Max'].default_value=min(1,r*1.35); t2=N.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=2.3; t2.inputs['Detail'].default_value=6; L.new(t2.outputs['Fac'],rr.inputs['Value']); L.new(rr.outputs[0],b.inputs['Roughness'])
    return k
def box(n,lo,hi,m,bev=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(a+b)/2 for a,b in zip(lo,hi)]); o=bpy.context.object; o.name=n; o.scale=[b-a for a,b in zip(lo,hi)]; bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=2
    return o
navy=mat('navy',(.010,.030,.115),.42,bump=.05,scale=60); navy2=mat('navy2',(.014,.042,.15),.5); conc=mat('conc',(.40,.38,.36),.34,bump=.06,scale=14,coat=.25); white=mat('white',(.82,.81,.79),.55); steel=mat('steel',(.03,.03,.035),.35,m=.4); wood=mat('wood',(.42,.23,.11),.45,bump=.08); coral=mat('coral',(1,.178,.125),.45); black=mat('black',(.012,.012,.014),.5)
W=4.6; D=9.2; F=-1.65; C=3.5   # half width, depth, floor and ceiling around the board centre
box('floor',(-W-.3,-D,F-.2),(W+.3,.0,F),conc,0); box('ceil',(-W-.3,-D,C),(W+.3,0,C+.2),white,0)
box('back',(-W-.3,-D-.2,F),(W+.3,-D,C),navy,0); box('right',(W,-D,F),(W+.2,0,C),navy,0)
# left wall is one steel window
box('sill',(-W-.25,-D,F),(-W,0,F+.55),navy,0); box('head',(-W-.25,-D,C-.35),(-W,0,C),navy,0); box('jamb',(-W-.25,-1.1,F),(-W,0,C),navy,0); box('jamb2',(-W-.25,-D,F),(-W,-D+.5,C),navy,0)
y0,y1=-D+.5,-1.1; z0,z1=F+.55,C-.35; nx,nz=5,3
for i in range(nx+1):
    y=y0+(y1-y0)*i/nx; t=.05 if i in(0,nx) else .028; box('m',(-W-.12,y-t,z0),(-W-.02,y+t,z1),steel,.003)
for j in range(nz+1):
    z=z0+(z1-z0)*j/nz; t=.05 if j in(0,nz) else .022; box('m',(-W-.12,y0,z-t),(-W-.02,y1,z+t),steel,.003)
# sky outside, a horizon with trees and a white building so the reflection has a story
sky=bpy.data.materials.new('sky'); sky.use_nodes=True; N=sky.node_tree.nodes; L=sky.node_tree.links; N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(1,.93,.84,1); r.color_ramp.elements[1].color=(.42,.64,1,1); r.color_ramp.elements[0].position=.2; r.color_ramp.elements[1].position=.95
ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=3.2; ns.inputs['Detail'].default_value=9; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; cr=N.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value=.48; cr.inputs['From Max'].default_value=.66; L.new(ns.outputs['Fac'],cr.inputs[0]); L.new(sp.outputs[2],r.inputs[0]); L.new(cr.outputs[0],mx.inputs[0]); L.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(1.25,1.22,1.18,1); L.new(mx.outputs[2],e.inputs[0]); e.inputs[1].default_value=9.5; L.new(e.outputs[0],N['Material Output'].inputs['Surface'])
bpy.ops.mesh.primitive_plane_add(size=1,location=(-16,-5,5),rotation=(math.radians(90),0,math.radians(90))); o=bpy.context.object; o.scale=(46,26,1); o.data.materials.append(sky); o.visible_shadow=False
import random; random.seed(3); tree=mat('tree',(.05,.10,.035),.9)
for i in range(26):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=random.uniform(.5,1.2),subdivisions=3,location=(-13+random.uniform(-1,1),-14+i*.75,F+random.uniform(-.2,.9))); o=bpy.context.object; o.data.materials.append(tree); t=o.modifiers.new('d','DISPLACE'); tx=bpy.data.textures.new('t','CLOUDS'); tx.noise_scale=.35; t.texture=tx; t.strength=.5
box('bld',(-14.5,-7.5,F),(-13.2,-4.4,F+2.2),white,0)
# skylight strip, white fly, table, stool, leaning canvases, a coral machine part waiting on the floor
em=mat('strip',(1,1,1),.5,em=(1,.97,.92),es=14)
box('strip',(.7,-7.6,C-.03),(1.35,-1.0,C-.01),em,0)
for y in(-2.2,-4.6,-7.0): box('beam',(-W,y-.09,C-.32),(W,y+.09,C),white,.01)
box('fly',(W-.9,-4.9,F),(W-.82,-1.7,F+2.7),white,.01)
box('top',(-1.9,-6.9,F+.86),(1.7,-5.8,F+.92),wood,.01)
for x in(-1.75,1.55):
    for y in(-6.8,-5.92): box('leg',(x-.03,y-.03,F),(x+.03,y+.03,F+.86),black,.004)
for i,(x,c,w,h) in enumerate([(-3.2,white,1.5,2.1),(-2.2,coral,1.1,1.5),(2.9,white,1.7,1.2)]): o=box('cv',(x-w/2,-D+.12,F),(x+w/2,-D+.17,F+h),c,.005); o.rotation_euler=(math.radians(-7),0,0)
for i in range(5):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.12+.05*(i%2),location=(-1.2+i*.55,-6.35,F+.92+.12+.05*(i%2)),segments=48,ring_count=24); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append([white,coral,wood,navy2,white][i])
box('cam',(-.18,-2.75,-.12),(.18,-2.45,.14),black,.02)
bpy.ops.mesh.primitive_cylinder_add(radius=.09,depth=.3,location=(0,-2.3,0),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(black)
for a in(0,120,240):
    p=Vector((math.cos(math.radians(a+90))*.7,-2.6+math.sin(math.radians(a+90))*.7,F)); q=Vector((0,-2.6,-.12)); d=q-p; bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=d.length,location=(p+q)/2); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(black)
# the board itself: coral wall, seen only through bounce light
box('board',(-W,-.0,F),(W,.1,C),coral,0)
s=bpy.data.lights.new('sun','SUN'); s.energy=11; s.angle=math.radians(1.2); s.color=(1,.90,.78); o=bpy.data.objects.new('sun',s); sc.collection.objects.link(o); d=Vector((-.50,-.69,.52)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.62,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c'); c.type='PANO'
try: c.panorama_type='EQUIRECTANGULAR'
except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,-.16,0); o.rotation_euler=(math.radians(90),0,math.radians(180)); sc.camera=o; c.clip_start=.01
q=float(os.environ.get('Q','1')); sc.render.resolution_x=int(3072*q); sc.render.resolution_y=int(1536*q)
im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='DWAA'
sc.render.filepath=OUT+'room.exr'; bpy.ops.render.render(write_still=True)
im.file_format='JPEG'; im.quality=88; sc.render.resolution_x=1536; sc.render.resolution_y=768; sc.cycles.samples=48; sc.render.filepath=OUT+'room.jpg'; bpy.ops.render.render(write_still=True); print('ROOM OK')
