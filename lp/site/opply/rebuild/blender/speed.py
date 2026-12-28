import bpy,time
bpy.ops.wm.read_factory_settings(use_empty=False)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=64; s.cycles.use_denoising=True
s.render.resolution_x=640; s.render.resolution_y=350; s.render.filepath='/tmp/t.png'
t=time.time(); bpy.ops.render.render(write_still=True); print('SEC',time.time()-t)
