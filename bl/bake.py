# lightmaps: three-direction irradiance (sky set, and bounced-sun sets for several sun positions)
from kit import *
B3=[(-1/math.sqrt(6),1/math.sqrt(2),1/math.sqrt(3)),(-1/math.sqrt(6),-1/math.sqrt(2),1/math.sqrt(3)),(math.sqrt(2/3),0,1/math.sqrt(3))]
def frame(n):
    """site-space tangent frame, the same rule as in the shader"""
    n=np.asarray(n,float); flat=np.abs(n[:,1])>.707; T=np.where(flat[:,None],np.array([1.,0,0]),np.cross(np.array([0,1.,0]),n)); T-=n*(T*n).sum(1,keepdims=True); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    return T,np.cross(n,T)
def join(name,objs):
    for i,o in enumerate(objs):
        me=o.data; a=me.attributes.new('oid','INT','FACE'); a.data.foreach_set('value',np.full(len(me.polygons),i,np.int32))
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=name
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    return o
def unwrap(o,margin=.0025):
    sel(o); me=o.data
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    me.uv_layers.new(name='uv1'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=margin,area_weight=0,correct_aspect=False,scale_to_bounds=False)
    bpy.ops.uv.select_all(action='SELECT')
    try: bpy.ops.uv.pack_islands(rotate=True,margin=margin,shape_method='CONCAVE')
    except Exception as e: print('pack',e)
    bpy.ops.object.mode_set(mode='OBJECT')
def prep(o):
    me=o.data; nf=len(me.polygons); n=np.empty(nf*3,np.float32); me.polygons.foreach_get('normal',n); n=n.reshape(-1,3); ns=np.stack([n[:,0],n[:,2],-n[:,1]],1); T,B=frame(ns)
    for i,b in enumerate(B3):
        v=T*b[0]+B*b[1]+ns*b[2]; vb=np.stack([v[:,0],-v[:,2],v[:,1]],1).astype(np.float32); a=me.attributes.new(f'b{i}','FLOAT_VECTOR','FACE'); a.data.foreach_set('vector',vb.ravel())
    nodes=[]
    for s in range(len(me.materials)):
        m=me.materials[s].copy(); m.name=me.materials[s].name.split('.')[0]+'__bk'; m['src']=me.materials[s].name; me.materials[s]=m; N,L=m.node_tree.nodes,m.node_tree.links
        out=[x for x in N if x.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket
        at=N.new('ShaderNodeAttribute'); at.attribute_name='b0'; d=N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.8,.8,.8,1); L.new(at.outputs['Vector'],d.inputs['Normal'])
        lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); L.new(src,mx.inputs[1]); L.new(d.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
        t=N.new('ShaderNodeTexImage'); uv=N.new('ShaderNodeUVMap'); uv.uv_map='uv1'; L.new(uv.outputs[0],t.inputs[0]); N.active=t; nodes.append((at,t,N))
    return nodes
def bake_zone(name,o,res,suns,power,color,skystr,spp=(256,256),dust=.6,ozone=2.2,vis=None):
    """suns: list of (az,el). Writes <name>_S.npy (res,res,3basis,3rgb) and <name>_B<k>.npy"""
    sc=bpy.context.scene; sc.cycles.use_denoising=False; nodes=prep(o); im=bpy.data.images.new('bk_'+name,res,res,float_buffer=True,alpha=False)
    for a,t,N in nodes: t.image=im; N.active=t; t.select=True
    sc.render.bake.margin=0; sc.render.bake.use_clear=True; sel(o)
    def run(pf,n):
        out=np.zeros((res,res,3,3),np.float32); sc.cycles.samples=n
        for i in range(3):
            for a,t,N in nodes: a.attribute_name=f'b{i}'
            sc.cycles.seed=i*7+1; bpy.ops.object.bake(type='DIFFUSE',pass_filter=pf,margin=0,use_clear=True)
            b=np.empty(res*res*4,np.float32); im.pixels.foreach_get(b); out[:,:,i]=b.reshape(res,res,4)[...,:3]
        return out
    t0=time.time(); az,el=suns[0]; sky(az,el,skystr,dust,ozone); s=sun(az,el,power,color); s.hide_render=True
    S=run({'DIRECT','INDIRECT'},spp[0]); np.save(f'{OUT}/{name}_S.npy',S.astype(np.float16)); print('BAKE',name,'sky',round(time.time()-t0,1),'s mean',S.mean())
    bpy.data.objects.remove(s,do_unlink=True); w=sc.world; bg=w.node_tree.nodes['Background']; st=bg.inputs[1].default_value; bg.inputs[1].default_value=0
    if vis: vis('sun')
    for k,(az,el) in enumerate(suns):
        t0=time.time(); s=sun(az,el,power,color); B=run({'INDIRECT'},spp[1]); np.save(f'{OUT}/{name}_B{k}.npy',B.astype(np.float16)); print('BAKE',name,'bounce',k,round(time.time()-t0,1),'s mean',B.mean()); bpy.data.objects.remove(s,do_unlink=True)
    bg.inputs[1].default_value=st
def export(name,o,meta=None):
    me=o.data; me.calc_loop_triangles(); nt=len(me.loop_triangles); vi=np.empty(nt*3,np.int32); li=np.empty(nt*3,np.int32); pi=np.empty(nt,np.int32)
    me.loop_triangles.foreach_get('vertices',vi); me.loop_triangles.foreach_get('loops',li); me.loop_triangles.foreach_get('polygon_index',pi)
    co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv1'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
    cn=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
    mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); oid=np.zeros(len(me.polygons),np.int32)
    if 'oid' in me.attributes: me.attributes['oid'].data.foreach_get('value',oid)
    p=co[vi]; n=cn[li]; f=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1)
    names=[(m.get('src') or m.name).split('.')[0] if m else '' for m in me.materials]
    np.savez_compressed(f'{OUT}/{name}_geo.npz',p=f(p).astype(np.float32),n=f(n).astype(np.float32),uv=uv[li].astype(np.float32),m=mi[pi].repeat(3).astype(np.uint8),o=oid[pi].repeat(3).astype(np.uint16),names=np.array(names),meta=json.dumps(meta or {})); print('EXPORT',name,nt,'tris',names)
