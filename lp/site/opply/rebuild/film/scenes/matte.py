# The sun shot: what stands in front of the wall (soft, like the lens sees it), and where the light through the blind falls on the wall in every frame.
# matte.py NAME [spp] -> mt_NAME.npz: a[n,h,w] 0..255 coverage, m[n,3,3] place in the blind (x,z,1) -> place in the frame (u,v,1), v down
import sys,os,numpy as np
A=sys.argv[1:]; sys.argv=['x']; os.environ['FJOB']='1'
from motion import J,D
import up; from up import bpy,importlib,exr,V3; from look import load
name=A[0]; spp=int(A[1]) if len(A)>1 else 32; ONLY='light' in A; mod,frames,port,fin=J[name]; rx,ry=(960,525) if not port else (360,780); X,Y=(1920,1050) if not port else (720,1560)
t=dict(spp=1,rx=rx,ry=ry,gpu=False,q=.5)
if port: m,S=up.start(mod,t); fr=lambda f:up.frame(mod,m,S,f)
else: m=importlib.import_module(mod); S=m.start(t); fr=lambda f:m.frame(S,f)
s=S.sc; c=s.cycles; c.samples=spp; c.use_denoising=False; c.use_adaptive_sampling=False; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.0; c.max_bounces=0; c.sample_clamp_direct=0; c.sample_clamp_indirect=0; c.transparent_max_bounces=0; s.world=None
mt=bpy.data.materials.new('mt'); mt.use_nodes=True; n=mt.node_tree; n.nodes.clear(); oi=n.nodes.new('ShaderNodeObjectInfo'); e=n.nodes.new('ShaderNodeEmission'); cb=n.nodes.new('ShaderNodeCombineColor'); n.links.new(oi.outputs['Object Index'],cb.inputs[0]); n.links.new(cb.outputs[0],e.inputs[0]); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); bpy.context.view_layer.material_override=mt
for q in bpy.data.objects:
    if q.type=='MESH': q.pass_index=1
    if q.type=='LIGHT': q.hide_render=True
wall=[q for q in bpy.data.objects if q.type=='MESH' and abs(q.location.y-m.YW)<1e-4 and abs(q.location.z-10)<1e-4]; assert len(wall)==1,[q.name for q in wall]; wall[0].pass_index=0
AL=[];M=[]; T='/tmp/mt_'+name+'.exr'
for i,f in enumerate(frames):
    fr(f); s.render.resolution_x,s.render.resolution_y=rx,ry; bpy.context.view_layer.update(); cam=S.cam; P=np.array([list(r) for r in cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=X,y=Y)@cam.matrix_world.inverted()]); d=np.array(S.sun.rotation_quaternion@V3((0,0,-1))); k=(m.YW-m.YS)/d[1]
    H=np.stack([P[:,0],P[:,2],P[:,0]*d[0]*k+P[:,1]*m.YW+P[:,2]*d[2]*k+P[:,3]],1)[[0,1,3]]; H=np.array([[.5,0,.5],[0,-.5,.5],[0,0,1]])@H; M.append(H/np.abs(H).max())
    if ONLY: continue
    exr(s); s.render.image_settings.color_mode='RGB'; up.render(T); a=np.clip(load(T)[...,0],0,1); AL.append((a*255+.5).astype(np.uint8))
    if i%10==0: print('>>',name,f,'covered',round(float(a.mean()),3),flush=True)
if ONLY: AL=list(np.load(D+'mt_'+name+'.npz')['a'])
np.savez_compressed(D+'mt_'+name+'.npz',a=np.stack(AL),m=np.stack(M),n=np.array(frames,float)); print('>> matte',name,len(AL),flush=True)
