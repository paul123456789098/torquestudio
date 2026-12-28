# Shared helpers: node shorthand, mesh from arrays, bake (colour / roughness-metal-ao / normal), raw mesh export, look-dev room.
import bpy, bmesh, math, os, sys, json, struct, time
import numpy as np
from mathutils import Vector, Matrix
MAC = sys.platform == 'darwin'
ROOT = os.path.expanduser('~/claude-blend/assets/re_domain') if MAC else os.path.dirname(os.path.abspath(__file__))
OUT = os.path.expanduser('~/claude-blend/out/re_domain') if MAC else '/home/claude/work/bl'
os.makedirs(OUT, exist_ok=True); FAST = bool(os.environ.get('DM_FAST'))
F = ROOT + '/fonts/'; TX = ROOT + '/tex/'
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]; return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
TEAL, ORANGE, CREAM = lin('00303C'), lin('FF6B1A'), lin('F8F6F2')
def reset(spp=64):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'
    if MAC:
        sys.path.append(os.path.expanduser('~/claude-blend/assets')); import cgpu; cgpu.enable(spp)
    s.cycles.samples = spp; s.unit_settings.scale_length = 0.001; return s
def link(o): bpy.context.scene.collection.objects.link(o); return o
def only(*os_):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]
class NT:  # tiny node language; every call returns an output socket
    def __init__(s, name):
        s.mt = bpy.data.materials.new(name); s.mt.use_nodes = True; s.t = s.mt.node_tree; s.t.nodes.clear(); s.out = s.t.nodes.new('ShaderNodeOutputMaterial'); s.ch = {}
    def n(s, k, **p):
        o = s.t.nodes.new('ShaderNode'+k)
        for a, b in p.items(): setattr(o, a, b)
        return o
    def put(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, (tuple, list)): sock.default_value = tuple(v)+(1,) if len(v) == 3 and len(sock.default_value) == 4 else tuple(v)
        else:
            try: sock.default_value = v
            except TypeError: sock.default_value = (v,)*len(sock.default_value)
    def obj(s): return s.n('TexCoord').outputs['Object']
    def uv(s, name=None): return s.n('UVMap', uv_map=name).outputs[0] if name else s.n('TexCoord').outputs['UV']
    def attr(s, name, out='Color'): return s.n('Attribute', attribute_name=name).outputs[out]
    def m(s, op, a, b=None, c=None, clamp=False):
        o = s.n('Math', operation=op, use_clamp=clamp); s.put(o.inputs[0], a)
        if b is not None: s.put(o.inputs[1], b)
        if c is not None: s.put(o.inputs[2], c)
        return o.outputs[0]
    def add(s, a, b): return s.m('ADD', a, b)
    def mul(s, a, b): return s.m('MULTIPLY', a, b)
    def v(s, op, a, b=None):
        o = s.n('VectorMath', operation=op); s.put(o.inputs[0], a)
        if b is not None: s.put(o.inputs[1], b)
        return o.outputs['Value'] if op in ('LENGTH', 'DOT_PRODUCT', 'DISTANCE') else o.outputs[0]
    def scale(s, a, k): return s.v('MULTIPLY', a, k if isinstance(k, (tuple, list)) else (k, k, k))
    def sep(s, a): o = s.n('SeparateXYZ'); s.put(o.inputs[0], a); return o.outputs
    def comb(s, x=0., y=0., z=0.):
        o = s.n('CombineXYZ'); [s.put(o.inputs[i], q) for i, q in enumerate((x, y, z))]; return o.outputs[0]
    def noise(s, vec, sc=5., det=2., ro=.5, dist=0., out=0, dim='3D'):
        o = s.n('TexNoise', noise_dimensions=dim); s.put(o.inputs['Vector'], vec); s.put(o.inputs['Scale'], sc); s.put(o.inputs['Detail'], det); s.put(o.inputs['Roughness'], ro); s.put(o.inputs['Distortion'], dist); return o.outputs[out]
    def vor(s, vec, sc=5., feat='F1', out='Distance', rnd=1.):
        o = s.n('TexVoronoi', feature=feat); s.put(o.inputs['Vector'], vec); s.put(o.inputs['Scale'], sc); s.put(o.inputs['Randomness'], rnd); return o.outputs[out]
    def ramp(s, f, stops, mode='LINEAR'):
        o = s.n('ValToRGB'); s.put(o.inputs[0], f); r = o.color_ramp; r.interpolation = mode
        while len(r.elements) < len(stops): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, stops): e.position = p; e.color = (*c, 1) if isinstance(c, tuple) else (c, c, c, 1)
        return o.outputs[0]
    def mr(s, v, a, b, c=0., d=1., sm=False):
        o = s.n('MapRange', interpolation_type='SMOOTHSTEP' if sm else 'LINEAR'); [s.put(o.inputs[i], q) for i, q in enumerate((v, a, b, c, d))]; return o.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        o = s.n('Mix', data_type='RGBA', blend_type=mode, clamp_factor=True); s.put(o.inputs[0], f); s.put(o.inputs[6], a); s.put(o.inputs[7], b); return o.outputs[2]
    def img(s, path, vec=None, srgb=True, ext='REPEAT'):
        o = s.n('TexImage', extension=ext); o.image = bpy.data.images.load(path, check_existing=True); o.image.colorspace_settings.name = 'sRGB' if srgb else 'Non-Color'
        if vec is not None: s.put(o.inputs[0], vec)
        return o.outputs[0]
    def ao(s, d=8.):
        if FAST: return s.n('Value').outputs[0] if False else s.mr(.5, 0., .5)
        o = s.n('AmbientOcclusion', samples=16); s.put(o.inputs['Distance'], d); return o.outputs['AO']
    def edge(s, r=1.5): # worn edges: how far the rounded normal leans from the true one
        if FAST: return s.mr(0., 0., 1.)
        b = s.n('Bevel', samples=8); s.put(b.inputs[0], r); g = s.n('NewGeometry'); return s.m('SUBTRACT', 1., s.v('DOT_PRODUCT', b.outputs[0], g.outputs['Normal']))
    def done(s, col, rough=.5, metal=0., h=None, hd=1., coat=0., coat_r=.1, sheen=0., sss=0., sss_r=(1, .4, .2), trans=0., aniso=0.):
        b = s.b = s.n('BsdfPrincipled'); s.put(b.inputs['Base Color'], col); s.put(b.inputs['Roughness'], rough); s.put(b.inputs['Metallic'], metal); s.put(b.inputs['Coat Weight'], coat); s.put(b.inputs['Coat Roughness'], coat_r); s.put(b.inputs['Sheen Weight'], sheen); s.put(b.inputs['Subsurface Weight'], sss); s.put(b.inputs['Transmission Weight'], trans)
        if sss: b.inputs['Subsurface Radius'].default_value = sss_r; b.inputs['Subsurface Scale'].default_value = 3
        if h is not None: bp = s.n('Bump'); s.put(bp.inputs['Height'], h); s.put(bp.inputs['Distance'], hd); s.put(bp.inputs['Strength'], 1.); s.put(b.inputs['Normal'], bp.outputs[0])
        s.t.links.new(b.outputs[0], s.out.inputs[0]); s.ch = dict(col=col, rough=rough, metal=metal); REG[s.mt.name] = s; return s.mt
REG = {}
def mesh(name, v, f, uv=None, mat=None, smooth=True, cols=None):
    me = bpy.data.meshes.new(name); v = np.asarray(v, np.float32); me.from_pydata(v.tolist(), [], [tuple(int(i) for i in q) for q in f]); me.update()
    if uv is not None: l = me.uv_layers.new(name='UV'); idx = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', idx); l.data.foreach_set('uv', np.asarray(uv, np.float32)[idx].ravel())
    if cols is not None: a = me.color_attributes.new(name='Col', type='FLOAT_COLOR', domain='POINT'); c = np.ones((len(v), 4), np.float32); c[:, :np.asarray(cols).shape[1]] = cols; a.data.foreach_set('color', c.ravel())
    o = link(bpy.data.objects.new(name, me))
    if mat: me.materials.append(mat)
    if smooth: me.shade_smooth()
    return o
def grid(nu, nv, closed_u=False, closed_v=False):
    f = []; mu = nu if closed_u else nu-1; mv = nv if closed_v else nv-1
    for i in range(mu):
        for j in range(mv): f.append((i*nv+j, ((i+1) % nu)*nv+j, ((i+1) % nu)*nv+(j+1) % nv, i*nv+(j+1) % nv))
    return f
def lathe(name, prof, seg=96, mat=None, uvscale=None):
    p = np.asarray(prof, float); a = np.linspace(0, 2*np.pi, seg+1); L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; L /= L[-1]
    v = np.stack([np.outer(np.cos(a), p[:, 0]), np.outer(np.sin(a), p[:, 0]), np.outer(np.ones(seg+1), p[:, 1])], -1).reshape(-1, 3); uv = np.stack([np.repeat(a/(2*np.pi), len(p)), np.tile(L, seg+1)], 1)
    f = [(q[0], q[1], q[2], q[3]) for q in grid(seg+1, len(p))]; return mesh(name, v, f, uv, mat)
def spline(pts, n=200, closed=False):  # Catmull-Rom through points, even arc length
    p = np.asarray(pts, float); q = np.vstack([p[-1:], p, p[:2]]) if closed else np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); o = []
    for i in range(1, len(q)-2):
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]; a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    o = np.vstack(o+[q[-2][None]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]; s = np.linspace(0, L[-1], n); return np.stack([np.interp(s, L, o[:, k]) for k in range(o.shape[1])], 1)
def sweep(path, r, seg=12, closed=False, twist=0., cap=True):  # tube around a path, parallel transport
    p = np.asarray(path, float); n = len(p); t = np.gradient(p, axis=0) if not closed else np.roll(p, -1, 0)-np.roll(p, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None]; u = np.cross(t[0], [0.123, .456, .88]); u /= np.linalg.norm(u); U = [u]
    for i in range(1, n): w = U[-1]-t[i]*np.dot(U[-1], t[i]); U.append(w/np.linalg.norm(w))
    U = np.array(U); V = np.cross(t, U); a = np.linspace(0, 2*np.pi, seg, endpoint=False)[None, :]+np.linspace(0, twist, n)[:, None]; r = np.broadcast_to(np.asarray(r, float).reshape(-1, 1) if np.ndim(r) else r, (n, 1))
    v = p[:, None]+(np.cos(a)[..., None]*U[:, None]+np.sin(a)[..., None]*V[:, None])*r[..., None]; f = grid(n, seg, closed, True); v = v.reshape(-1, 3); uv = np.stack([np.repeat(np.linspace(0, 1, n), seg), np.tile(np.arange(seg)/seg, n)], 1)
    if cap and not closed: v = np.vstack([v, p[:1], p[-1:]]); uv = np.vstack([uv, [[0, 0], [1, 0]]]); c = n*seg; f += [(c, (j+1) % seg, j) for j in range(seg)]+[(c+1, (n-1)*seg+j, (n-1)*seg+(j+1) % seg) for j in range(seg)]
    return v, f, uv
def tube(name, path, r, mat=None, seg=12, closed=False, twist=0.): v, f, uv = sweep(path, r, seg, closed, twist); return mesh(name, v, f, uv, mat)
def slab(name, loops, depth, bev, mat=None, seg=4, res=1):  # flat outline (x,z) with holes, thickness along y, rounded edges
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = max(depth/2-bev, 1e-4); c.bevel_depth = bev; c.bevel_resolution = seg; c.offset = -bev
    for L in loops:
        s = c.splines.new('POLY'); s.points.add(len(L)-1); s.use_cyclic_u = True
        for p, q in zip(s.points, L): p.co = (q[0], q[1], 0, 1)
    o = link(bpy.data.objects.new(name, c)); o.rotation_euler = (math.pi/2, 0, 0); only(o); bpy.ops.object.convert(target='MESH'); o = bpy.context.object; bpy.ops.object.transform_apply(rotation=True); weld(o); o.data.materials.clear()
    if mat: o.data.materials.append(mat)
    smooth(o, 38); return o
def weld(o, d=1e-4): bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=d); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
def smooth(o, ang=40):
    only(o); bpy.ops.object.shade_smooth()
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang))
    except Exception: pass
def box(name, size, bev, mat=None, loc=(0, 0, 0), seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.harden_normals = False
    apply(o); o.data.shade_smooth(); smooth(o, 50)
    if mat: o.data.materials.append(mat)
    return o
def apply(o):
    only(o)
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
def join(objs, name): only(*objs); bpy.ops.object.join(); o = bpy.context.object; o.name = name; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); return o
def unwrap(o, margin=.004, ang=66, method='smart'):
    only(o)
    while len(o.data.uv_layers) > 0: o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name='UV'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(ang), island_margin=margin, area_weight=0., correct_aspect=True, scale_to_bounds=False)
    try: bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin, rotate=True)
    except Exception as e: print('pack', e)
    bpy.ops.object.mode_set(mode='OBJECT')
def pack(o, margin=.004):
    only(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
def bake(o, name, size=2048, spp=24, ao=True, aod=20.):
    if FAST: size, spp = (1024 if not isinstance(size, tuple) else (size[0]//2, size[1]//2)), 2
    if os.environ.get("DM_SIZE") and not isinstance(size, tuple): size = int(os.environ["DM_SIZE"])
    wd, hg = size if isinstance(size, tuple) else (size, size); size = max(wd, hg)
    s = bpy.context.scene; s.render.bake.margin = max(6, size//170); s.render.bake.use_selected_to_active = False; s.cycles.use_denoising = False; mats = [m for m in o.data.materials if m]; T0 = time.time()
    def run(img, kind):
        for m in mats: n = m.node_tree.nodes; t = n.get('BK') or n.new('ShaderNodeTexImage'); t.name = 'BK'; t.image = img; n.active = t; t.select = True
        only(o); s.render.bake.normal_space = 'TANGENT'; bpy.ops.object.bake(type=kind, use_clear=True)
    def new(nm, cs): i = bpy.data.images.new(nm, wd, hg, float_buffer=False); i.colorspace_settings.name = cs; return i
    def emit(fn):
        old = []
        for m in mats:
            q = REG[m.name]; e = q.n('Emission'); q.put(e.inputs[0], fn(q)); old.append((q, q.out.inputs[0].links[0].from_socket, e)); q.t.links.new(e.outputs[0], q.out.inputs[0])
        return old
    def undo(old):
        for q, k, e in old: q.t.links.new(k, q.out.inputs[0]); q.t.nodes.remove(e)
    s.cycles.samples = max(4, spp//3); ic = new(name+'_c', 'sRGB'); k = emit(lambda q: q.ch['col'] if not isinstance(q.ch['col'], float) else (q.ch['col'],)*3); run(ic, 'EMIT'); undo(k)
    def orm(q):
        c = q.n('CombineColor'); q.put(c.inputs[0], q.ao(aod) if ao else 1.); q.put(c.inputs[1], q.ch['rough']); q.put(c.inputs[2], q.ch['metal']); return c.outputs[0]
    s.cycles.samples = spp; io = new(name+'_o', 'Non-Color'); k = emit(orm); run(io, 'EMIT'); undo(k)
    s.cycles.samples = spp; inn = new(name+'_n', 'Non-Color'); run(inn, 'NORMAL')
    for i in (ic, io, inn): i.filepath_raw = f'{OUT}/{i.name}.png'; i.file_format = 'PNG'; i.save()
    for m in mats: m.node_tree.nodes.remove(m.node_tree.nodes['BK'])
    print('baked', name, size, round(time.time()-T0, 1), 's')
def save(o, name, extra=None, col=None):  # web axes: x right, y up, z to the viewer
    d = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d.calc_loop_triangles(); nl = len(d.loops); vi = np.empty(nl, np.int32); d.loops.foreach_get('vertex_index', vi); co = np.empty(len(d.vertices)*3, np.float32); d.vertices.foreach_get('co', co); co = co.reshape(-1, 3); nr = np.empty(nl*3, np.float32); d.corner_normals.foreach_get('vector', nr); nr = nr.reshape(-1, 3); uv = np.zeros(nl*2, np.float32)
    if d.uv_layers: d.uv_layers.active.data.foreach_get('uv', uv)
    uv = uv.reshape(-1, 2); vc = np.asarray(col, np.float32)[vi] if col is not None else None; tr = np.empty(len(d.loop_triangles)*3, np.int32); d.loop_triangles.foreach_get('loops', tr); p = co[vi]; key = np.concatenate([np.round(p*2000), np.round(nr*200), np.round(uv*16384)], 1).astype(np.int64); _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel()
    P = p[first][:, [0, 2, 1]]*[1, 1, -1]; Nn = nr[first][:, [0, 2, 1]]*[1, 1, -1]; I = inv[tr].astype(np.uint32); t = I.reshape(-1, 3); t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    with open(f'{OUT}/{name}.raw', 'wb') as fh: fh.write(struct.pack('<II', len(P), t.size)); fh.write(P.astype('<f4').tobytes()); fh.write(Nn.astype('<f4').tobytes()); fh.write(uv[first].astype('<f4').tobytes()); fh.write(t.astype('<u4').tobytes()); vc is not None and fh.write(vc[first].astype('<f4').tobytes())
    b = [P.min(0).round(2).tolist(), P.max(0).round(2).tolist()]; json.dump(dict(v=len(P), t=len(t), b=b, col=vc is not None, **(extra or {})), open(f'{OUT}/{name}.json', 'w')); print('mesh', name, len(P), 'v', len(t), 't', b)
def vao(o, spp=48, dist=14.):
    if FAST: return np.ones(len(o.data.vertices), np.float32)*.8
    return vao_(o, spp, dist)
def vao_(o, spp=48, dist=14.): # occlusion per vertex, for things too fine to unwrap
    s = bpy.context.scene; me = o.data; n = 'AO_'; a = me.color_attributes.get(n) or me.color_attributes.new(name=n, type='FLOAT_COLOR', domain='POINT'); me.color_attributes.active_color = a; me.attributes.active_color = a; s.render.bake.target = 'VERTEX_COLORS'; s.cycles.samples = spp; w = s.world or bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = dist; only(o); bpy.ops.object.bake(type='AO'); s.render.bake.target = 'IMAGE_TEXTURES'; c = np.empty(len(me.vertices)*4, np.float32); me.color_attributes[n].data.foreach_get('color', c); return c.reshape(-1, 4)[:, 0]
def room(o, path, size=(900, 900), spp=48, dist=None, tilt=8, turn=-24, wall=CREAM, fit=1.25, lens=70):
    if FAST: return
    return room_(o, path, size, spp, dist, tilt, turn, wall, fit, lens)
def room_(o, path, size=(900, 900), spp=48, dist=None, tilt=8, turn=-24, wall=CREAM, fit=1.25, lens=70):
    s = bpy.context.scene; bpy.context.view_layer.update(); co_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',co_); co_=co_.reshape(-1,3); lo_,hi_=co_.min(0),co_.max(0); bb = [Vector((lo_[0] if i&1 else hi_[0], lo_[1] if i&2 else hi_[1], lo_[2] if i&4 else hi_[2])) for i in range(8)]; c = sum(bb, Vector())/8; R = max((b-c).length for b in bb)
    for ob in s.objects:
        if ob.name.startswith('rm_'): bpy.data.objects.remove(ob)
    w = bpy.data.worlds.get('rm') or bpy.data.worlds.new('rm'); s.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.90, .93, 1, 1); bg.inputs[1].default_value = .42
    bpy.ops.mesh.primitive_plane_add(size=R*24, location=c+Vector((0, R*2.2, 0)), rotation=(math.pi/2, 0, 0)); p = bpy.context.object; p.name = 'rm_wall'; q = NT('rm_wall'); p.data.materials.append(q.done(wall, .9))
    l = bpy.data.lights.new('rm_sun', 'SUN'); l.energy = 3.6; l.angle = math.radians(1.6); l.color = (1, .93, .84); so = link(bpy.data.objects.new('rm_sun', l)); so.rotation_euler = Vector((-.56, -.645, .52)).to_track_quat('Z', 'Y').to_euler()
    a = bpy.data.lights.new('rm_win', 'AREA'); a.shape = 'RECTANGLE'; a.size = R*3; a.size_y = R*6; a.energy = R*R*14; a.color = (.92, .96, 1); ao_ = link(bpy.data.objects.new('rm_win', a)); ao_.location = c+Vector((-R*6, -R*3, R*2)); ao_.rotation_euler = (c-ao_.location).to_track_quat('-Z', 'Y').to_euler()
    cm = bpy.data.cameras.new('rm_cam'); cm.lens = lens; cm.sensor_width = 36; cm.clip_end = 1e5; co = link(bpy.data.objects.new('rm_cam', cm)); d = dist or R*fit*2*lens/36; T, Tl = math.radians(turn), math.radians(tilt); co.location = c+Vector((math.sin(T)*math.cos(Tl), -math.cos(T)*math.cos(Tl), math.sin(Tl)))*d; co.rotation_euler = (c-co.location).to_track_quat('-Z', 'Y').to_euler(); s.camera = co
    s.render.resolution_x, s.render.resolution_y = size; s.cycles.samples = spp; s.cycles.use_denoising = True; s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; s.render.filepath = path; s.render.image_settings.file_format = 'JPEG' if path.endswith('jpg') else 'PNG'; t = time.time(); bpy.ops.render.render(write_still=True); print('render', path.split('/')[-1], round(time.time()-t, 1), 's')
def rr(w, h, r, n=10, cx=0, cy=0): return [(cx+sx*(w/2-r)+math.cos(a)*r, cy+sy*(h/2-r)+math.sin(a)*r) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in [math.radians(a0+90*i/n) for i in range(n+1)]]
def circ(r, n=64, cx=0, cy=0): return [(cx+math.cos(2*math.pi*i/n)*r, cy+math.sin(2*math.pi*i/n)*r) for i in range(n)]
# ---- shared looks ----
def wood(name, c0, c1, c2, axis='x', ring=5.2, off=(0, 37, -61), rough=(.34, .52), pore=.5, coat=.0, tint=None):
    q = NT(name); p = q.obj(); X = q.sep(p); g = {'x': (X[0], X[1], X[2]), 'y': (X[1], X[0], X[2]), 'z': (X[2], X[0], X[1])}[axis]
    L, a, b = g; big = q.noise(q.comb(q.mul(L, .006), q.mul(a, .02), q.mul(b, .02)), 1., 3, .55); wob = q.noise(q.comb(q.mul(L, .02), q.mul(a, .11), q.mul(b, .11)), 1., 2, .5)
    a2 = q.add(q.add(a, off[1]), q.mul(q.m('SUBTRACT', big, .5), 34.)); b2 = q.add(q.add(b, off[2]), q.mul(q.m('SUBTRACT', wob, .5), 5.)); rad = q.m('SQRT', q.add(q.mul(a2, a2), q.mul(b2, b2)))
    f = q.m('FRACT', q.m('DIVIDE', rad, ring)); late = q.m('POWER', f, 3.2); early = q.m('SUBTRACT', 1., q.mr(f, 0., .34, 0., 1., True))
    fib = q.noise(q.comb(q.mul(L, .035), q.mul(a, 2.1), q.mul(b, 2.1)), 1., 4, .62); fin = q.noise(q.comb(q.mul(L, .09), q.mul(a, 7.), q.mul(b, 7.)), 1., 2, .6)
    pv = q.noise(q.comb(q.mul(L, .16), q.mul(a, 4.6), q.mul(b, 4.6)), 1., 1, .4); por = q.mul(q.mr(pv, .60, .70, 0., 1., True), q.mr(early, 0., 1., .12, 1.))
    t = q.add(q.add(q.mul(late, .52), q.mul(q.m('SUBTRACT', fib, .5), .95)), q.add(q.mul(big, .34), q.mul(q.m('SUBTRACT', fin, .5), .35))); col = q.ramp(t, [(0., c0), (.42, c1), (.95, c2)]); col = q.mix(q.mul(por, pore), col, tuple(x*.22 for x in c2)); return q, col, por, fib, late, early
def scratch(q, p, sc=1., amt=.5):  # hairline scratches in random directions
    r = None
    for i, (ax, k) in enumerate(((0., 1.), (1.1, 1.3), (2.3, .8))):
        m = q.n('Mapping'); q.put(m.inputs[0], p); m.inputs['Rotation'].default_value = (ax, ax*1.7, ax*.6); m.inputs['Scale'].default_value = (sc*k*3.2, sc*k*.05, sc*k*3.2); n = q.noise(m.outputs[0], 1., 2, .7); g = q.mr(n, .66, .74, 0., 1., True); r = g if r is None else q.m('MAXIMUM', r, g)
    return q.mul(r, amt)
def smudge(q, p, sc=.03): return q.noise(p, sc, 4, .62)
def brass(name, col=(.88, .58, .26), rough=.2, sc=1., tarn=.5):
    q = NT(name); p = q.obj(); s = scratch(q, p, sc); sm = smudge(q, p, .045*sc); ed = q.edge(1.); pat = q.mr(q.m('ADD', sm, q.mul(q.m('SUBTRACT', 1., q.ao(7.)), .9)), .5, 1.05, 0., 1.); c = q.mix(q.mul(pat, tarn), col, (col[0]*.42, col[1]*.33, col[2]*.2)); c = q.mix(q.mul(ed, 1.2), c, tuple(min(1, x*1.18) for x in col))
    r = q.m('ADD', q.m('ADD', rough, q.mul(q.m('SUBTRACT', sm, .5), .22)), q.m('ADD', q.mul(s, .22), q.mul(pat, .22))); return q.done(c, r, 1., h=q.mul(s, -.04), hd=.12)
def paint(name, col, rough=.32, sc=1., chip=.0, under=None):
    q = NT(name); p = q.obj(); s = scratch(q, p, sc, .35); sm = smudge(q, p, .05*sc); op = q.noise(p, .9*sc, 2, .5); c = q.mix(q.mr(sm, .35, .75, 0., .16), col, tuple(x*.72 for x in col)); c = q.mix(q.mul(s, .3), c, tuple(min(1, x*1.25+.02) for x in col))
    if chip: e = q.add(q.edge(1.4), q.mul(q.m('SUBTRACT', q.noise(p, .35*sc, 4, .7), .5), .35)); k = q.mr(e, .20, .26, 0., chip, True); c = q.mix(k, c, under or (.6, .42, .24))
    return q.done(c, q.add(q.add(rough, q.mul(q.m('SUBTRACT', sm, .5), .2)), q.mul(s, .16)), 0., h=q.add(q.mul(op, .12), q.mul(s, -.05)), hd=.35, coat=.4, coat_r=.12)
