import bpy,sys,os,glob
T='/home/claude/og/film/tex/out/'; sc=bpy.context.scene; s=sc.render.image_settings
try: s.media_type='IMAGE'
except Exception: pass
s.file_format='OPEN_EXR'; s.color_mode='BW'; s.color_depth='16'; s.exr_codec='DWAA'; sc.view_settings.view_transform='Raw'
for f in sys.argv[sys.argv.index('--')+1:]:
    i=bpy.data.images.load(T+f+'_h.png'); i.colorspace_settings.name='Non-Color'; i.save_render(T+f+'_h.exr',scene=sc); print('EXR',f,os.path.getsize(T+f+'_h.png')//1000,os.path.getsize(T+f+'_h.exr')//1000,flush=True); bpy.data.images.remove(i)
