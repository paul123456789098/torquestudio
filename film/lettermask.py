# where the upper faces of the metal letters are in every picture, and which letter it is
import sys,os,time; H='/home/claude/work/film'; sys.path.insert(0,H)
import bpy,numpy as np; import drop; from look import *
s=drop.Shot(dict(w=960,h=540,spp=10),False); d=np.load(os.path.join(H,'drop.npz')); sc=s.sc; c=sc.cycles; c.use_denoising=False; c.max_bounces=0; c.diffuse_bounces=0; c.glossy_bounces=0; c.transmission_bounces=0
def em(n,col): m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=1.; o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],o.inputs[0]); return m
blk=em('blk',(0,0,0)); L=[i for i in range(len(d['names'])) if str(d['kinds'][i])=='letter']; me=set()
for o in bpy.data.objects:
    if o.type=='LIGHT': o.hide_render=True
    if o.type!='MESH': continue
    n=o.name; k=n.split('_') if n.startswith('o') and '_' in n else None
    if n.startswith(('tb','bar','glint','her')) : o.hide_render=True; continue
    if o.data.users>1 or True:
        o.data=o.data.copy() if o.data.users>1 else o.data
    i=int(k[0][1:]) if k and k[0][1:].isdigit() else -1; j=int(k[1]) if i>=0 else -1; m=blk
    if i in L and j==0: m=em(f'l{i}',(1.,(i%5+1)/6.,(i//5+1)/6.))
    o.data.materials.clear(); o.data.materials.append(m)
bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0.
for f in eval(sys.argv[1]):
    p=f'/tmp/lm/m{f:04d}.exr'
    if os.path.exists(p): continue
    t=time.time(); s.set(f,True); 
    for n in s.near:
        for o in n['e'].children: pass
    exr(sc,p); bpy.ops.render.render(write_still=True); print(f,round(time.time()-t,1),flush=True)
