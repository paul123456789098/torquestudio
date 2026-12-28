# straight down over the farm: long strip in pieces, no perspective, the page adds it from the heights
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, field, plants, props, tree, mats as M, s2map as mp, house as house_mod
from kit import Batch, Nt, material, rotz, rotx, image
from mathutils import Matrix
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 800)); spp = int(A.get('spp', 16)); I = float(A.get('i', 0)); out = A.get('o', '/tmp/s2'); H = 36.08; S0 = I * H; what = A.get('what', 'land')
SUNAZ, SUNEL = -52., 26. # light comes from the upper left of the page
if os.path.exists(M.T + 's2map.npz'): z = np.load(M.T + 's2map.npz'); MAP, GH, GC = z['m'], z['h'], z['c']
else:
    import cv2
    from scipy.ndimage import distance_transform_edt as edt
    MAP = mp.build(); K2 = 2; R = cv2.resize(MAP, None, fx=K2, fy=K2, interpolation=cv2.INTER_NEAREST); px = 1 / (mp.K * K2); h_, w_ = R.shape; import tex
    n = np.tile(tex.spec(2048, 3.0, 91), (2, 1))[:h_, :w_]; f = np.tile(tex.spec(2048, 1.6, 92, lo=20), (2, 1))[:h_, :w_]; H_ = (n * .05 + f * .006).astype('f4'); C = np.empty((h_, w_, 3), 'f4'); q = np.clip(.5 + .22 * f + .12 * n, 0, 1)[..., None]; C[:] = np.float32([.050, .036, .024]) * (.6 + .9 * q) # dark earth under everything that grows
    tr = R == mp.TRACK; d = edt(tr) * px; rut = np.exp(-((d - .80) / .20) ** 2); mid = np.clip((d - 1.25) / .3, 0, 1); H_ += np.where(tr, -.02 - .055 * rut * (1 + .4 * n) + .03 * mid, 0); base = np.float32([.215, .168, .108]) * (.72 + .5 * q); base = base * (1 - .42 * rut[..., None]); C = np.where(tr[..., None], base, C)
    cp = R == mp.CPATH; C = np.where(cp[..., None], np.float32([.27, .205, .125]) * (.65 + .65 * q), C); st = R == mp.STUB; C = np.where(st[..., None], np.float32([.20, .145, .075]) * (.6 + .7 * q), C)
    wa = R == mp.WATER; d = edt(wa) * px; H_ = np.where(wa, -.10 - .75 * (1 - np.exp(-d / 2.2)) + n * .03, H_); od = edt(~wa) * px; H_ = np.where((~wa) & (od < 2.), H_ - .10 * np.exp(-od / .5), H_); C = np.where(((od < .8) & ~wa)[..., None], C * np.clip(od / .8, .45, 1)[..., None], C); C = np.where(wa[..., None], np.float32([.030, .040, .030]) * (.5 + q), C)
    rd = R == mp.ROAD; y = (np.arange(h_) * px)[:, None] * np.ones((1, w_)); H_ = np.where(rd, .06 - .010 * ((y - 192.3) / 1.) ** 2 * .3, H_); asp = np.float32([.082, .082, .084]) * (.80 + .35 * q); cr = np.abs(np.tile(tex.spec(2048, 2.6, 95), (2, 1))[:h_, :w_]); asp = asp * np.clip(cr / .035, .35, 1)[..., None]; wear = np.exp(-((np.abs(y - 192.3) - 1.55) / .55) ** 2) * .20; asp = asp * (1 + wear[..., None])
    ln = ((np.abs(y - 192.3 - .13) < .052) | (np.abs(y - 192.3 + .13) < .052)) & (f > -1.35); wl = (np.abs(np.abs(y - 192.3) - 2.95) < .055) & (f > -1.2); asp = np.where(ln[..., None], np.float32([.52, .27, .035]) * (.75 + .3 * q), asp); asp = np.where(wl[..., None], np.float32([.48, .47, .44]) * (.75 + .3 * q), asp); C = np.where(rd[..., None], asp, C)
    GH, GC = H_.astype('f4'), np.clip(C, 0, 1).astype('f4'); np.savez(M.T + 's2map.npz', m=MAP, h=GH, c=GC)
reg = lambda x, s: MAP[min(max(int(s * 10), 0), MAP.shape[0] - 1), min(max(int((x + 33) * 10), 0), MAP.shape[1] - 1)]
gh = lambda x, s: float(GH[min(max(int(s * 20), 0), GH.shape[0] - 1), min(max(int((x + 33) * 20), 0), GH.shape[1] - 1)])
s = stage.reset(None if A.get('gpu') else False); C = s.collection; t0 = time.time(); g = np.random.default_rng(100 + int(I * 7)); a0, a1 = S0 - 7., S0 + H + 3.; hs = lambda x, y, k: (math.sin(round(x * 40) * 12.9898 + round(y * 40) * 78.233 + k * 37.719) * 43758.5453) % 1.; pk = lambda T, x, y, k: T[int(hs(x, y, k) * len(T)) % len(T)]; crop = A.get('box')
def ground():
    if a0 < 0:
        me = bpy.data.meshes.new('g0'); R = rotz(math.radians(-18)); inn = [np.array([1.5, 15.5, 0]) + R @ np.array([x, y, 0]) for x, y in ((-4.8, -3.5), (4.8, -3.5), (4.8, 3.5), (-4.8, 3.5))]; me.from_pydata([(-34, -.4, -.015), (34, -.4, -.015), (34, 46, 0), (-34, 46, 0)] + [tuple(p) for p in inn], [], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); me.materials.append(plants.soil('s0', (.040, .028, .018), (.12, .085, .052))); C.objects.link(bpy.data.objects.new('g0', me))
        if a1 < 1: return
    st = 1; i0, i1 = max(0, int(a0 * 20)), min(GH.shape[0], int(a1 * 20)); Z = GH[i0:i1:2, ::2]; h, w = Z.shape; X = np.arange(w) * .1 - 33 + .05; Y = -(i0 / 20 + np.arange(h) * .1 + .05); XX, YY = np.meshgrid(X, Y); V = np.stack([XX, YY, Z], -1).reshape(-1, 3).astype('f4'); i, j = np.meshgrid(np.arange(h - 1), np.arange(w - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); F = np.stack([i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1], 1).astype('i4'); me = bpy.data.meshes.new('gnd'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype='i4') * 4); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update()
    im = bpy.data.images.new('gc', GC.shape[1], i1 - i0, float_buffer=True, is_data=True); im.pixels.foreach_set(np.concatenate([GC[i0:i1][::-1], np.ones((i1 - i0, GC.shape[1], 1), 'f4')], -1).ravel()); im.pack() if False else None; m, t, b = material('gnd'); c = t.new('ShaderNodeTexCoord'); mpn = t.new('ShaderNodeMapping'); t.l.new(c.outputs['Object'], mpn.inputs[0]); mpn.inputs['Scale'].default_value = (1 / 66., 1 / ((i1 - i0) / 20.), 1); mpn.inputs['Location'].default_value = (.5, i1 / 20. / ((i1 - i0) / 20.), 0); k = t.img(im, mpn.outputs[0], extension='EXTEND'); n = t.sep(M.tx(t, 'noise', t.obj(.42), box=True)); g_ = t.sep(M.tx(t, 'grit', t.obj(.9), box=True)); k = t.mix(1., k, t.mix(n[2], .62, 1.45), 'MULTIPLY'); k = t.mix(t.math('MULTIPLY', t.rng(g_[0], .86, .97), .35), k, (.42, .36, .28)); t.put(b.inputs['Base Color'], k); b.inputs['Roughness'].default_value = .92; b.inputs['Specular IOR Level'].default_value = .25; t.put(b.inputs['Normal'], t.bump(t.math('ADD', n[1], t.math('MULTIPLY', n[2], .4)), .035)); me.materials.append(m); o = bpy.data.objects.new('gnd', me); C.objects.link(o)
Q = .5
yard = lambda t: 9.3 + .55 * math.sin(2 * t + 1.) + .45 * math.sin(3 * t + 4.) + .3 * math.sin(7 * t) + .2 * math.sin(11 * t + 2.)
def carpet(kinds, meshes, stripes=None, lift=0., scale=(.9, 1.12), every=1.): # half metre tiles wherever the plan says so
    n = 0; bx = [float(q) for q in crop.split(',')] if crop else (-33.5, 33.5, a0, a1)
    for si in np.arange(math.floor(max(a0, bx[2]) / Q) * Q, min(a1, bx[3]), Q):
        for x in np.arange(max(-33.5, bx[0]), min(33.5, bx[1]), Q):
            if reg(x + Q / 2, si + Q / 2) not in kinds or (si < -3 and math.hypot(x + Q / 2 - 1.5, si + Q / 2 + 15.5) < yard(math.atan2(-si - 15.5, x - 1.5))) or (every < 1 and hs(x, si, 9) > every): continue
            if stripes: k = int(math.floor((x * stripes[1] + si * stripes[2]) / stripes[0])) % 2; T = meshes[k]; o = bpy.data.objects.new('c', pk(T, x, si, 1)); o.rotation_euler = (0, 0, stripes[3])
            else: o = bpy.data.objects.new('c', pk(meshes, x, si, 1)); o.rotation_euler = (0, 0, int(hs(x, si, 2) * 4) * math.pi / 2)
            o.location = (x + Q / 2, -(si + Q / 2), gh(x + Q / 2, si + Q / 2) + lift); z = scale[0] + (scale[1] - scale[0]) * hs(x, si, 3); o.scale = (1.04, 1.04, z); C.objects.link(o); n += 1
    return n
has = lambda k: (MAP[max(0, int(a0 * 10)):max(5, int(a1 * 10))] == k).any()
if what == 'land':
    ground(); cnt = {}
    if has(mp.WHEAT): cnt['wheat'] = carpet((mp.WHEAT,), [field.tile('wt%d' % i, Q, 330, 1, field.wheat('wheat2', green=.10), 40 + i, hgt=.90, lean=.16, wind=-.6, droop=1.1) for i in range(12)])
    al = plants.green('alf', (.012, .046, .020), (.040, .112, .040), .35, tip=((.13, .20, .06), .06), big=.017, amount=.8)
    if has(mp.ALF):
        T = [plants.rows('rw%d' % i, .75, al, 60 + i) for i in range(12)]; n = 0
        for x in np.arange(-33.375, 33.5, .75):
            for q in np.arange(math.floor(a0 / .75) * .75, a1, .75):
                if reg(x, q) == mp.ALF and reg(x, q + .3) == mp.ALF and reg(x, q - .3) == mp.ALF: o = bpy.data.objects.new('rw', pk(T, x, q, 1)); o.location = (x + .025 * math.sin(q * .35 + x) , -q, gh(x, q)); o.rotation_euler = (0, 0, int(hs(x, q, 2) * 2) * math.pi); z = .8 + .35 * hs(x, q, 3); o.scale = (z, 1.02, z); C.objects.link(o); n += 1
        cnt['alf'] = n
    if has(mp.HAY) or a0 < 34 < a1:
        hy = plants.green('hay', (.008, .038, .020), (.030, .090, .036), .3, tip=((.16, .22, .07), .05), big=.035, amount=1.1); hp = Batch('dots', M.paint('dots', '#f2efe2', .6, 0, 0.)); cnt['hay'] = carpet((mp.HAY,), [plants.clover('hy%d' % i, Q, 2100, hy, 260 + i, h=.21, r=.015) for i in range(12)])
    gr = plants.green('grass', (.030, .062, .016), (.085, .135, .036), .4, tip=((.22, .19, .075), .16), big=.03, amount=.5)
    if has(mp.MEADOW): cnt['mown'] = carpet((mp.MEADOW,), [[plants.blades('mn%d%d' % (k, i), Q, 5200, gr, 80 + i + k * 20, h=.075, w=.0055, lean=.55, wind=(0, math.pi)[k], bend=.6) for i in range(6)] for k in (0, 1)], stripes=(1.5, .35, .94, 1.2))
    wl = plants.green('wild', (.035, .058, .018), (.105, .130, .042), .4, tip=((.36, .28, .12), .30), big=.05, amount=.8)
    if has(mp.WILD) or has(mp.TRACK): T = [plants.blades('wd%d' % i, Q, 2200, wl, 120 + i, h=.34, w=.007, lean=.45, bend=1.2, var=.5, seg=3) for i in range(10)]; cnt['wild'] = carpet((mp.WILD,), T, scale=(.6, 1.5)); D_ = [plants.blades('tw%d' % i, Q, 700, wl, 140 + i, h=.12, w=.006, lean=.7, var=.6) for i in range(6)]; cnt['tufts'] = carpet((mp.TRACK, mp.CPATH, mp.STUB), D_, every=.35)
    if has(mp.STUB): sb = field.wheat('stub', trans=.2); cnt['stub'] = carpet((mp.STUB,), [plants.blades('sb%d' % i, Q, 900, sb, 160 + i, h=.09, w=.005, lean=.25, bend=.2) for i in range(6)])
    for kind, nm, lo, hi, hh in ((mp.CRA, 'cra', (.012, .052, .020), (.036, .105, .034), .55), (mp.CRB, 'crb', (.060, .095, .020), (.150, .175, .040), .62), (mp.CRC, 'crc', (.150, .135, .034), (.290, .235, .066), .72), (mp.CRD, 'crd', (.30, .19, .055), (.56, .37, .125), .85)):
        if has(kind): mt = plants.green(nm, lo, hi, .4, big=.03, amount=.4); cnt[nm] = carpet((kind,), [field.tile(nm + str(i), Q, 340, 1, mt, 170 + i + kind * 10, hgt=hh, lean=.12, wind=-.6, droop=(.4, .6, .9, 1.2)[(mp.CRA, mp.CRB, mp.CRC, mp.CRD).index(kind)]) for i in range(8)])
    if has(mp.CORN):
        cm = plants.green('corn', (.018, .055, .014), (.060, .125, .030), .42, tip=((.26, .22, .08), .10), big=.04, amount=.5, gloss=.10, part2=(.42, .32, .14)); T = [plants.corn('corn%d' % i, cm, 200 + i, h=2.0 + .12 * (i % 3)) for i in range(12)]; n = 0; x0, x1, q0, q1 = mp.MZ
        for r in np.arange(q0 - .6, q1 + 1.2, .46):
            if not a0 < r < a1: continue
            for x in np.arange(x0 - 1, 33.4, .26):
                X, S_ = x + (hs(x, r, 1) - .5) * .17, r + (hs(x, r, 2) - .5) * .2
                if reg(X, S_) != mp.CORN: continue
                o = bpy.data.objects.new('corn', pk(T, x, r, 3)); o.location = (X, -S_, gh(X, S_)); o.rotation_euler = ((hs(x, r, 4) - .5) * .17, (hs(x, r, 5) - .5) * .17, hs(x, r, 6) * 6.283); z = .86 + .24 * hs(x, r, 7); o.scale = (z, z, z); C.objects.link(o); n += 1
        cnt['corn'] = n
    put = lambda obs, z=0: [setattr(o, 'location', (o.location[0], o.location[1], o.location[2] + z)) for o in obs if o]
    IN = lambda q, r=14: a0 - r < q < a1 + r
    if IN(49.5):
        for o in props.table((0, 0, 0), .5): o.location = (12.5, -49.5, gh(12.5, 49.5)); o.scale = (1.5,) * 3
    if IN(50): # the mower left its rounds in the stubble
        ry = Batch('rounds', props.straw()); rr = np.random.default_rng(3)
        for k in range(1, 7): ry.sweep([(12.5 + math.cos(a) * (k + .45 + .05 * math.sin(a * 5 + k)), -49.5 + math.sin(a) * (k + .45 + .05 * math.sin(a * 7)), gh(12.5, 49.5) + .02 + rr.uniform(0, .03)) for a in np.linspace(0, 6.283, 110)[:-1]], [(-.16, -.02), (.16, -.02), (.09, .06), (-.08, .07)], closed=True, rnd=k / 7)
        ry.done()
    bk = tree.bark(); lf = tree.leafmat('leafg', (.026, .060, .014), (.080, .130, .034)); TR = {}
    def tr(n, x, q, sc, rot=0, mt=None): TR.setdefault((n, mt), tree.load(n, bk, mt or lf)); o = bpy.data.objects.new(n, TR[(n, mt)]); o.location = (x, -q, gh(x, q) - .05); o.rotation_euler = (0, 0, rot); o.scale = (sc,) * 3; C.objects.link(o)
    if IN(71, 18):
        ap = tree.leafmat('apple', (.040, .085, .020), (.110, .165, .045)); red = Batch('fruit', M.paint('fruit', '#e2500f', .3, 0, .1, brush=.0, hue=.2, coat=.5)); rr = np.random.default_rng(5)
        for j, q in enumerate((63.4, 68.6, 73.8, 79.0)):
            for i in range(7):
                sc = .34 + i * .165; x = -30.6 + i * 4.55 + rr.normal(0, .15); tr(('apple1', 'apple2')[(i + j) % 2], x, q + rr.normal(0, .12), sc, rr.uniform(0, 6.28), ap)
                for _ in range(int(5 * i)): a = rr.uniform(0, 6.283); e = rr.uniform(.5, 1.75) * sc; red.lathe([(0, -.038), (.03, -.03), (.042, 0), (.032, .032), (.008, .035), (0, .028)], (x + math.cos(a) * e, -q + math.sin(a) * e, gh(x, q) + sc * (3.95 - .55 * (e / sc) ** 2 * .42) + rr.uniform(-.1, .12)), 10)
        red.done()
    if a0 < -4: # where the house stood
        fo = house_mod.foundation(); fo.location = (1.5, 15.5, .78); fo.rotation_euler = (0, 0, math.radians(-18)); T = [plants.blades('ln%d' % i, 1., 2600, gr, 300 + i, h=.16, w=.006, lean=.6, bend=.9, var=.5) for i in range(5)]
        for x in np.arange(-11, 12, 1.):
            for y in np.arange(-11, 12, 1.):
                r = math.hypot(x, y); ca, sa = math.cos(math.radians(18)), math.sin(math.radians(18)); u, v_ = x * ca - y * sa, x * sa + y * ca
                if r < yard(math.atan2(y, x)) + .8 and not (abs(u) < 4.7 and abs(v_) < 3.4): o = bpy.data.objects.new('ln', T[g.integers(5)]); o.location = (1.5 + x, 15.5 + y, 0); o.rotation_euler = (0, 0, g.integers(4) * math.pi / 2); C.objects.link(o)
        pit = bpy.data.meshes.new('pit'); pit.from_pydata([(-4.8, -3.5, 0), (4.8, -3.5, 0), (4.8, 3.5, 0), (-4.8, 3.5, 0), (-4.8, -3.5, -1.5), (4.8, -3.5, -1.5), (4.8, 3.5, -1.5), (-4.8, 3.5, -1.5)], [], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); pit.materials.append(plants.soil('pits', (.030, .020, .014), (.105, .072, .046))); po = bpy.data.objects.new('pit', pit); po.location = (1.5, 15.5, 0); po.rotation_euler = (0, 0, math.radians(-18)); C.objects.link(po); st = Batch('piers', M.stone()); rr = np.random.default_rng(2); R = rotz(math.radians(-18)); st.boxes([np.array([1.5, 15.5, 0]) + R @ np.array([x, y, -1.2]) for x in (-2.6, 0, 2.6) for y in (-1.2, 1.2)], [(.5, .5, .9)] * 6, R, ch=.05); st.done(); tb = Batch('stubpipe', M.metal('copper', (.50, .22, .11), .38, .6)); tb.cyl((1.9, 16.2, -1.5), (1.9, 16.2, -.5), .06, 12); tb.done()
    if IN(84.6, 18):
        rr = np.random.default_rng(9)
        for x in np.arange(-33, 34, 1.5):
            if abs(x + 9) > 2.4: tr('bush1', x + rr.normal(0, .3), 84.6 + rr.normal(0, .5), rr.uniform(.55, .95), rr.uniform(0, 6.28))
        tr('elm1', -21, 85.5, .62, 1.); tr('oak2', 17.5, 84.2, .60, 2.2); tr('elm2', 29.5, 85.6, .55, .4)
    if IN(134, 20):
        m, t, b = material('water'); b.inputs['Base Color'].default_value = (.008, .022, .024, 1); b.inputs['Roughness'].default_value = .05; b.inputs['IOR'].default_value = 1.33; me = bpy.data.meshes.new('water'); me.from_pydata([(-33.4, -119, -.12), (6, -119, -.12), (6, -150, -.12), (-33.4, -150, -.12)], [], [(0, 3, 2, 1)]); me.materials.append(m); o = bpy.data.objects.new('water', me); o.pass_index = 3; C.objects.link(o); rr = np.random.default_rng(12); rd = plants.green('reed', (.045, .085, .022), (.140, .175, .055), .45, tip=((.40, .30, .13), .2), big=.05, amount=.5); T = [plants.blades('rd%d' % i, .7, 260, rd, 220 + i, h=1.15, w=.013, lean=.18, bend=.55, var=.25, seg=4) for i in range(8)]
        wa = MAP == mp.WATER
        for _ in range(5200):
            x, q = rr.uniform(-33, 6), rr.uniform(119, 150)
            if reg(x, q) != mp.WATER: continue
            e = min((math.hypot(dx, dq) for dx in np.arange(-1.6, 1.7, .4) for dq in np.arange(-1.6, 1.7, .4) if reg(x + dx, q + dq) != mp.WATER), default=9)
            if e < .9 + .5 * math.sin(x * .9 + q * .4) and not (x > -7 and 131 < q < 137): o = bpy.data.objects.new('rd', T[rr.integers(8)]); o.location = (x, -q, -.35); o.rotation_euler = (0, 0, rr.uniform(0, 6.28)); C.objects.link(o)
        ly = Batch('lily', M.paint('lily', '#3f7a45', .32, 0, .25, brush=.05, hue=.25)); fl = Batch('lilyf', M.paint('lilyf', '#fff4e6', .5, 0, 0.))
        for cx, cq, n in ((-24.5, 127.2, 26), (-20, 140.5, 22), (-6.5, 126.6, 12)):
            for _ in range(n):
                x, q, r = cx + rr.normal(0, 1.5), cq + rr.normal(0, 1.1), rr.uniform(.10, .21)
                if reg(x, q) != mp.WATER: continue
                a = rr.uniform(0, 6.28); th = np.linspace(.22, 6.06, 20) + a; V = [(x, -q, -.108)] + [(x + math.cos(k) * r, -q + math.sin(k) * r, -.106 + .006 * math.sin(k * 3)) for k in th]; ly.raw(V, [(0, i + 1, i + 2) for i in range(19)], None, rr.random())
                if rr.random() < .16: fl.lathe([(0, .02), (.03, .035), (.055, .075), (.04, .05), (0, .03)], (x + .03, -q, -.11), 9)
        ly.done(); fl.done(); props.dock((5.2, -134.2), (-5.4, -132.6)); props.boat((-8.6, -129.4, -.19), math.radians(200))
    if IN(156, 27):
        tr('oak1', 15.2, 156., 1.12, .6); ap = tree.leafmat('sap', (.045, .100, .024), (.120, .185, .050)); st = Batch('stake', M.timber('stake', (.12, .085, .05), (.30, .22, .14), .8))
        for x, q, sc in ((26.2, 149.4, .60), (28.6, 155.4, .46), (27.4, 161.4, .34)): tr('apple1', x, q, sc, x, ap); [st.cyl((x + dx, -q + .1, gh(x, q) - .1), (x + dx, -q + .1, gh(x, q) + 1.5), .028, 8) for dx in (-.28, .28)]; st.boxes([(x, -q + .1, gh(x, q) + 1.25)], [(.6, .03, .05)], ch=.003)
        be = Batch('bench', M.timber('bench', (.10, .07, .045), (.30, .215, .14), .7)); R = rotz(.9); c = np.array([8.6, -161.8, gh(8.6, 161.8)]); be.boxes([c + R @ np.array([0, y, .45]) for y in (-.16, 0, .16)], [(1.7, .13, .035)] * 3, R, ch=.006); be.boxes([c + R @ np.array([0, -.29, z]) for z in (.66, .82)], [(1.7, .03, .12)] * 2, R, ch=.006); be.boxes([c + R @ np.array([q, 0, .22]) for q in (-.7, .7)], [(.05, .42, .44)] * 2, R, ch=.006); be.done(); st.done(); ba = Batch('ball', M.paint('ball', '#f0560a', .35, .0, .15, coat=.4)); ba.lathe([(.14 * math.sin(k), .14 * -math.cos(k)) for k in np.linspace(0, math.pi, 14)], (19.4, -163.6, gh(19.4, 163.6) + .19), 24); ba.done()
    if IN(169): props.wall([(-34, -168.6), (-20, -169.2), (-8, -169.5), (3.2, -169.)], .9); props.wall([(6.6, -168.8), (14, -168.3), (26, -168.9), (34, -169.6)], .9)
    if IN(50, 12): [props.bale((x, -q, gh(x, q) - .03), a, seed=i) for i, (x, q, a) in enumerate(((26.4, 43.2, .3), (28.6, 46.4, .5), (24.9, 47.4, -.9), (-28.6, 55.4, 1.2)))]
    if IN(187.4, 6): import s3; s3.row_top([(-24.6 + i * 1.32, -188.0) for i in range(16)], gh)
    print('counts', cnt, flush=True)
if what == 'stub': # the mown look for letters and strips
    H = float(A.get('hh', 18.)); a0, a1 = 0., H; me = bpy.data.meshes.new('g'); me.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 10, 0), (-40, 10, 0)], [], [(0, 1, 2, 3)]); me.materials.append(plants.soil('sst', (.12, .085, .045), (.30, .215, .115), .4)); C.objects.link(bpy.data.objects.new('g', me)); sb = field.wheat('stub', trans=.2, mul=1.15); T = [plants.blades('sb%d' % i, Q, 1500, sb, 160 + i, h=.10, w=.0055, lean=.22, bend=.2) for i in range(10)]; T2 = [plants.blades('lt%d' % i, Q, 700, sb, 190 + i, h=.24, w=.005, lean=1.42, bend=.1) for i in range(10)]
    for y in np.arange(-H - .5, .5, Q):
        for x in np.arange(-W / 2400 * 33 - .5, W / 2400 * 33 + .5, Q):
            for TT, zz in ((T, 0), (T2, .06)): o = bpy.data.objects.new('c', TT[g.integers(10)]); o.location = (x, y, zz); o.rotation_euler = (0, 0, g.integers(4) * math.pi / 2); C.objects.link(o)
if what in ('holo', 'matte'): # the house as it hangs under the lens
    import house; from mathutils import Vector
    HYAW = math.radians(-18.); obs = house.build(lit=what == 'holo', lamps=.6); e = bpy.data.objects.new('hold', None); C.objects.link(e); [setattr(o, 'parent', e) for o in obs.values()]; e.rotation_euler = (0, 0, HYAW); bpy.context.view_layer.update(); me = bpy.data.meshes.new('b'); r = 160; me.from_pydata([(-r, -r, -14), (r, -r, -14), (r, r, -14), (-r, r, -14)], [], [(0, 1, 2, 3)]); me.materials.append(M.flat('fieldb', (.13, .16, .075))); o = bpy.data.objects.new('b', me); o.visible_camera = False; C.objects.link(o)
sun, d = stage.sky(SUNEL, SUNAZ, .16, 4.4, (1., .82, .60), size=.6); stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'
if what == 'matte':
    c = bpy.data.cameras.new('m'); c.type = 'ORTHO'; c.ortho_scale = 20.; c.clip_end = 500; o = bpy.data.objects.new('m', c); o.matrix_world = Matrix.Translation(d * 100 + Vector((0, 0, 5.2))) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); C.objects.link(o); s.camera = o; stage.settings(512, 512, 16, bounces=1, denoise=False, transparent=True); s.world = None; stage.shoot(out + '.png'); R = o.matrix_world.to_3x3(); json.dump(dict(U=list(R.col[0]), V=list(R.col[1]), c=[0, 0, 5.2], size=20., yaw=HYAW), open(out + '.json', 'w')); raise SystemExit
if what == 'holo':
    a, b, dist = dict(top=(0, 0, 44), l=(-26, 0, 44), r=(26, 0, 44), u=(0, 26, 44), d=(0, -26, 44), near=(0, 0, 21))[A.get('k', 'top')]; ra, rb = math.radians(a), math.radians(b); dr = Vector((math.sin(ra), math.sin(rb) * math.cos(ra), math.cos(rb) * math.cos(ra))).normalized(); M_ = e.matrix_world.copy(); cen = Vector((0, -.4, 5.)); eye = cen + dr * dist; c = bpy.data.cameras.new('h'); c.sensor_fit = 'HORIZONTAL'; o = bpy.data.objects.new('h', c); z_ = dr; y_ = (Vector((0, 1, 0)) - z_ * z_.y).normalized(); x_ = y_.cross(z_); R = Matrix((x_, y_, z_)).transposed(); o.matrix_world = Matrix.Translation(eye) @ R.to_4x4(); C.objects.link(o); s.camera = o; bpy.context.view_layer.update(); inv = o.matrix_world.inverted(); q = [inv @ (M_ @ Vector((x, y, z))) for x in (-5.75, 5.75) for y in (-7.4, 4.6) for z in (-1.2, 11.7)]; ax, ay = max(abs(p.x / p.z) for p in q), max(abs(p.y / p.z) for p in q); c.lens = 18 / (ax * 1.02); stage.group('sun', [sun]); vl = bpy.context.view_layer; vl.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'; stage.group('lamp', [o_ for k, o_ in obs.items() if o_.type == 'LIGHT' or k == 'lamp']); stage.settings(W, round(W * ay / ax), spp, bounces=5, transparent=True); stage.multi(out); stage.note(out, sun=[SUNAZ, SUNEL], yaw=HYAW, obj=[list(r) for r in (M_.inverted() @ o.matrix_world)], kind='PERSP', ortho=0); raise SystemExit
c = bpy.data.cameras.new('top'); c.type = 'ORTHO'; c.clip_end = 200; c.ortho_scale = 66. if what == 'land' else W / 2400 * 66.; o = bpy.data.objects.new('top', c); o.location = (0, -(S0 + H / 2) if what == 'land' else -H / 2, 60); C.objects.link(o); s.camera = o; stage.settings(W, round(W * 1312 / 2400) if what == 'land' else round(W * H / (W / 2400 * 66.)), spp, bounces=5, transparent=False)
if crop and what == 'land': q = [float(k) for k in crop.split(',')]; r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x = (q[0] + 33) / 66, (q[1] + 33) / 66; r.border_min_y, r.border_max_y = 1 - (q[3] - S0) / H, 1 - (q[2] - S0) / H
print('set', round(time.time() - t0, 1), flush=True); stage.multi(out); stage.note(out, s0=S0, hm=H, sun=[SUNAZ, SUNEL], dir=list(d))
