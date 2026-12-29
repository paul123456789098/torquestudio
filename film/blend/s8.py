# the valley at night: two thousand houses, every one with a handle, lights of its own
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, field, plants, tree, mats as M
from kit import Batch, rotx, roty, rotz, material, Nt
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 800)); spp = int(A.get('spp', 16)); out = A.get('o', '/tmp/s8'); TX = .62
s = stage.reset(None if A.get('gpu') else False); C = s.collection; g = np.random.default_rng(8); t0 = time.time()
def land(x, y): r = 9. * math.sin(x * .0042 + 1.2) * math.sin(y * .0036 + .4) + 5. * math.sin(x * .011 - y * .006) + 2.2 * math.sin(x * .023 + y * .017 + 2); v = 34 * (1 - math.exp(-((x + .10 * y) / 420) ** 2)) * min(1, y / 300); f = -20 * math.exp(-((y - 260) / 260) ** 2); return r + v * .9 + f + max(0, y - 1100) * .055
grd = M.flat('grd', (.040, .055, .040)); n = 420; u = np.linspace(-1, 1, n); Y1 = np.linspace(0, 1, n) ** 1.7 * 2300 + 14; V = []; 
for y in Y1: V += [(x, y, land(x, y)) for x in u * (y * TX * 1.25 + 60)]
i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); me = bpy.data.meshes.new('g'); me.from_pydata(V, [], np.stack([i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j], 1).tolist()); me.materials.append(plants.soil('gs', (.020, .032, .022), (.060, .080, .048), .02, 1.)); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); C.objects.link(bpy.data.objects.new('g', me))
# streets: a few long lines through the valley, houses stand along them
ST = []
for k in range(9): a = g.uniform(-.5, .5); x0 = (k - 4) * 95 + g.uniform(-20, 20); ST.append([(x0 + (y - 100) * (.10 * math.sin(k * 1.7) + a * .10) + 34 * math.sin(y * .006 + k), y) for y in np.arange(90, 1750, 9)])
for k in range(15): y0 = 130 + (k ** 1.35) * 38; ST.append([(x, y0 + 26 * math.sin(x * .006 + k) + x * .05 * math.sin(k)) for x in np.arange(-900, 900, 9)])
rd = Batch('road', M.flat('roadm', (.050, .052, .055))); occ = {}; key = lambda x, y, c=13.: (int(math.floor(x / c)), int(math.floor(y / c)))
for p in ST:
    q = [(x, y, land(x, y) + .35) for x, y in p if abs(x) < y * TX * 1.2 + 50]
    if len(q) > 3: rd.sweep(q, [(-3., 0), (3., 0), (3., .06), (-3., .06)], smooth=False)
    for x, y in p: occ[key(x, y, 6.)] = 1
rd.done()
wall = [M.paint('w%d' % i, c, .6, 0, .3) for i, c in enumerate(('#ece6d8', '#d9d2c2', '#b9c4c0', '#e6d9c0'))]; roof = [M.flat('r%d' % i, c, .8) for i, c in enumerate(((.030, .055, .062), (.050, .050, .055), (.075, .050, .040)))]; hand = M.paint('hnd', '#f0560a', .35, 0, .1); PL = []
def house_mesh(k, kind): # far away: walls, roof, chimney, porch, the handle, lit panes in one glowing skin
    L, D_, H, R_ = [(9.5, 7.2, 5.4, 3.1), (12, 7.6, 3.2, 2.8), (8, 8, 5.8, 3.5), (14, 8, 5.4, 3.3)][kind]; rg = np.random.default_rng(k); me = bpy.data.meshes.new('hh%d' % k); V, F, Mi = [], [], []
    def q(p, m): b = len(V); V.extend(p); F.append(tuple(range(b, b + len(p)))); Mi.append(m)
    def bx(c, sz, m): x, y, z = c; a, b, d = np.array(sz) / 2; P = [(x + i * a, y + j * b, z + k_ * d) for i in (-1, 1) for j in (-1, 1) for k_ in (-1, 1)]; [q([P[t] for t in f], m) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4))]
    a, b = L / 2, D_ / 2; bx((0, 0, H / 2 - .6), (L, D_, H + 1.2), 0); e = .5
    for sg in (-1, 1): q([(-a - e, sg * (b + e), H - e * R_ / b), (a + e, sg * (b + e), H - e * R_ / b), (a + e, 0, H + R_), (-a - e, 0, H + R_)][::sg], 1); q([(sg * a, -b, H), (sg * a, b, H), (sg * a, 0, H + R_)][::sg], 0)
    bx((L * .28, .6, H + R_ + .3), (.9, 1.1, 1.8), 0); bx((0, -b - 1.1, 2.9), (L * .92, 2.4, .16), 1); [bx((x, -b - 2.1, 1.4), (.18, .18, 2.9), 0) for x in (-L * .42, -L * .14, L * .14, L * .42)]; hw, hh = min(2.6, L * .24), 1.7
    t = np.linspace(0, math.pi, 13); P = [(hw * math.copysign(abs(math.cos(p)) ** .7, math.cos(p)), H + R_ + .15 + hh * abs(math.sin(p)) ** .7) for p in t]
    for (x0, z0), (x1, z1) in zip(P[:-1], P[1:]): bx(((x0 + x1) / 2, 0, (z0 + z1) / 2), (abs(x1 - x0) + .34, .36, abs(z1 - z0) + .34), 2)
    fl = 2 if H > 4 else 1
    for f_ in range(fl):
        for i_ in range(int(L / 2.1)):
            x = (i_ - (int(L / 2.1) - 1) / 2) * 2.1; z = 1.7 + f_ * 2.6
            for y, sg in ((-b - .03, 1), (b + .03, -1)):
                if rg.random() < .62: q([(x - .46, y, z - .72), (x + .46, y, z - .72), (x + .46, y, z + .72), (x - .46, y, z + .72)][::sg], 3)
        for sg in (-1, 1):
            for y in (-1.6, 1.6):
                if rg.random() < .55: x = sg * (a + .03); z = 1.7 + f_ * 2.6; q([(x, y - .44, z - .7), (x, y + .44, z - .7), (x, y + .44, z + .7), (x, y - .44, z + .7)][::sg], 3)
    me.from_pydata(V, [], F); [me.materials.append(x) for x in (wall[k % 4], roof[k % 3], hand, GLOW)]; me.polygons.foreach_set('material_index', Mi); me.update(); return me
GLOW = bpy.data.materials.new('glowid'); GLOW.use_nodes = True; tt = Nt(GLOW); tt.n.clear(); o_ = tt.new('ShaderNodeOutputMaterial'); em = tt.new('ShaderNodeEmission'); oi = tt.new('ShaderNodeObjectInfo'); em.inputs[0].default_value = (1., .50, .19, 1); tt.put(em.inputs[1], tt.math('ADD', 3.2, tt.math('MULTIPLY', oi.outputs['Random'], 5.))); tt.l.new(em.outputs[0], o_.inputs[0])
HM = [house_mesh(k, k % 4) for k in range(16)]; cnt = 0; pos = []; hob = []
for p in ST:
    for (x0, y0), (x1, y1) in zip(p[:-1], p[1:]):
        d = np.array([x1 - x0, y1 - y0]); d = d / np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
        for sd in (-1, 1):
            if g.random() > .80: continue
            off = 11.5 + g.uniform(0, 4); x, y = np.array([x0, y0]) + nrm * sd * off + d * g.uniform(-2, 2)
            if y < 105 or y > 1700 or abs(x) > y * TX * 1.12 + 12 or key(x, y) in occ or any(key(x + a, y + b, 6.) in occ for a in (-6, 0, 6) for b in (-6, 0, 6)): continue
            [occ.__setitem__(key(x + a, y + b), 1) for a in (-4, 4) for b in (-4, 4)]; o = bpy.data.objects.new('hs', HM[g.integers(16)]); an = math.atan2(-nrm[1] * sd, -nrm[0] * sd) + math.pi / 2; o.location = (x, y, min(land(x - 3, y), land(x + 3, y), land(x, y)) + .5); o.rotation_euler = (0, 0, an + g.normal(0, .05)); cnt += 1; o.pass_index = 1 + int(g.integers(1, 250)); C.objects.link(o); hob.append(o); pos.append((x, y))
print('houses', cnt)
bk, lf = tree.bark(), tree.leafmat('ln', (.022, .046, .016), (.060, .090, .028)); TT = [tree.load(q, bk, lf) for q in ('oak2', 'elm1', 'elm2', 'poplar', 'bush1', 'apple1')]
for _ in range(15000):
    y = 95 + g.random() ** 1.5 * 1900; x = g.uniform(-1, 1) * (y * TX * 1.12 + 20)
    if key(x, y, 6.) in occ or key(x, y) in occ: continue
    k = g.choice(6, p=(.24, .22, .22, .06, .16, .10)); o = bpy.data.objects.new('t', TT[k]); o.location = (x, y, land(x, y) - .2); o.rotation_euler = (0, 0, g.uniform(0, 6.3)); sc = g.uniform(.7, 1.25); o.scale = (sc,) * 3; C.objects.link(o)
# street lamps
lm = Batch('lamps', M.glow('slamp', (1., .58, .26), 60.)); 
for p in ST:
    for (x, y) in p[::4]:
        if abs(x) < y * TX * 1.1 and 100 < y < 1500: lm.boxes([(x + 3.6, y, land(x, y) + 6.2)], [(.42, .42, .22)], ch=0)
lm = lm.done()
nr = plants.green('ngr', (.020, .044, .018), (.055, .085, .030), .4, big=.05); T = [plants.blades('n%d' % i, 1., 1300, nr, 20 + i, h=.42, w=.007, lean=.3, bend=1., var=.5, seg=3) for i in range(6)]
fm = M.flat('far', (.030, .042, .048))
for r, h in ((2400, 160), (4200, 330)): a = np.radians(np.linspace(-50, 50, 500)); y = sum(math.pow(q, -1.1) * np.sin(a * q * 4.4 + g.uniform(0, 6.3)) for q in range(1, 10)); y = h * (.62 + .28 * y); V = [(math.sin(t) * r, math.cos(t) * r, -30) for t in a] + [(math.sin(t) * r, math.cos(t) * r, z) for t, z in zip(a, y)]; me = bpy.data.meshes.new('h'); me.from_pydata(V, [], [(i, i + 1, 501 + i, 500 + i) for i in range(499)]); me.materials.append(fm); C.objects.link(bpy.data.objects.new('h', me))
moon, d = stage.sky(33., -38., .0030, .055, (.66, .82, 1.), size=1.4); stage.group('sky', [moon]); s.world.lightgroup = 'sky'; stage.group('lamp', hob); stage.group('street', [lm])
cam = stage.camera((0, 0, 62), (0, 300, 62 - 300 * .150), 18 / TX); H = round(W * .547); stage.settings(W, H, spp, bounces=3, transparent=True, clampi=2.); print('set', round(time.time() - t0, 1), flush=True); stage.multi(out); stage.note(out, houses=cnt, sun=[-38., 33.])
