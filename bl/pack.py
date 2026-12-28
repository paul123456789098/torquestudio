# geometry is built in the workspace and shipped as plain arrays; the Mac only bakes and renders
from kit import *
def dump(path,objs,info):
    d={}; L=[]
    for k,o in enumerate(objs):
        me=o.data; co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); ls=np.empty(len(me.polygons),np.int32); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_start',ls); me.polygons.foreach_get('loop_total',lt)
        vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); sm=np.empty(len(me.polygons),bool); me.polygons.foreach_get('use_smooth',sm)
        d[f'co{k}']=co; d[f'ls{k}']=ls; d[f'lt{k}']=lt; d[f'vi{k}']=vi; d[f'mi{k}']=mi.astype(np.uint8); d[f'sm{k}']=sm
        if 'uv1' in me.uv_layers: uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers['uv1'].data.foreach_get('uv',uv); d[f'uv{k}']=uv
        L.append(dict(name=o.name,mats=[(m.name.split('.')[0]) for m in me.materials],uv='uv1' in me.uv_layers,only=o.get('only','')))
    np.savez_compressed(path,info=json.dumps(dict(objs=L,**info)),**d); print('PACK',path,len(L),'objects',round(os.path.getsize(path)/1e6,2),'MB')
def load(path):
    z=np.load(path); info=json.loads(str(z['info'])); O={}
    for k,q in enumerate(info['objs']):
        me=bpy.data.meshes.new(q['name']); co=z[f'co{k}']; vi=z[f'vi{k}']; ls=z[f'ls{k}']; lt=z[f'lt{k}']
        me.vertices.add(len(co)//3); me.vertices.foreach_set('co',co); me.loops.add(len(vi)); me.loops.foreach_set('vertex_index',vi); me.polygons.add(len(ls)); me.polygons.foreach_set('loop_start',ls)
        try: me.polygons.foreach_set('loop_total',lt)
        except Exception: pass
        for m in q['mats']: me.materials.append(M(m))
        me.polygons.foreach_set('material_index',z[f'mi{k}'].astype(np.int32)); me.polygons.foreach_set('use_smooth',z[f'sm{k}'])
        if q['uv']: me.uv_layers.new(name='uv1').data.foreach_set('uv',z[f'uv{k}'])
        me.update(calc_edges=True); me.validate(); o=link(bpy.data.objects.new(q['name'],me)); O[q['name']]=o; o['only']=q['only']
    return O,info
