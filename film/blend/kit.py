# small building kit: thousands of chamfered boards in one mesh, uv in metres along the grain, a random number for every piece
import bpy, math, numpy as np
from mathutils import Matrix, Vector
f32 = np.float32
def rotz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def rotx(a): c, s = math.cos(a), math.sin(a); return np.array([[1., 0, 0], [0, c, -s], [0, s, c]])
def roty(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1., 0], [-s, 0, c]])
_S = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
def _tpl():
    V = []; idx = {}
    for ci, s in enumerate(_S):
        for ax in range(3): idx[(ci, ax)] = len(V); V.append((s, ax))
    F = []; K = []
    ci = lambda s: int((s[0] > 0) * 4 + (s[1] > 0) * 2 + (s[2] > 0))
    for ax in range(3):
        a, b = [(1, 2), (2, 0), (0, 1)][ax]
        for sg in (-1, 1):
            q = []
            for (u, v) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                s = [0, 0, 0]; s[ax] = sg; s[a] = u; s[b] = v; q.append(idx[(ci(s), ax)])
            F.append(q if sg > 0 else q[::-1]); K.append(ax)
    for ax in range(3): # the twelve chamfers
        a, b = [(1, 2), (2, 0), (0, 1)][ax]
        for u in (-1, 1):
            for v in (-1, 1):
                s0 = [0, 0, 0]; s0[ax] = -1; s0[a] = u; s0[b] = v; s1 = list(s0); s1[ax] = 1
                q = [idx[(ci(s0), a)], idx[(ci(s1), a)], idx[(ci(s1), b)], idx[(ci(s0), b)]]; F.append(q if u * v < 0 else q[::-1]); K.append(a)
    for i, s in enumerate(_S):
        q = [idx[(i, 0)], idx[(i, 1)], idx[(i, 2)]]; F.append((q if s.prod() > 0 else q[::-1]) + [-1]); K.append(2)
    return V, np.array(F), np.array(K)
_TV, _TF, _TK = _tpl(); _TS = np.array([s for s, _ in _TV]); _TA = np.array([a for _, a in _TV])
class Batch:
    def __init__(s, name, mat): s.name, s.mat, s.V, s.F4, s.F3, s.U4, s.U3, s.R, s.n = name, mat, [], [], [], [], [], [], 0; s.S = []
    def boxes(s, C, S, R=None, ch=.004, seed=0, rnd=None, skew=None):
        """C centres (n,3), S full sizes (n,3), R rotations (n,3,3) or one; ch chamfer in metres"""
        C = np.atleast_2d(np.asarray(C, float)); n = len(C); S = np.broadcast_to(np.asarray(S, float), (n, 3)); ch = np.minimum(ch, S.min(1) * .3)[:, None, None]
        h = S[:, None, :] / 2; P = _TS[None] * h; m = np.ones((24, 3)); m[np.arange(24), _TA] = 0; P = P - _TS[None] * m[None] * ch
        if skew is not None: P = skew(P, S)
        L = P.copy(); g = np.random.default_rng(abs(seed) * 7919 + s.n); rr = g.random(n) if rnd is None else np.broadcast_to(rnd, (n,))
        if R is not None: R = np.asarray(R, float); P = np.einsum('nij,nkj->nki', np.broadcast_to(R, (n, 3, 3)), P)
        P = P + C[:, None]; F = _TF[None] + (np.arange(n) * 24)[:, None, None] + s.n
        lg = np.argmax(S, 1); u = np.zeros((n, 26, 4, 2)); LF = L[:, np.maximum(_TF, 0)] # local corners of every face
        for ax in range(3):
            a, b = [(1, 2), (2, 0), (0, 1)][ax]; k = np.where(_TK == ax)[0]; sw = (lg == b)[:, None, None]
            ua, ub = LF[:, k][..., a], LF[:, k][..., b]; u[..., 0][:, k] = np.where(sw, ub, ua); u[..., 1][:, k] = np.where(sw, ua, ub)
        u = u + (rr[:, None, None, None] * np.array([97.3, 61.7])); s.V.append(P.reshape(-1, 3)); q = F[:, :18].reshape(-1, 4); t = F[:, 18:, :3].reshape(-1, 3); s.F4.append(q); s.F3.append(t); s.U4.append(u[:, :18].reshape(-1, 2)); s.U3.append(u[:, 18:, :3].reshape(-1, 2)); s.R.append(np.repeat(rr, 24)); s.S.append(np.zeros(len(q) + len(t), bool)); s.n += n * 24; return s
    def raw(s, V, F, U=None, rnd=.5, smooth=True):
        """any quads or triangles; U per corner"""
        V = np.asarray(V, float); F = np.asarray(F); k = F.shape[1]; (s.F4 if k == 4 else s.F3).append(F + s.n); U = np.zeros((F.size, 2)) if U is None else np.asarray(U, float).reshape(-1, 2); (s.U4 if k == 4 else s.U3).append(U); s.V.append(V); s.R.append(np.full(len(V), rnd)); s.S.append((k, len(F), smooth)); s.n += len(V); return s
    def sweep(s, path, sec, up=(0, 0, 1), closed=False, caps=True, rnd=.5, smooth=True, scale=None):
        """a section (m,2) carried along a path (k,3)"""
        P = np.asarray(path, float); sec = np.asarray(sec, float); k, m = len(P), len(sec); T = np.gradient(P, axis=0) if not closed else np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.asarray(up, float); A = np.cross(T, up); l = np.linalg.norm(A, axis=1); 
        if (l < 1e-3).any(): A[l < 1e-3] = np.cross(T[l < 1e-3], [1., 0, 0])
        A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(A, T); sc = np.ones(k) if scale is None else np.asarray(scale, float); V = P[:, None] + sec[None, :, 0, None] * A[:, None] * sc[:, None, None] + sec[None, :, 1, None] * B[:, None] * sc[:, None, None]
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[sec, sec[:1]], axis=0), axis=1))]; F, U = [], []; K = k if closed else k - 1
        i, j = np.meshgrid(np.arange(K), np.arange(m), indexing='ij'); i, j = i.ravel(), j.ravel(); i1 = (i + 1) % k; j1 = (j + 1) % m; F = np.stack([i * m + j, i * m + j1, i1 * m + j1, i1 * m + j], 1); U = np.stack([np.stack([L[i], d[j]], 1), np.stack([L[i], d[j + 1]], 1), np.stack([L[i] + np.linalg.norm(P[i1] - P[i], axis=1), d[j + 1]], 1), np.stack([L[i] + np.linalg.norm(P[i1] - P[i], axis=1), d[j]], 1)], 1)
        s.raw(V.reshape(-1, 3), F, U + rnd * 53., rnd, smooth)
        if caps and not closed:
            for e, fl in ((0, 1), (k - 1, 0)): c = V[e].mean(0); q = np.r_[V[e], c[None]]; t = np.stack([np.arange(m), (np.arange(m) + 1) % m, np.full(m, m)], 1); t = t[:, ::-1] if fl else t; s.raw(q, t, None, rnd, False)
        return s
    def cyl(s, a, b, r, n=16, r2=None, rnd=.5, caps=True): t = np.arange(n) / n * 2 * np.pi; return s.sweep([a, b], np.stack([np.cos(t) * r, np.sin(t) * r], 1), up=(0, 0, 1) if abs(np.subtract(b, a)[2]) < .9 * np.linalg.norm(np.subtract(b, a)) else (1, 0, 0), caps=caps, rnd=rnd, scale=None if r2 is None else [1, r2 / r])
    def lathe(s, prof, c=(0, 0, 0), n=32, rnd=.5, R=None):
        p = np.asarray(prof, float); t = np.arange(n) / n * 2 * np.pi; V = np.stack([p[:, None, 0] * np.cos(t), p[:, None, 0] * np.sin(t), np.broadcast_to(p[:, None, 1], (len(p), n))], -1); V = V if R is None else V @ np.asarray(R).T; i, j = np.meshgrid(np.arange(len(p) - 1), np.arange(n), indexing='ij'); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % n; F = np.stack([i * n + j, i * n + j1, (i + 1) * n + j1, (i + 1) * n + j], 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; ju = j + 1.; U = np.stack([np.stack([j / n, L[i]], 1), np.stack([ju / n, L[i]], 1), np.stack([ju / n, L[i + 1]], 1), np.stack([j / n, L[i + 1]], 1)], 1); return s.raw(V.reshape(-1, 3) + np.asarray(c), F, U, rnd)
    def done(s, col=None):
        if not s.V: return None
        V = np.concatenate(s.V); F4 = np.concatenate(s.F4) if s.F4 else np.zeros((0, 4), int); F3 = np.concatenate(s.F3) if s.F3 else np.zeros((0, 3), int); me = bpy.data.meshes.new(s.name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(f32).ravel()); nl = F4.size + F3.size; me.loops.add(nl); me.loops.foreach_set('vertex_index', np.r_[F4.ravel(), F3.ravel()].astype(np.int32)); np_ = len(F4) + len(F3); me.polygons.add(np_); me.polygons.foreach_set('loop_start', np.r_[np.arange(len(F4)) * 4, len(F4) * 4 + np.arange(len(F3)) * 3].astype(np.int32))
        sm4, sm3 = [], []
        for q in s.S:
            if isinstance(q, tuple): (sm4 if q[0] == 4 else sm3).append(np.full(q[1], q[2]))
            else: n = len(q) // 26; sm4.append(np.zeros(n * 18, bool)); sm3.append(np.zeros(n * 8, bool))
        me.polygons.foreach_set('use_smooth', np.concatenate(sm4 + sm3)); uv = me.uv_layers.new(name='uv'); U = np.concatenate((s.U4 or [np.zeros((0, 2))]) + (s.U3 or [np.zeros((0, 2))])); uv.data.foreach_set('uv', U.astype(f32).ravel()); a = me.attributes.new('rnd', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.concatenate(s.R).astype(f32)); me.update(); me.validate(); me.materials.append(s.mat); ob = bpy.data.objects.new(s.name, me); (col or bpy.context.scene.collection).objects.link(ob); return ob
# ---------------------------------------------------------------- shaders
class Nt:
    """a short way to write node trees"""
    def __init__(s, mat): s.t = mat.node_tree; s.n = s.t.nodes; s.l = s.t.links
    def new(s, t, **k):
        n = s.n.new(t)
        for a, v in k.items(): setattr(n, a, v)
        return n
    def put(s, sock, v):
        if v is None: return
        if hasattr(v, 'is_output') or hasattr(v, 'links'): s.l.new(v, sock)
        else: sock.default_value = v
    def math(s, op, a, b=None, c=None, clamp=False): n = s.new('ShaderNodeMath', operation=op, use_clamp=clamp); s.put(n.inputs[0], a); s.put(n.inputs[1], b); s.put(n.inputs[2], c); return n.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        n = s.new('ShaderNodeMix', data_type='RGBA', blend_type=mode); I = [i for i in n.inputs if i.enabled]; s.put(I[0], f); s.put(I[1], col(a)); s.put(I[2], col(b)); return [o for o in n.outputs if o.enabled][0]
    def ramp(s, f, pts): # pts (pos, value or colour)
        n = s.new('ShaderNodeValToRGB'); e = n.color_ramp.elements; s.put(n.inputs[0], f)
        while len(e) < len(pts): e.new(.5)
        for q, (p, v) in zip(e, pts): q.position = p; q.color = col(v)
        return n.outputs[0]
    def rng(s, f, a, b, c=0., d=1., smooth=True): n = s.new('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'); s.put(n.inputs[0], f); [s.put(n.inputs[i + 1], v) for i, v in enumerate((a, b, c, d))]; return n.outputs[0]
    def attr(s, name): return s.new('ShaderNodeAttribute', attribute_name=name).outputs['Fac']
    def uv(s, sx=1., sy=1., ox=0., oy=0.): u = s.new('ShaderNodeUVMap', uv_map='uv'); m = s.new('ShaderNodeMapping'); s.l.new(u.outputs[0], m.inputs[0]); m.inputs['Scale'].default_value = (sx, sy, 1); m.inputs['Location'].default_value = (ox, oy, 0); return m.outputs[0]
    def obj(s, k=1.): c = s.new('ShaderNodeTexCoord'); m = s.new('ShaderNodeMapping'); s.l.new(c.outputs['Object'], m.inputs[0]); m.inputs['Scale'].default_value = (k, k, k) if not hasattr(k, '__len__') else k; return m.outputs[0]
    def img(s, im, vec, box=False, **k): n = s.new('ShaderNodeTexImage', image=im, **k); (setattr(n, 'projection', 'BOX'), setattr(n, 'projection_blend', .25)) if box else None; s.put(n.inputs[0], vec); return n.outputs[0]
    def sep(s, c): n = s.new('ShaderNodeSeparateColor'); s.put(n.inputs[0], c); return n.outputs
    def bump(s, h, dist, strength=1., nrm=None): n = s.new('ShaderNodeBump'); s.put(n.inputs['Height'], h); n.inputs['Distance'].default_value = dist; n.inputs['Strength'].default_value = strength; s.put(n.inputs['Normal'], nrm); return n.outputs[0]
def col(v):
    if hasattr(v, 'links'): return v
    if isinstance(v, str): h = v.lstrip('#'); q = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return (*[c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in q], 1.)
    if hasattr(v, '__len__'): return (*v[:3], 1.)
    return (v, v, v, 1.)
def material(name, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = Nt(m); b = [n for n in t.n if n.type == 'BSDF_PRINCIPLED'][0]
    for k, v in kw.items(): b.inputs[k].default_value = col(v) if k in ('Base Color', 'Sheen Tint', 'Emission Color') else v
    m['b'] = b.name; return m, t, b
_im = {}
def image(path, data=True, name=None):
    if path in _im: return _im[path]
    im = bpy.data.images.load(path); im.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; _im[path] = im; return im
