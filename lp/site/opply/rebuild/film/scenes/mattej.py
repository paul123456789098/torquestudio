# mattej.py NAME [spp] -> mj_NAME.npz: where the hero jar stands in every frame, soft like the lens sees it
import sys,os,numpy as np,json
A=sys.argv[1:]; sys.argv=['x']; os.environ['FJOB']='1'
from motion import J,D
import up; from up import bpy,importlib,exr; from look import load
name=A[0]; spp=int(A[1]) if len(A)>1 else 16; base=name[2:] if name.startswith('p_') else name; mod,frames,port,fin=J[name]
KF=dict(h=[0,3,6,9,12],s=[6,21,27,32,36,40,44,48,52],l=[0,3,6,9,12,16,20,24,28,32,36,41,46]); frames=[f for f in KF[base]]
rx,ry=(960,525) if not port else (360,780); t=dict(spp=1,rx=rx,ry=ry,gpu=False,q=.3)
if port: m,S=up.start(mod,t); fr=lambda f:up.frame(mod,m,S,f)
else: m=importlib.import_module(mod); S=m.start(t); fr=lambda f:m.frame(S,f)
s=S.sc; c=s.cycles; c.samples=spp; c.use_denoising=False; c.use_adaptive_sampling=False; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.0; c.max_bounces=0; c.sample_clamp_direct=0; c.sample_clamp_indirect=0; c.transparent_max_bounces=0; s.world=None; s.render.use_persistent_data=True
mt=bpy.data.materials.new('mt'); mt.use_nodes=True; n=mt.node_tree; n.nodes.clear(); oi=n.nodes.new('ShaderNodeObjectInfo'); e=n.nodes.new('ShaderNodeEmission'); cb=n.nodes.new('ShaderNodeCombineColor'); n.links.new(oi.outputs['Object Index'],cb.inputs[0]); n.links.new(cb.outputs[0],e.inputs[0]); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); bpy.context.view_layer.material_override=mt
for q in bpy.data.objects:
    if q.type=='MESH': q.pass_index=0
    if q.type=='LIGHT': q.hide_render=True
for q in S.HO: q.pass_index=1
AL=[]; T='/tmp/mj_'+name+'.exr'
for i,f in enumerate(frames):
    fr(f); s.render.resolution_x,s.render.resolution_y=rx,ry; bpy.context.view_layer.update()
    for q in bpy.data.objects:
        if q.type=='LIGHT': q.hide_render=True
    exr(s); s.render.image_settings.color_mode='RGB'; up.render(T); a=np.clip(load(T)[...,0],0,1); AL.append((a*255+.5).astype(np.uint8))
    if i%8==0: print('>>',name,f,'covered',round(float(a.mean()),3),flush=True)
np.savez_compressed(D+'mj_'+name+'.npz',a=np.stack(AL),n=np.array(frames,float)); print('>> matte',name,len(AL),flush=True)
