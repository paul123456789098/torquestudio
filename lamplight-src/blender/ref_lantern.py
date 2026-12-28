# the lantern in the quarter, path traced, from the place and with the light of a page station: what the live one is compared with
import sys,os,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import city; from city import *
import lantern
stop,W,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; img=sys.argv[5]; x0,x1,y0,y1=[float(v) for v in sys.argv[6].split(',')]
t=time.time(); build(False); sc=bpy.context.scene; bpy.data.objects['lantern_proxy'].hide_render=True; bpy.data.objects['LAMP'].hide_render=True
p=STOPS[stop]['p']; az=math.atan2(p[0],p[1]); turn=math.pi-(az+math.radians(20)); P=lantern.make(); e=bpy.data.objects.new('turn',None); sc.collection.objects.link(e); e.location=(0,0,1.18); e.rotation_euler=(0,0,turn)
for o in P.values(): o.parent=e
for i in range(3): P['skin%d'%i].data.materials.clear(); P['skin%d'%i].data.materials.append(lantern.l_skin('sk%d'%i,file=img,col=i,e=.50))
for o in bpy.data.objects:
    if o.type=='LIGHT': o.data.energy*={'prac':.90,'win':1.15}.get(o.lightgroup,.78)
w=sc.world.node_tree.nodes['Background'].inputs[1]; w.default_value*=.78*.95
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.use_light_tree=True; c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=5; c.transparent_max_bounces=16; c.transmission_bounces=6; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
sc.render.resolution_x=W; sc.render.resolution_y=round(W*827/1512); sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x=x0; sc.render.border_max_x=x1; sc.render.border_min_y=y0; sc.render.border_max_y=y1
sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.view_settings.exposure=math.log2(4.6); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=94
camera(stop); sc.render.filepath=out; print('built %.1f'%(time.time()-t)); sys.stdout.flush(); t=time.time(); bpy.ops.render.render(write_still=True); print('render %.1f'%(time.time()-t))
