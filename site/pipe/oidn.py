# the cleaner of blender on a picture that is already almost clean: python3 oidn.py in.npy out.npy
import sys,os,tempfile,numpy as np,bpy
def clean(x):
    h,w=x.shape[:2]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.engine='CYCLES'; s.cycles.samples=1
    im=bpy.data.images.new('x',w,h,alpha=True,float_buffer=True); a=np.ones((h,w,4),'f'); a[...,:3]=x[::-1]; im.pixels.foreach_set(a.ravel()); im.update(); im.colorspace_settings.name='Linear Rec.709'
    d=tempfile.mkdtemp(); p=d+'/i.exr'; im.filepath_raw=p; im.file_format='OPEN_EXR'; im.save(); im=bpy.data.images.load(p); im.colorspace_settings.name='Linear Rec.709'
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
    ng=bpy.data.node_groups.new('g','CompositorNodeTree'); s.compositing_node_group=ng; N,L=ng.nodes,ng.links; i=N.new('CompositorNodeImage'); i.image=im; n=N.new('CompositorNodeDenoise')
    for k in n.inputs:
        if k.name=='HDR': k.default_value=True
    fo=N.new('CompositorNodeOutputFile'); fo.directory=d; fo.file_name=''; fm=fo.format
    if hasattr(fm,'media_type'): fm.media_type='IMAGE'
    fm.file_format='OPEN_EXR'; fm.color_mode='RGB'; fm.color_depth='32'; fo.file_output_items.new('RGBA','o'); L.new(i.outputs['Image'],n.inputs['Image']); L.new(n.outputs[0],[k for k in fo.inputs if k.name=='o'][0]); s.render.use_compositing=True; s.render.filepath=d+'/r.exr'; bpy.ops.render.render(write_still=False)
    import OpenEXR,glob
    f=[q for q in glob.glob(d+'/*.exr') if not q.endswith('i.exr')]; print(f)
    with OpenEXR.File(f[0]) as h_: ch=h_.channels(); k=[c for c in ch if c in('RGB','RGBA')]; y=ch[k[0]].pixels if k else np.stack([ch[c].pixels for c in 'RGB'],-1)
    return np.asarray(y)[...,:3].astype('f')
if __name__=='__main__': np.save(sys.argv[2],clean(np.load(sys.argv[1])))
