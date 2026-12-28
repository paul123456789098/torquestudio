# Occlusion again, from the finished meshes, looking both ways along the normal, so parts whose faces were turned inside out are no longer black: python3 ao.py <dir> name...
import sys, os, struct, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy
from dm import NT, reset, link, only
D = sys.argv[1]; SZ = 1024
for n in sys.argv[2:]:
    T0 = time.time(); s = reset(40); s.cycles.use_denoising = False; b = open(f'{D}/{n}.raw', 'rb').read(); V, I = struct.unpack('<II', b[:8]); o = 8
    f = lambda k: (np.frombuffer(b, '<f4', V*k, o).reshape(V, k).copy(), o+V*k*4)
    P, o = f(3); N, o = f(3); U, o = f(2); ix = np.frombuffer(b, '<u4', I, o).reshape(-1, 3).astype(np.int32)
    m = bpy.data.meshes.new(n); m.vertices.add(V); m.vertices.foreach_set('co', P.astype(np.float32).ravel()); m.loops.add(I); m.loops.foreach_set('vertex_index', ix.ravel()); m.polygons.add(len(ix)); m.polygons.foreach_set('loop_start', np.arange(0, I, 3, dtype=np.int32)); m.polygons.foreach_set('loop_total', np.full(len(ix), 3, np.int32)); m.update(calc_edges=True)
    u = m.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', U[ix.ravel()].astype(np.float32).ravel()); m.polygons.foreach_set('use_smooth', np.ones(len(ix), bool)); m.normals_split_custom_set_from_vertices((N/np.maximum(1e-6, np.linalg.norm(N, axis=1, keepdims=True))).tolist())
    t = NT('ao'); a = t.n('AmbientOcclusion', samples=16); c = t.n('AmbientOcclusion', samples=16, inside=True); ds = float(os.environ.get('DIST', 20)); a.inputs['Distance'].default_value = c.inputs['Distance'].default_value = ds; q = t.n('CombineColor'); t.put(q.inputs[0], a.outputs['AO']); t.put(q.inputs[1], c.outputs['AO']); e = t.n('Emission'); t.put(e.inputs[0], q.outputs[0]); t.put(t.out.inputs[0], e.outputs[0]); m.materials.append(t.mt); ob = link(bpy.data.objects.new(n, m))
    im = bpy.data.images.new('b', SZ, SZ, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; k = t.n('TexImage', image=im); t.t.nodes.active = k; k.select = True; s.cycles.samples = 6; s.render.bake.margin = 8; only(ob); bpy.ops.object.bake(type='EMIT', use_clear=True); im.filepath_raw = f'{D}/{n}_ao.png'; im.file_format = 'PNG'; im.save()
    print('AO', n, round(time.time()-T0, 1), 's', flush=True)
