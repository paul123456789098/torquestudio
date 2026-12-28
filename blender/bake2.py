
exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
Q=globals().get('QUICK',1.0)
clear(); M=materials(); table(M); studio(M,keys=False,amb=.62); world(); L,S=final_lights()
for o in L:
    for q in [o]+list(o.children_recursive): q.visible_camera=False; q.visible_glossy=False
for o in S: o.visible_camera=False; o.visible_glossy=False
c=bpy.data.cameras.new('pano'); c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.clip_start=.01; o=link(bpy.data.objects.new('pano',c)); o.location=(0,0,.17); o.rotation_euler=(math.pi/2,0,0); bpy.context.scene.camera=o
render('pano',int(4096*Q),int(2048*Q),int(200*Q*Q)+8,0,'OPEN_EXR')
