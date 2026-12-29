# what a ball sees around itself at night: at the lens of the race and on the pitch under all four masts.  python3 film_n.py -- kind=e out=/tmp/env_e.exr
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); _h=os.path.dirname(os.path.abspath(__file__))
A=dict(a.split('=',1) for a in sys.argv[sys.argv.index('--')+1:]); kind=A.get('kind','e'); out=A['out']; sys.argv=[sys.argv[0],'--','W=1024','H=512','spp='+A.get('spp','40'),'pct=100','out='+out[:-4]]
src=open(_h+('/film_e.py' if kind=='e' else '/film_f.py')).read(); src=src.split("cam=camera(")[0] if kind=='e' else src.split("CAM=((0,-83,41.)")[0]; exec(compile(src,_h+'/film_x.py','exec'))
if kind=='e':
    for o in RUN: o.hide_render=True
c=bpy.data.cameras.new('p'); c.type='PANO'
if hasattr(c,'panorama_type'): c.panorama_type='EQUIRECTANGULAR'
else: c.cycles.panorama_type='EQUIRECTANGULAR'
cam=bpy.data.objects.new('p',c); s.collection.objects.link(cam); s.camera=cam; c.clip_start=.02; cam.location=(23,39.4,.95) if kind=='e' else (0,-14,1.0); cam.rotation_mode='XYZ'; cam.rotation_euler=(math.pi/2,0,0)
if kind!='e':
    for o in s.objects:
        if o.type=='LIGHT' and o.lightgroup=='flat': o.hide_render=True
setup(1024,512,int(A.get('spp','40')),out[:-4],100,True,bounces=4,thr=.02,clamp=20); s.render.use_motion_blur=False; s.render.filepath=out[:-4]; t=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',kind,round(time.time()-t,1),flush=True)
