# Cycles reference of the hero glass, same pose, camera and studio as the browser version
import os
import json; exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_clover/studio.py') if 'os' in globals() else __import__('os').path.expanduser('~/claude-blend/assets/re_clover/studio.py')).read(),'studio','exec'))
RX=int(os.environ.get('RX','1512')); SP=int(os.environ.get('RS','700')); TAG=os.environ.get('RT','ref'); sc=reset(RX,round(RX*827/1512),SP,'Khronos PBR Neutral'); sc.render.film_transparent=False
c=sc.cycles; c.caustics_reflective=True; c.caustics_refractive=True; c.blur_glossy=.3; c.sample_clamp_indirect=30
room(); P=json.load(open(A+'/ref_pose.json'))['g']; G=glassmat((.0036,.00145,.00034))
def qr(q,v): q=np.array(q); u=q[:3]; return v+2*np.cross(u,np.cross(u,v)+q[3]*v)
L=np.load(A+'/leafmesh.npz'); S=np.load(A+'/stemmesh.npz')
def add(n,v,f,ci,q):
    w=np.array(ci[:3])+qr(q,v.astype(np.float64))*ci[3]; w=np.stack([w[:,0],-w[:,1],w[:,2]],1)*PX; me=bpy.data.meshes.new(n); k=f.shape[1]; f=f[:,::-1]; me.vertices.add(len(w)); me.vertices.foreach_set('co',w.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.update(calc_edges=True); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.data.materials.append(G)
    b=bpy.context.evaluated_depsgraph_get(); me.calc_loop_triangles(); import bmesh as bm_; bm=bm_.new(); bm.from_mesh(me); vol=bm.calc_volume(signed=True); bm.free(); print('vol',n,vol,flush=True)
    if vol<0: me.flip_normals()
for i in range(4): add('leaf%d'%i,L['v'],L['f'],P['c'][i],P['q'][i])
add('stem',S['v'],S['q'],P['c'][4],P['q'][4])
cam=bpy.data.cameras.new('c'); cam.angle=2*math.atan(756/2400); cam.clip_start=.0005; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); co.location=(0,0,2400*PX); sc.camera=co
for o in list(sc.objects):
    if o.name.startswith(('cam','boom')) and o.name!='c': o.visible_camera=False
bpy.data.objects['cam'].hide_render=True
for o in sc.objects:
    if o.type=='MESH' and o.location.z>.55 and abs(o.location.x)<.2 and abs(o.location.y)<.2 and o.name.startswith('Cyl'): o.hide_render=True
sc.render.image_settings.file_format='PNG'; sc.render.filepath=f'{O}/{TAG}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('REF ok',round(time.time()-t,1),flush=True)
