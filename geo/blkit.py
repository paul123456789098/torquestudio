# Blender side: load the npz frames, materials, light. Works in Blender 5.x on the Mac and with the bpy module.
import bpy, numpy as np, math, os
from mathutils import Vector, Matrix
S = .01     # mm to Blender units

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene

def B(v): v = np.asarray(v, float); return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)   # front looks at -Y, y is up

def mesh_obj(name, v, f, n=None, uvs=None, mat=None, scale=S):
    me = bpy.data.meshes.new(name); v = B(v)*scale
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype('f4').ravel())
    me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index', f.astype('i4').ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, len(f)*3, 3, dtype='i4')); 
    try: me.polygons.foreach_set('loop_total', np.full(len(f), 3, dtype='i4'))
    except Exception: pass
    for k, uv in (uvs or {}).items():
        l = me.uv_layers.new(name=k); l.data.foreach_set('uv', uv[f.ravel()].astype('f4').ravel())
    me.update(); me.validate(clean_customdata=False)
    me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    if n is not None:
        try: me.normals_split_custom_set_from_vertices(B(n).astype('f4').tolist())
        except Exception as e: print('normals', name, e)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o

def load(path, mats, parent=None, fold=0., scale=S):
    """fold 0: open, 1: closed. returns root empty and the objects"""
    d = np.load(path, allow_pickle=False); root = bpy.data.objects.new('root', None); bpy.context.scene.collection.objects.link(root); obs = []; piv = d['pivot']; fd = d['fold']
    E = {}
    for g, sx, a in (('tl', 1, -fd[0]), ('tr', -1, fd[1])):
        e = bpy.data.objects.new(g, None); bpy.context.scene.collection.objects.link(e); p = piv*[sx, 1, 1]; e.location = B(p)*scale; e.parent = root; e.rotation_euler = (0, 0, math.radians(a*fold)); E[g] = (e, p)
    for i in range(len(d['names'])):
        nm, mt, g = str(d['names'][i]), str(d['mats'][i]), str(d['grps'][i]); v = d[f'v{i}'].astype(float)
        if g in E: v = v-E[g][1]
        o = mesh_obj(nm, v, d[f'f{i}'], d[f'n{i}'], {'mm': d[f'uv{i}']}, mats(mt), scale); o.parent = E[g][0] if g in E else root; o['mat'] = mt; obs.append(o)
    if parent: root.parent = parent
    return root, obs

def node(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items():
        if k == 'inp':
            for a, b in v.items(): n.inputs[a].default_value = b
        else: setattr(n, k, v)
    return n

def principled(name, col, metal=0., rough=.4, **inp):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    for k, v in inp.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m

def area(name, loc, size, power, target=(0, 0, 0), col=(1, 1, 1), cam=False):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = col
    o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = cam; return o

def camera(loc, target, lens=85, sensor=36):
    c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_width = sensor; c.clip_start = .01; c.clip_end = 500
    o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o

def cycles(spp, w, h, gpu=True, denoise=True, bounces=8):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = denoise; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.cycles.max_bounces = bounces
    if gpu:
        p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
        for d in p.devices: d.use = (d.type == 'METAL')
        sc.cycles.device = 'GPU'
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'None'; return sc

def world(col=(1, 1, 1), k=.3):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = k; return w

def simple_mats():
    C = {}
    T = dict(alu=((.80, .81, .82), 1, .30), aluraw=((.72, .73, .74), 1, .36), polished=((.86, .87, .88), 1, .12), blasted=((.36, .38, .34), 1, .46), blackened=((.05, .052, .056), 1, .34), steel=((.62, .62, .62), 1, .2), steelp=((.74, .74, .74), 1, .13),
             nylon=((.018, .019, .021), 0, .52), rubber=((.01, .01, .01), 0, .6), black=((.012, .012, .013), 0, .4), silicone=((.75, .78, .8), 0, .25))
    def g(k):
        if k in C: return C[k]
        if k in ('lens', 'lensdark', 'lensbrown', 'mirror'):
            m = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial')
            t = nt.nodes.new('ShaderNodeBsdfTransparent'); q = {'lens': (.16, .165, .17), 'lensdark': (.09, .092, .1), 'lensbrown': (.16, .10, .055), 'mirror': (.12, .12, .125)}[k]; t.inputs[0].default_value = (*[c**.5 for c in q], 1)
            gl = nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02; fr = nt.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.52 if k != 'mirror' else 6.
            mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(fr.outputs[0], mx.inputs[0]); nt.links.new(t.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); C[k] = m; return m
        c, me, r = T[k]; kw = dict(Anisotropic=.5) if k == 'alu' else {}
        if k == 'silicone': kw = {'Transmission_Weight': .7, 'IOR': 1.41}
        C[k] = principled(k, c, me, r, **kw); return C[k]
    return g
