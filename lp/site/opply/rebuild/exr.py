import bpy,sys
# exr.py in out w h : resize a panorama and keep it as a small half float DWAA file
i,o,w,h=sys.argv[-4:]; im=bpy.data.images.load(i); im.scale(int(w),int(h)); s=bpy.context.scene; r=s.render.image_settings; r.file_format='OPEN_EXR'; r.color_mode='RGB'; r.color_depth='16'; r.exr_codec='DWAA'; im.save_render(o,scene=s); print('EXR',o)
