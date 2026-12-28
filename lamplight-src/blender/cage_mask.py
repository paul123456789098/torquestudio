import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import kit,lantern; from lantern import *
bpy.ops.wm.read_factory_settings(use_empty=True); kit._M.clear(); sc=bpy.context.scene; P=make()
for k,o in P.items():
    if k.startswith(('drum','skin','shaft','glass','arm')): o.hide_render=True
    o.data.materials.clear(); o.data.materials.append(kit.m_emit('blk%s'%k,0,0,0,0))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; co.location=(0,0,.65); co.rotation_euler=(math.radians(90),0,0); c.type='PANO'
for t in (c,getattr(c,'cycles',None)):
    try: t.panorama_type='EQUIRECTANGULAR'
    except Exception as e: pass
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.render.resolution_x=1024; sc.render.resolution_y=512; sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='PNG'; sc.render.filepath='/tmp/pv/cage.png'; bpy.ops.render.render(write_still=True)
