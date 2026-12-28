# surgical cloth: more fabric than room, let it buckle, press it with the book. 1 unit = 10 cm while simulating
import bpy,numpy as np,time,sys,math
t=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.gravity=(0,0,-9.81); NX,NY=260,220; SX,SY=7.4,6.2
rng=np.random.default_rng(5); xs=np.linspace(-SX/2,SX/2,NX); ys=np.linspace(-SY/2,SY/2,NY); X,Y=np.meshgrid(xs,ys)
def link(o): sc.collection.objects.link(o); return o
Z=.16+.05*np.sin(X*2.1+1.3*np.sin(Y*1.2))*np.cos(Y*1.7+.6)+.03*np.sin(X*4.3-Y*3.1+1)+.02*np.sin(-X*3.1-Y*5.2)+rng.normal(0,.0015,X.shape)
V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1); I=np.arange(NX*NY).reshape(NY,NX); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('d'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True); o=link(bpy.data.objects.new('d',me))
bpy.ops.mesh.primitive_plane_add(size=30); fl=bpy.context.object; fl.modifiers.new('c','COLLISION'); fl.collision.thickness_outer=.008; fl.collision.cloth_friction=9
bpy.ops.mesh.primitive_cube_add(size=1); bk=bpy.context.object; bk.scale=(2.14,1.54,.36); bk.modifiers.new('c','COLLISION'); bk.collision.thickness_outer=.01; bk.collision.cloth_friction=20
bk.location=(0,0,1.4); bk.keyframe_insert('location',frame=30); bk.location=(0,0,.18+.012); bk.keyframe_insert('location',frame=70)
m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=8; s.mass=.18; s.tension_stiffness=18; s.compression_stiffness=18; s.shear_stiffness=6; s.bending_stiffness=.10; s.tension_damping=6; s.compression_damping=6; s.shear_damping=6; s.bending_damping=.6; s.air_damping=1.5; s.shrink_min=-.055; s.time_scale=1.
m.collision_settings.collision_quality=3; m.collision_settings.distance_min=.008; m.collision_settings.use_self_collision=False
m.point_cache.frame_start=1; m.point_cache.frame_end=130
for f in range(1,131):
    sc.frame_set(f)
    if f%10==0:
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); P=np.empty(len(V)*3,np.float32); e.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); print(f,'%.0fs'%(time.time()-t),'z',P[:,2].min(),P[:,2].max(),flush=True); np.save('/home/claude/film/geo/drape.npy',P.reshape(NY,NX,3))
        if time.time()-t>500: break
