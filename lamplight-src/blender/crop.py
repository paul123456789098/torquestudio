# a piece of a plate at its real size: crop.py "A:x0,x1,y0,y1;B:..." W spp out_prefix [lamp]
import sys,os,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import city; from city import *
jobs=[(j.split(':')[0],[float(v) for v in j.split(':')[1].split(',')]) for j in sys.argv[1].split(';')]; W=int(sys.argv[2]); spp=int(sys.argv[3]); out=sys.argv[4]; lampw=float(sys.argv[5]) if len(sys.argv)>5 else .02
build(False); sc=bpy.context.scene
for o in bpy.data.objects:
    if o.type=='LIGHT': o.data.energy*={'prac':.90,'win':1.15,'lamp':lampw}.get(o.lightgroup,.78)
sc.world.node_tree.nodes['Background'].inputs[1].default_value*=.78*.95
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.use_light_tree=True; c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=4; c.transparent_max_bounces=16; c.transmission_bounces=4; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.view_settings.exposure=math.log2(4.6); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
for i,(st,(x0,x1,y0,y1)) in enumerate(jobs):
    w,h,hx,hy=plate_size(st,W); camera(st,hx=hx); sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x=x0; sc.render.border_max_x=x1; sc.render.border_min_y=y0; sc.render.border_max_y=y1
    sc.render.filepath='%s%d_%s.jpg'%(out,i,st); t=time.time(); bpy.ops.render.render(write_still=True); print('crop',i,st,'%.1f'%(time.time()-t)); sys.stdout.flush()
