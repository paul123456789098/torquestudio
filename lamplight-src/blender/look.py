# close looks from anywhere: look.py "x,y,z>x,y,z,fov;..." W H spp out
import sys,os,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import city; from city import *
V=[([float(a) for a in v.split('>')[0].split(',')],[float(a) for a in v.split('>')[1].split(',')]) for v in sys.argv[1].split(';')]; W,H,spp,out=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
build(False); sc=bpy.context.scene
for o in bpy.data.objects:
    if o.type=='LIGHT': o.data.energy*={'prac':.90,'win':1.15,'lamp':.02}.get(o.lightgroup,.78)
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.use_light_tree=True; c.max_bounces=7; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6
sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=math.log2(4.6); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=93; sc.render.resolution_x=W; sc.render.resolution_y=H
for i,(p,t) in enumerate(V):
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(t[:3])-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.angle=math.radians(t[3]); cam.clip_start=.02; sc.camera=o; sc.render.filepath='%s%d.jpg'%(out,i); q=time.time(); bpy.ops.render.render(write_still=True); print('look',i,'%.1f'%(time.time()-q)); sys.stdout.flush()
