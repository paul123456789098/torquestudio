# what a mirror hanging in the middle of the pour sees: the whole place around it, without the other balls
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_here=os.path.dirname(os.path.abspath(__file__)); _s=open(_here+'/film_b.py').read().split("for f in LIST:")[0]; exec(compile(_s,_here+'/film_b.py','exec'))
sky_image(os.path.join(_here,'sky_sunset.exr'),1.0,cam=1.)
f=LIST[0]; s.frame_set(f); r0=r.copy(); r0[:,0]=pans_at(f); feed(pans,f,r0=r0,r1=r0); s.render.use_motion_blur=False
c=cam.data; c.type='PANO'
if hasattr(c,'panorama_type'): c.panorama_type='EQUIRECTANGULAR'
else: c.cycles.panorama_type='EQUIRECTANGULAR'
c.dof.use_dof=False; c.shift_x=c.shift_y=0; c.clip_start=.02
cam.animation_data_clear(); cam.rotation_mode='XYZ'; cam.location=(.2,62.2,9.7); cam.rotation_euler=(math.pi/2,0,math.pi)
s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=P['out']; t=time.time(); bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
