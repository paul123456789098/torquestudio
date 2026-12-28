# the bedroom with its final light UVs, saved once so every bake and the web model share them
import sys; sys.path.insert(0,'/home/claude/work/bl')
from night import *
P,Q=export.all_parts()
for o in Q.values(): D.objects.remove(o)
keep=('shell','bedframe','room','props','globe','duvetN','duvetM','pillowN','pillowM','sock','mug')
for n,o in list(P.items()):
    if n not in keep: D.objects.remove(o)
for n in keep[1:]: P[n].location.z=rack.uz(rack.BED_U)*U
hall()
for o in D.objects:
    bpy.context.view_layer.objects.active=o
    for m in list(o.modifiers): 
        with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]): bpy.ops.object.modifier_apply(modifier=m.name)
bpy.context.scene['LAMP']=list(bed.LAMP)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/work/bl/room.blend',compress=True); print(os.path.getsize('/home/claude/work/bl/room.blend')//1024,'KB')
