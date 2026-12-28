import os; exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_clover/studio.py')).read(),'studio','exec'))
t0=time.time(); W=int(os.environ.get('PW','4096')); sc=reset(W,W//2,PSPP); room(lamp=False)
c=bpy.data.cameras.new('c'); c.type='PANO'; 
try: c.panorama_type='EQUIRECTANGULAR'
except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
c.clip_start=.0005; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,0,.045); o.rotation_euler=(math.pi/2,0,0); sc.camera=o
im=sc.render.image_settings
try: im.media_type='IMAGE'
except Exception: pass
im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='16'; im.exr_codec='ZIP'; sc.render.filepath=O+'/pano.exr'; bpy.ops.render.render(write_still=True)
print('PANO',round(time.time()-t0,1))
i=bpy.data.images.load(O+'/pano.exr'); a=np.empty(len(i.pixels),np.float32); i.pixels.foreach_get(a); a=a.reshape(i.size[1],i.size[0],-1)[::-1,:,:3]; print('mean down',a[int(a.shape[0]*.9)].mean(0),'max',a.max()); np.save(O+'/pano.npy',a.astype(np.float16))
