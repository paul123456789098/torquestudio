# trees grown toward light: points of air pull the twigs, thickness follows from what a branch carries
import numpy as np, os, math, sys, time
G = os.environ.get('FGEO') or ('/home/claude/film/geo/' if os.path.isdir('/home/claude/film/geo') else os.path.expanduser('~/claude-blend/assets/re_domain/film/geo/'))
def crown(kind, n, g):
    if kind == 'oak': C = [((0, 0, 7.6), (5.6, 5.2, 3.6))] + [((math.cos(a) * r, math.sin(a) * r, z), (s, s, s * .72)) for a, r, z, s in [(g.uniform(0, 6.28), g.uniform(3., 5.6), g.uniform(4.6, 9.), g.uniform(1.7, 2.9)) for _ in range(9)]]; tr = 2.6
    elif kind == 'elm': C = [((0, 0, 9.5), (4., 4., 5.0))] + [((math.cos(a) * r, math.sin(a) * r, z), (s, s, s)) for a, r, z, s in [(g.uniform(0, 6.28), g.uniform(1.5, 3.6), g.uniform(6., 14.), g.uniform(1.4, 2.4)) for _ in range(8)]]; tr = 3.2
    elif kind == 'poplar': C = [((0, 0, 9.5), (1.5, 1.5, 8.6))]; tr = 1.6
    elif kind == 'apple': C = [((0, 0, 2.9), (1.9, 1.9, 1.3))] + [((math.cos(a) * r, math.sin(a) * r, z), (s, s, s * .8)) for a, r, z, s in [(g.uniform(0, 6.28), g.uniform(.8, 1.7), g.uniform(2.2, 3.5), g.uniform(.6, 1.)) for _ in range(5)]]; tr = 1.1
    elif kind == 'bush': C = [((g.normal(0, .8), g.normal(0, .8), .9 + g.uniform(0, .7)), (1.1, 1.1, .9)) for _ in range(4)]; tr = .3
    w = np.array([np.prod(c[1]) for c in C]) ** .7; k = g.choice(len(C), n, p=w / w.sum()); u = g.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; u *= g.random(n)[:, None] ** (1 / 2.1); c = np.array([c[0] for c in C]); s = np.array([c[1] for c in C]); P = c[k] + u * s[k]; return P[P[:, 2] > tr * .8], tr
def grow(kind, seed, n=5000, step=None, reach=None, kill=None):
    from scipy.spatial import cKDTree
    g = np.random.default_rng(seed); A, tr = crown(kind, n, g); size = {'oak': 1., 'elm': 1., 'poplar': .8, 'apple': .42, 'bush': .3}[kind]; step = step or .26 * size; reach = reach or 3.4 * size; kill = kill or .62 * size; N = [np.zeros(3)]; par = [-1]; z = 0
    while z < tr: z += step; N.append(np.array([.06 * math.sin(z * 1.3 + seed) * z * .5, .05 * math.cos(z * 1.1 + seed) * z * .5, z])); par.append(len(N) - 2)
    alive = np.ones(len(A), bool)
    for it in range(400):
        T = cKDTree(np.array(N)); a = np.where(alive)[0]
        if len(a) < 20: break
        d, i = T.query(A[a]); ok = d < (reach if it > 3 else 99); 
        if not ok.any(): break
        D = {}; v = A[a[ok]] - np.array(N)[i[ok]]; v /= np.linalg.norm(v, axis=1)[:, None]; idx = i[ok]; acc = np.zeros((len(N), 3)); np.add.at(acc, idx, v); act = np.unique(idx); new = []
        for q in act:
            d_ = acc[q]; l = np.linalg.norm(d_)
            if l < 1e-3: continue
            d_ = d_ / l; p = par[q]; 
            if p >= 0: o = N[q] - N[p]; o = o / (np.linalg.norm(o) + 1e-9); d_ = d_ * .72 + o * .28 + g.normal(0, .16, 3) + np.array([0, 0, .05]); d_ /= np.linalg.norm(d_)
            new.append((N[q] + d_ * step, q))
        if not new: break
        n0 = len(N); N += [x for x, _ in new]; par += [q for _, q in new]; T2 = cKDTree(np.array(N[n0:])); d, _ = T2.query(A[a]); alive[a[d < kill]] = False
    N = np.array(N); par = np.array(par); m = len(N); w = np.zeros(m); ch = np.zeros(m, int); np.add.at(ch, par[1:], 1)
    for i in range(m - 1, 0, -1):
        if ch[i] == 0: w[i] = 1.
        w[par[i]] += w[i]
    r = .012 * size ** .5 * np.maximum(w, 1) ** .46; r[:2] *= 1.35; return N, par, r, ch, g, size
def mesh(kind, seed, leaves, leaf, path, n=5000, bare=False, minr=0.):
    N, par, r, ch, g, size = grow(kind, seed, n); m = len(N); V, F, R = [], [], []; nv = 0; kid = [[] for _ in range(m)]
    for i in range(1, m): kid[par[i]].append(i)
    st = [(0, None)]; chains = []
    while st: # follow the thickest child, start a new chain for the others
        i, p = st.pop(); c = [p] if p is not None else []; j = i
        while True:
            c.append(j); k = kid[j]
            if not k: break
            k = sorted(k, key=lambda q: -r[q]); st += [(q, j) for q in k[1:]]; j = k[0]
        chains.append(c)
    for c in chains:
        P = N[c]; rr = r[c].copy(); 
        if len(c) < 2 or rr.max() < minr: continue
        if len(c) > 1: rr[0] = min(rr[0], rr[1] * 1.25)
        s = 10 if rr.max() > .12 else 6 if rr.max() > .035 else 4; T = np.gradient(P, axis=0) if len(P) > 1 else P; T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; a = np.cross(T, [.31, .95, .04]); a /= np.linalg.norm(a, axis=1)[:, None] + 1e-9; b = np.cross(T, a); t = np.arange(s) / s * 6.2832; v = P[:, None] + (a[:, None] * np.cos(t)[None, :, None] + b[:, None] * np.sin(t)[None, :, None]) * rr[:, None, None]; q = len(P); i, j = np.meshgrid(np.arange(q - 1), np.arange(s), indexing='ij'); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % s; F.append(np.stack([i * s + j, i * s + j1, (i + 1) * s + j1, (i + 1) * s + j], 1) + nv); V.append(v.reshape(-1, 3)); R.append(np.repeat(rr, s)); nv += q * s
    V = np.concatenate(V); F = np.concatenate(F); tips = np.where(r < .034 * size ** .5)[0]; lv = np.zeros((0, 4, 3)); lr = np.zeros(0)
    if not bare:
        k = tips[g.integers(len(tips), size=leaves)]; off = g.normal(0, 1, (leaves, 3)); off /= np.linalg.norm(off, axis=1)[:, None]; c = N[k] + off * (g.random(leaves) ** .6)[:, None] * .34 * size ** .7; cen = np.array([0, 0, N[:, 2].max() * .45]); out = c - cen; out /= np.linalg.norm(out, axis=1)[:, None]; nr = out * .55 + g.normal(0, .55, (leaves, 3)) + np.array([0, 0, .35]); nr /= np.linalg.norm(nr, axis=1)[:, None]; a = np.cross(nr, g.normal(size=(leaves, 3))); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(nr, a); l = leaf * g.uniform(.6, 1.25, leaves)[:, None]; tip = nr * l * g.uniform(-.25, .1, (leaves, 1)); lv = np.stack([c - a * l * .5, c - b * l * .30 + tip * .3, c + a * l * .5 + tip, c + b * l * .30 + tip * .3], 1); lr = g.random(leaves)
    np.savez_compressed(path, V=V.astype('f4'), F=F.astype('i4'), R=R and np.concatenate(R).astype('f4'), L=lv.astype('f4'), lr=lr.astype('f4')); print(path.split('/')[-1], 'wood', len(F), 'leaves', len(lv), 'height', round(float(N[:, 2].max()), 1), flush=True)
def load(name, bark, leafm, scale=1., keep=1., seed=1, size=1.):
    import bpy; z = np.load(G + name + '.npz'); V, F, L = z['V'], z['F'], z['L']; lr_ = z['lr']
    if keep < 1 and len(L): k = np.random.default_rng(seed).random(len(L)) < keep; L = L[k]; lr_ = lr_[k]
    if size != 1 and len(L): c = L.mean(1, keepdims=True); L = c + (L - c) * size
    nV = len(V); nL = len(L); me = bpy.data.meshes.new(name); A = np.concatenate([V, L.reshape(-1, 3)]) * scale; Q = np.concatenate([F, np.arange(nL * 4).reshape(-1, 4) + nV]); me.vertices.add(len(A)); me.vertices.foreach_set('co', A.astype('f4').ravel()); me.loops.add(Q.size); me.loops.foreach_set('vertex_index', Q.astype('i4').ravel()); me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start', np.arange(len(Q), dtype='i4') * 4); me.materials.append(bark); me.materials.append(leafm); me.polygons.foreach_set('material_index', np.r_[np.zeros(len(F), 'i4'), np.ones(nL, 'i4')]); me.polygons.foreach_set('use_smooth', np.r_[np.ones(len(F), bool), np.zeros(nL, bool)]); a = me.attributes.new('rnd', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.r_[np.full(nV, .5, 'f4'), np.repeat(lr_, 4)]); me.update(); return me
def bark(name='bark', c=(.10, .08, .062), snow=False):
    import mats as M; m, t, b = M.material(name); n = t.sep(M.tx(t, 'noise', t.obj((1.4, 1.4, .35)), box=True)); t.put(b.inputs['Base Color'], t.mix(n[1], (c[0] * .4, c[1] * .4, c[2] * .4), (c[0] * 1.7, c[1] * 1.7, c[2] * 1.7))); b.inputs['Roughness'].default_value = .95; t.put(b.inputs['Normal'], t.bump(n[1], .03))
    if snow: g = t.new('ShaderNodeNewGeometry'); s = t.new('ShaderNodeSeparateXYZ'); t.l.new(g.outputs['True Normal'], s.inputs[0]); k = t.rng(t.math('ADD', s.outputs[2], t.math('MULTIPLY', n[1], .5)), .55, .8); q = b.inputs['Base Color'].links[0].from_socket; t.put(b.inputs['Base Color'], t.mix(k, q, (.80, .84, .88)))
    return m
def leafmat(name='leafm', a=(.030, .055, .012), c=(.085, .115, .028), trans=.45):
    import bpy; from kit import Nt; m = bpy.data.materials.new(name); m.use_nodes = True; t = Nt(m); t.n.clear(); o = t.new('ShaderNodeOutputMaterial'); k = t.mix(t.attr('rnd'), a, c); d = t.new('ShaderNodeBsdfDiffuse'); r = t.new('ShaderNodeBsdfTranslucent'); t.put(d.inputs[0], k); t.put(r.inputs[0], t.mix(1., k, (1.5, 1.35, .6), 'MULTIPLY')); x = t.new('ShaderNodeMixShader'); x.inputs[0].default_value = trans; t.l.new(d.outputs[0], x.inputs[1]); t.l.new(r.outputs[0], x.inputs[2]); g = t.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .42; y = t.new('ShaderNodeMixShader'); y.inputs[0].default_value = .05; t.l.new(x.outputs[0], y.inputs[1]); t.l.new(g.outputs[0], y.inputs[2]); t.l.new(y.outputs[0], o.inputs[0]); return m
if __name__ == '__main__':
    t = time.time(); mesh('oak', 3, 130000, .115, G + 'oak1', 9000); mesh('oak', 5, 30000, .24, G + 'oak2', 3500, minr=.02); mesh('elm', 7, 30000, .24, G + 'elm1', 3500, minr=.02); mesh('elm', 8, 26000, .24, G + 'elm2', 3000, minr=.02); mesh('poplar', 9, 22000, .20, G + 'poplar', 2600, minr=.02); mesh('apple', 11, 9000, .10, G + 'apple1', 1500, minr=.008); mesh('apple', 12, 8000, .10, G + 'apple2', 1400, minr=.008); mesh('bush', 13, 9000, .10, G + 'bush1', 1500, minr=.01); mesh('oak', 3, 0, .1, G + 'oak1bare', 9000, bare=True); print(round(time.time() - t, 1), 's')
