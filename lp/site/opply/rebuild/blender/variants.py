import bpy,sys
im=bpy.data.images.load(sys.argv[1]); sc=bpy.context.scene; sc.render.image_settings.file_format='PNG'
print([v.name for v in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items])
for v,l,n in (('AgX','None','agx'),('Khronos PBR Neutral','None','neu')):
    sc.view_settings.view_transform=v; sc.view_settings.look=l; im.save_render(sys.argv[2]+n+'.png',scene=sc)
