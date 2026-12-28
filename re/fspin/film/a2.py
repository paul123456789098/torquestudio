import sys,os,time
SRC=os.path.abspath('film.py'); exec(compile(open('film.py').read(),'film.py','exec'))
W,H,S=[int(q) for q in (sys.argv[1:4] if len(sys.argv)>3 else (640,350,64))]
sc=reset(False,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=96; sc.cycles.max_bounces=6
LAMP.update(x=.40,y=.70,z=1.26,tilt=8.); LED=2.2; LAMPW=6.
globals()['WORD']=(-1.02,-.92,2.02,.44,27.)
build(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in('shutter','kerb')]
for j in range(5): grp(bpy.data.objects[f'L{j}'],f'L{j}'); 
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('led'): grp(o,'L'+o.data.materials[0].name[3])
door(); vol('haze',.020,.55,(-9,-9,-.02),(9,3.38,5)); vol('fog',.55,.55,(-5.5,.75,-.01),(4.5,3.36,1.6),dict(f=1.1,a=.40,b=.74,z0=.02,z1=1.1,top=.06))
grp(area('key',(-1.9,-2.7,2.5),(1.8,1.2),16,(1.,.93,.84),(0,0,.4)),'K')
bpy.context.scene.world.lightgroup=''
cam=camera(yaw=27.,dist=3.75,h=.60,tgt=(-.45,0,.52),lens=39.); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=3.35; cam.data.dof.aperture_fstop=1.0; cam.data.dof.aperture_ratio=1.6
passes('/tmp/a2.exr',W,H,S)
