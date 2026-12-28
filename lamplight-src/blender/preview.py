# quick look: python3 preview.py <stops> <width> <spp> <weights amb,prac,lamp,sign> <out>
import sys,os,time
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_lamplight')
sys.path.insert(0,HERE)
import city; from city import *
def run(stops,width=756,spp=32,w=(1,1,.0,1),out='/tmp/',gpu=False,expo=1.6,over=1.0,tag='',show=True):
    t=time.time(); build(show); sc=bpy.context.scene; sc.render.engine='CYCLES'
    if gpu:
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
        for d in p.devices: d.use=(d.type=='METAL')
        sc.cycles.device='GPU'
    sc.cycles.samples=spp; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.use_denoising=True; sc.cycles.use_light_tree=True
    sc.cycles.max_bounces=7; sc.cycles.diffuse_bounces=3; sc.cycles.glossy_bounces=4; sc.cycles.transparent_max_bounces=14; sc.cycles.transmission_bounces=4; sc.cycles.sample_clamp_indirect=6; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False
    sc.render.resolution_x=width; sc.render.resolution_y=round(width*827/1512); sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'; sc.view_settings.exposure=expo; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.data.energy*=dict(zip(('amb','prac','lamp','win'),w)).get(o.lightgroup,1)
    print('built %.1fs, %d objects, %d Mtris'%(time.time()-t,len(bpy.data.objects),sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH')/5e5))
    for s in stops:
        t=time.time(); camera(s,over=over); sc.render.filepath=os.path.join(out,'p_%s%s.jpg'%(s,tag)); bpy.ops.render.render(write_still=True); print('stop',s,'%.1fs'%(time.time()-t))
if __name__=='__main__' and len(sys.argv)>2:
    a=sys.argv; run(a[1],int(a[2]),int(a[3]),[float(x) for x in a[4].split(',')],a[5],show='noshow' not in a,expo=2.2 if 'noshow' in a else 1.6)
