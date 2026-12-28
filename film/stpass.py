# where every point of the glass sees her picture: u, v and how much of it. small and without noise
import sys,os,json,time,numpy as np; from drop import *; import look
W,spp=int(sys.argv[1]),int(sys.argv[2]); fr=eval(sys.argv[3]); os.makedirs('exr/drop_st',exist_ok=True)
sh=Shot(dict(w=W,h=W*9//16,spp=spp,her=True),False); sc=sh.sc; sc.cycles.use_denoising=False; sc.cycles.max_bounces=2; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0
g=G('hold'); d=g.n('BsdfDiffuse'); d.inputs[0].default_value=(0,0,0,1); hold=g.out(d.outputs[0]); g=G('uvc'); u=g.uv('UVMap'); s=g.n('SeparateXYZ'); g.put(s.inputs[0],u); c=g.n('CombineColor'); g.put(c.inputs[0],s.outputs[0]); g.put(c.inputs[1],s.outputs[1]); c.inputs[2].default_value=1.; e=g.n('Emission'); g.put(e.inputs[0],c.outputs[0]); e.inputs[1].default_value=1.; uvc=g.out(e.outputs[0])
g=G('mir'); a=g.n('BsdfTransparent'); a.inputs[0].default_value=(.2,.2,.2,1); m=g.n('BsdfGlossy'); m.inputs['Roughness'].default_value=.0; f=g.n('Fresnel'); f.inputs[0].default_value=1.52; mir=g.out(g.shmix(f.outputs[0],a.outputs[0],m.outputs[0]))
for o in list(bpy.context.scene.objects):
    if o.type=='LIGHT': o.hide_render=True; continue
    if o.type!='MESH': continue
    if o.name.startswith(('tb','edge','bar','soft')): o.hide_render=True; continue
    if o.name.startswith(('gr','li')) : o.hide_render=True; continue
    k=uvc if o.name.startswith('her') else mir if o.name.startswith('nullalens') else hold
    for i in range(len(o.data.materials)): o.data.materials[i]=k
# only what stands near the glass matters
for f in fr:
    p=os.path.abspath(f'exr/drop_st/f{f:04d}.exr')
    if os.path.exists(p): continue
    t=time.time(); sh.set(f); im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='32'; im.exr_codec='ZIP'; sc.render.filepath=p; bpy.ops.render.render(write_still=True); print('st',f,round(time.time()-t,1),flush=True)
