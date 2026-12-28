# distance of everything in the first shot from the lens: for the focus puller
import sys; sys.argv=['t3.py','480','262','1','/tmp/z.exr']+'hdri=dawn sr=.95 sg=.36 sb=.03 az=9 el=7.5 F=F9 terr=terrH5 cx=0 cy=-40 ch=3.4 lx=.6 ly=0 lz=6.1 fd=40.2 f=900 bub=0 dust=0'.split()
import builtins; src=open('/home/claude/film/t3.py').read().replace("FR=globals().get('FRAMES')","FR=[]\nDEADLINE=0")
exec(compile(src,'t3.py','exec'))
k=NT('z'); cd_=k('ShaderNodeCameraData'); e_=k('ShaderNodeEmission',{'Color':k('ShaderNodeCombineXYZ',{0:cd_.outputs['View Z Depth'],1:cd_.outputs['View Z Depth'],2:cd_.outputs['View Z Depth']}).outputs[0],'Strength':1.}); o_=k('ShaderNodeOutputMaterial',{0:e_.outputs[0]}); sc.view_layers[0].material_override=k.m; w0=NT('w0',True); wo_=w0('ShaderNodeOutputWorld',{0:w0('ShaderNodeBackground',{0:(900,900,900,1),1:1.}).outputs[0]}); sc.world=w0.m
for l_ in [o for o in bpy.data.objects if o.type=='LIGHT']: l_.hide_render=True
sc.cycles.use_denoising=False; sc.cycles.samples=1; sc.cycles.use_adaptive_sampling=False; sc.cycles.pixel_filter_type='BOX'; sc.cycles.sample_clamp_indirect=0
camera((0,-40,3.4),(.6,0,6.1),55,None); im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_depth='32'; sc.render.filepath='/tmp/z.exr'; bpy.ops.render.render(write_still=True); print('ZDONE')
