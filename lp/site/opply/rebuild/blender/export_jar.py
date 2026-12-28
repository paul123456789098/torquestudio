import sys; sys.path.insert(0,'/home/claude/work/bl')
from jar import *
def exp(objs,path):
    for x in bpy.context.selected_objects: x.select_set(False)
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=True,export_materials='NONE',export_normals=True,export_texcoords=True,export_animations=False)
for lod,(sg,sw) in enumerate(((224,120),(64,24))):
    reset(); g=glass(sg); lg=lugs(); 
    a,b=spread(.80,False,sg); 
    if lod==0:
        bpy.data.objects.remove(b); a2,b2=spread(.80,True,144); b2.name='spread_top'; bpy.data.objects.remove(a2); b=b2
    lb=label(sg,1); l1,l2=lid(sg); 
    objs=[g,lg,a,b,lb,l1,l2] if lod==0 else [g,a,lb,l1]
    print('LOD',lod,[(o.name,len(o.data.polygons)) for o in objs]); exp(objs,f'/home/claude/work/glb_jar{lod}.glb')
