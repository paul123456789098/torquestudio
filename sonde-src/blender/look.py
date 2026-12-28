import sys,time,math,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/bl')
import lib; from lib import *; import rack
from mathutils import Vector
def cam(az,el,dist,target=(0,300,465),lens=85):
    c=D.cameras.new('c'); c.lens=lens; c.clip_end=1000; o=D.objects.new('c',c); bpy.context.scene.collection.objects.link(o)
    a,e=math.radians(az),math.radians(el); t=Vector(target)*U
    o.location=t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist*U
    o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def area(loc,target,size,power,col=(1,1,1),cam_vis=False):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=size[0]*U; l.size_y=size[1]*U; l.energy=power; l.color=col
    o=D.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=Vector(loc)*U; o.rotation_euler=(Vector(target)*U-o.location).to_track_quat('-Z','Y').to_euler(); o.visible_camera=cam_vis; return o
def world(col=(.02,.03,.05),s=1):
    w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s
def floor(col=(.3,.3,.3),rough=.5):
    mat('floor',col,0,rough); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=60); me=D.meshes.new('floor'); bm.to_mesh(me); me.materials.append(MATS['floor']); o=D.objects.new('floor',me); bpy.context.scene.collection.objects.link(o); return o
def render(path,w,h,spp=24,look='None'):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.render.resolution_x=w; s.render.resolution_y=h
    s.view_settings.view_transform='AgX'; 
    try: s.view_settings.look=look
    except Exception: pass
    s.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('render',path,round(time.time()-t,1),'s')
