"""Orient, bake vertex AO, and write GLB (material names carry the finish)."""
import bpy, numpy as np, bl
def fix_winding(g):
    """make triangle winding agree with the supplied normals"""
    v,f,n=g.get() if hasattr(g,'get') else g
    w=(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])*n.mean(1)).sum(1)<0
    f=f.copy(); n=n.copy(); f[w]=f[w][:,::-1]; n[w]=n[w][:,::-1]; return v,f,n
def bake_ao(objs, spp=64, dist=.6, gpu=False):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=False
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.light_settings.distance=dist
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        me=o.data; a=me.color_attributes.get('Col') or me.color_attributes.new('Col','BYTE_COLOR','POINT'); me.color_attributes.active_color=a; o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    sc.render.bake.target='VERTEX_COLORS'
    bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
def glb(path, objs=None):
    bpy.ops.object.select_all(action='DESELECT')
    if objs:
        for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=bool(objs),export_yup=False,export_apply=False,export_normals=True,export_texcoords=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False)

# ---------- own container: exact object space, no loader, small ----------
def dump(path, objs, groups=None, over=None):
    """raw mesh dump for pack.mjs: int16 positions in a per-mesh box, 10-bit-ish normals, 4 colour bytes"""
    import json
    head=[]; blob=bytearray()
    for o in objs:
        me=o.data; n=len(me.vertices); co=np.empty(n*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        me.calc_loop_triangles(); nt=len(me.loop_triangles); tl=np.empty(nt*3,np.int32); me.loop_triangles.foreach_get('loops',tl); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv)
        cn=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
        ca=me.color_attributes.get('Col'); 
        if ca is not None:
            c=np.empty(len(ca.data)*4,np.float32); ca.data.foreach_get('color',c); c=c.reshape(-1,4); c=c if ca.domain=='CORNER' else c[lv]
        else: c=np.ones((len(lv),4),np.float32)
        if over and o.name in over: c=c.copy(); c[:,1:3]=over[o.name](co)[lv]
        lo,hi=co.min(0),co.max(0); ce=(lo+hi)/2; hs=float(max((hi-lo).max()/2,1e-6))
        q=np.round((co-ce)/hs*32767).astype(np.int16)[lv]; nq=np.round(np.clip(cn,-1,1)*127).astype(np.int8); cq=np.round(np.clip(c,0,1)*255).astype(np.uint8)
        rec=np.zeros(len(lv),dtype=[('p','<i2',3),('w','<i2'),('n','i1',3),('m','i1'),('c','u1',4)]); rec['p']=q; rec['n']=nq; rec['c']=cq
        u,inv=np.unique(rec.view('V16').ravel(),return_inverse=True); ix=inv.ravel()[tl].astype(np.uint32).reshape(-1,3)
        ok=(ix[:,0]!=ix[:,1])&(ix[:,1]!=ix[:,2])&(ix[:,0]!=ix[:,2]); ix=ix[ok]
        head.append(dict(name=o.name,mat=(me.materials[0].name if me.materials and me.materials[0] else ''),pivot=[round(float(x),6) for x in o.matrix_world.translation],center=[float(x) for x in ce],scale=hs,verts=len(u),tris=len(ix),off=len(blob),group=(groups or {}).get(o.name,'')))
        blob+=u.tobytes(); blob+=ix.astype('<u4').tobytes()
    open(path+'.json','w').write(json.dumps(head)); open(path+'.bin','wb').write(bytes(blob)); print('DUMP',path,len(objs),'meshes',sum(h['verts'] for h in head),'verts',sum(h['tris'] for h in head),'tris')
