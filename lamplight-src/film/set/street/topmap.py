import sys; sys.path.insert(0,'/home/claude/film')
import set as S; from set import *
S.start(); kill('Props_Interior','Vespa'); S.sky(s=3)
from mathutils import Vector
for o in list(bpy.data.objects):          # cut everything above 6 m so that the streets show
    if o.type=='MESH' and (o.get('path') or '').startswith(('Lights_Day/paris_stringlights','Props/paris_aerial','Props/paris_chimney','Buildings/paris_chimney')): bpy.data.objects.remove(o)
engine(1000,1000,6,ev=1.2); c=bpy.data.cameras.new('t'); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.type='ORTHO'; c.ortho_scale=44; o.location=(-14,-8,60); c.clip_start=60-3.2; c.clip_end=200
sc=bpy.context.scene; sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/tmp/top.jpg'; bpy.ops.render.render(write_still=True)
