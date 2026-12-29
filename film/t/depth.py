# sharp depth of every key of a task, one ray a pixel, the lens shut to a pinhole: nice python3.13 t/depth.py <task> [take]. writes frames/final/<take>/NNN_z.npz: 1280x720, the nearest of four. BARE=1: without the glass, into NNN_b.npz
import sys,os,time,re; _op=open; FILM='/home/claude/film'; OUTF=os.environ.get('OUTF',FILM+'/frames/final'); ONLY=sys.argv[2] if len(sys.argv)>2 else None; BARE=os.environ.get('BARE')
src=_op(FILM+'/bl/t_%s.py'%sys.argv[1]).read(); src=re.sub(r'start\(2560,1440,\d+\)','start(2560,1440,1,False)',src); src=re.sub(r'\broll\(','zroll(',src)
def zroll(name,keys,pose,cam_,ids=False,left=None,out=None,need=0):
    if ONLY and name!=ONLY: return True
    import bpy,numpy as np,OpenEXR
    sc=bpy.context.scene; c=sc.cycles; c.use_adaptive_sampling=False; c.max_bounces=0; c.diffuse_bounces=c.glossy_bounces=c.transmission_bounces=0; c.filter_width=.01; c.use_light_tree=False; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True; cam_.data.dof.use_dof=False
    if 'grey' not in bpy.data.materials: g=bpy.data.materials.new('grey')
    vl.material_override=bpy.data.materials['grey']; d=OUTF+'/'+name; os.makedirs(d,exist_ok=True)
    for k,u in keys:
        p='%s/%03d_%s.npz'%(d,k,'b' if BARE else 'z')
        if os.path.exists(p): continue
        t=time.time(); pose(u); c.samples=1; [setattr(o,'hide_render',True) for o in bpy.data.objects if BARE and o.name in ('jo','ji')]; cam_.data.dof.use_dof=False; vl.update(); tmp='/tmp/_z%d.exr'%os.getpid(); r=sc.render; r.image_settings.media_type='MULTI_LAYER_IMAGE'; r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='32'; r.filepath=tmp; bpy.ops.render.render(write_still=True)
        f=OpenEXR.File(tmp,separate_channels=True); ch={n:v.pixels for q in f.parts for n,v in q.channels.items()}; z=ch[next(n for n in ch if n.endswith('Depth.V') or n.endswith('Depth.Z') or n.endswith('.Z'))].astype(np.float32); o=ch[next(n for n in ch if 'Object Index' in n or 'IndexOB' in n)]
        B=z.reshape(720,2,1280,2).transpose(0,2,1,3).reshape(720,1280,4); O=o.reshape(720,2,1280,2).transpose(0,2,1,3).reshape(720,1280,4); i=B.argmin(-1)[...,None]; np.savez_compressed(p,z=np.take_along_axis(B,i,-1)[...,0],id=np.take_along_axis(O,i,-1)[...,0].round().astype(np.uint8)); print('Z',name,k,'%.1fs'%(time.time()-t),flush=True)
    return True
exec(compile(src,'task','exec'),dict(__name__='__task__',left=lambda:1e9,FILM=FILM,OUTF=OUTF,TASK='x',STEP=1,zroll=zroll))
