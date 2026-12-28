# reference frames for the side-by-side, then the studio as the hero camera sees it, out of focus
exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
Q=globals().get('QUICK',1.0)
clear(); M=materials(); W,R,B=wheel(M); tb=table(M); studio(M,keys=False,amb=.62); world(); L,S=final_lights()
hero_cam(D=2.08); render('ref_hero2',int(1512*Q),int(827*Q),int(160*Q*Q)+8,-.35)
camera((0,-1.1,.62),(0,-.05,.07),60); render('ref_close',int(1512*Q),int(827*Q),int(160*Q*Q)+8,-.35)
camera((-.10,-.30,.185),(.16,-.302,.128),28); render('ref_track',int(1512*Q),int(827*Q),int(160*Q*Q)+8,-.35)
camera((.0,-.001,2.05),(0,0,0),50); render('ref_top',int(1512*Q),int(827*Q),int(128*Q*Q)+8,-.35)
for o in bpy.data.objects:
    if o.name in ('cloth','rail','tbody','ball') or o in (W,R) or o.parent in (W,R): o.hide_render=True
for o in L:
    for q in [o]+list(o.children_recursive): q.visible_camera=False
for o in S: o.visible_camera=False
for n in ('o6','o7'):
    for q in [bpy.data.objects[n]]+list(bpy.data.objects[n].children_recursive): q.visible_camera=False; q.visible_glossy=False
c=bpy.data.cameras.new('pano'); c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.clip_start=.01; c.lens=42; c.dof.use_dof=True; c.dof.aperture_fstop=1.15; c.dof.focus_distance=2.03
e=math.radians(22); o=link(bpy.data.objects.new('pano',c)); o.location=(0,-2.08*math.cos(e),.05+2.08*math.sin(e)); o.rotation_euler=(math.pi/2,0,0); bpy.context.scene.camera=o
render('pano_dof',int(4096*Q),int(2048*Q),int(320*Q*Q)+8,0,'OPEN_EXR')
