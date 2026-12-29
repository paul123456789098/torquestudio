import bpy,time,os,math
bpy.ops.wm.read_factory_settings(use_empty=True)
print('fluid build option:',getattr(bpy.app.build_options,'fluid',None),'openvdb',bpy.app.build_options.openvdb,'ver',bpy.app.version_string)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.5));d=bpy.context.object;d.scale=(.6,.6,1.);bpy.ops.object.transform_apply(scale=True)
d.modifiers.new('f','FLUID');d.modifiers['f'].fluid_type='DOMAIN';s=d.modifiers['f'].domain_settings;s.domain_type='GAS';s.resolution_max=64;s.cache_directory='/home/claude/work/film/out/simtest';s.cache_type='ALL';s.cache_frame_start=1;s.cache_frame_end=20;s.use_noise=False
bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(0,0,.12));f=bpy.context.object;f.modifiers.new('f','FLUID');f.modifiers['f'].fluid_type='FLOW';q=f.modifiers['f'].flow_settings;q.flow_type='SMOKE';q.flow_behavior='INFLOW';q.density=1.;q.temperature=1.5
bpy.context.view_layer.objects.active=d;d.select_set(True);t=time.time()
print(bpy.ops.fluid.bake_all());print('bake',time.time()-t)
for r,_,fs in os.walk('/home/claude/work/film/out/simtest'): print(r,len(fs),fs[:3])
