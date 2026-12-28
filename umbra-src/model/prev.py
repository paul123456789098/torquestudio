# quick clay previews on the cpu: python prev.py file.npz view1,view2 [w] [spp]
import bpy, numpy as np, sys, math, time
from mathutils import Vector, Matrix
fn=sys.argv[1]; views=sys.argv[2].split(','); W=int(sys.argv[3]) if len(sys.argv)>3 else 900; spp=int(sys.argv[4]) if len(sys.argv)>4 else 12
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
COL={'lower':(.78,.74,.66),'upper':(.84,.81,.74),'insole':(.1,.1,.12),'trim':(.012,.012,.014),'rubber':(.03,.03,.034),'plate':(.02,.02,.022),'shell':(.62,.62,.64),'tongue':(.8,.79,.77),'cage':(.55,.12,.05),'lace':(.85,.83,.8),'liner':(.08,.085,.11),'clip':(.02,.022,.035)}
RO={'trim':.15,'plate':.2,'rubber':.6}
d=np.load(fn)
for k in [k[:-2] for k in d.files if k.endswith('_v')]:
    v=d[k+'_v']; f=d[k+'_f']; me=bpy.data.meshes.new(k)
    me.vertices.add(len(v)); me.vertices.foreach_set('co',(v*.01).astype(np.float32).ravel()); n=f.shape[1]
    me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,n,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update(); me.validate()
    o=bpy.data.objects.new(k,me); sc.collection.objects.link(o); m=bpy.data.materials.new(k); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*COL.get(k.split('_')[0],(.6,.6,.6)),1); b.inputs['Roughness'].default_value=RO.get(k,.55); me.materials.append(m)
if 'nofloor' not in sys.argv:
    bpy.ops.mesh.primitive_plane_add(size=60,location=(1.5,0,0)); m=bpy.data.materials.new('fl'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.045,.05,.06,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.35; bpy.context.object.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.055,.07,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.4
def area(loc,tgt,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
c0=(1.5,0,.6)
area((-.5,-3.4,5.0),c0,2.6,330); area((5.2,-2.5,1.4),c0,1.4,120,(1,.62,.42)); area((1.5,4.5,3.2),c0,2.5,170,(.75,.85,1)); area((1.5,-1,-4),c0,3,60)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
V={'side':((1.5,-14,.62),(1.5,0,.62),85),'sideup':((1.5,-14,.95),(1.5,0,.72),85),'med':((1.5,14,.62),(1.5,0,.62),85),'top':((1.52,0,14),(1.52,0,0),80),'bot':((1.52,0,-14),(1.52,0,0),80),'q':((6.8,-7.2,2.6),(1.55,0,.45),70),'qb':((-5.2,-7.2,2.4),(1.4,0,.5),70),'front':((14,0,1.6),(1.5,0,.6),85),'back':((-12,0,1.6),(1.5,0,.6),85),'macro':((2.2,-3.6,.7),(1.62,-.4,.30),75),'heel':((-1.6,-4.4,1.2),(.45,-.2,.4),75),'under':((4.6,-5.2,-5.2),(1.5,0,.2),70),'topq':((3.6,-4.6,7.8),(1.6,0,.5),70)}
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.device='CPU'; sc.cycles.max_bounces=4
sc.view_settings.view_transform='AgX'; sc.render.resolution_x=W; sc.render.resolution_y=int(W*.56); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=88
for vn in views:
    p,t,fl=V[vn]; co.location=p; q=(Vector(t)-Vector(p)); 
    co.rotation_euler=q.to_track_quat('-Z','Y').to_euler() if vn not in('top','bot') else ((0,0,0) if vn=='top' else (math.pi,0,0))
    cam.lens=fl; t0=time.time()
    if 'nofloor' not in sys.argv and bpy.data.objects.get('Plane'): bpy.data.objects['Plane'].hide_render=vn in('bot','under')
    sc.render.filepath=f'/home/claude/umbra/out/p_{vn}.jpg'; bpy.ops.render.render(write_still=True); print(vn,'%.1fs'%(time.time()-t0))
