# small things of the farm: a table for two, a dock and a boat, bales, a wall, mailboxes
import bpy, math, numpy as np
from kit import Batch, rotx, roty, rotz, image, material, col
import mats as M
UP = np.array([0, 0, 1.])
def circ(r, n=12): return [(math.cos(a) * r, math.sin(a) * r) for a in np.linspace(0, 2 * np.pi, n + 1)[:-1]]
def chair(w, c, yaw, seed=0): # a bent wooden chair: w Batch of wood
    R = rotz(yaw); p = lambda x, y, z: np.asarray(c, float) + R @ np.array([x, y, z]); w.sweep([p(.21 * math.cos(a), .20 * math.sin(a), .45) for a in np.linspace(0, 2 * np.pi, 25)[:-1]], circ(.014, 8), closed=True); w.boxes([p(0, 0, .452)], [(.38, .37, .016)], R, ch=.007, seed=seed)
    for x, y in ((-.17, .15), (.17, .15), (-.15, -.16), (.15, -.16)): w.sweep([p(x, y, .45), p(x * 1.18, y * 1.25, 0)], circ(.015, 8))
    t = np.linspace(0, np.pi, 17); w.sweep([p(.19 * math.cos(a), -.17 - .08 * math.sin(a), .45 + .44 * math.sin(a) ** .5) for a in t], circ(.014, 8)); w.sweep([p(.11 * math.cos(a), -.18 - .06 * math.sin(a), .45 + .30 * math.sin(a) ** .5) for a in t], circ(.010, 8))
def table(c, yaw=.3, chairs=2, cloth=True): # a round table laid for a talk
    wood, wh, pa, cup, tea, ora = Batch('tw', M.timber('oakw', (.11, .065, .032), (.34, .215, .115), .5)), Batch('tc', M.cloth('linen', (.86, .83, .76), .15, 7.)), Batch('tp', M.paint('paper', '#f4f1ea', .6, 0., .06, brush=.0, hue=.02)), Batch('tm', M.paint('mug', '#f6f2e8', .25, 0., .05, coat=.5)), Batch('tt', M.paint('mugt', '#0b4350', .3, 0., .05, coat=.5)), Batch('to', M.paint('folder', '#ee5a10', .45, 0., .06)); c = np.asarray(c, float); R = rotz(yaw)
    wood.lathe([(0, .735), (.62, .735), (.63, .72), (.62, .705), (0, .705)], c, 64); wood.lathe([(.05, .70), (.045, .4), (.07, .1), (.06, .02)], c, 24)
    for a in range(3): t = a * 2.094; wood.sweep([c + [0, 0, .12], c + [.22 * math.cos(t), .22 * math.sin(t), .09], c + [.40 * math.cos(t), .40 * math.sin(t), .02]], circ(.022, 8))
    k = 97; rr = np.r_[np.linspace(0, .61, 8), .635, .655, .67]; zz = np.r_[np.full(8, .7375), .735, .71, .56]; th = np.linspace(0, 2 * np.pi, k)[:-1]; V = np.array([[r * math.cos(t) * (1 + (.045 * math.sin(t * 9 + 1) + .02 * math.sin(t * 17)) * (i > 8)), r * math.sin(t) * (1 + (.045 * math.sin(t * 9 + 1) + .02 * math.sin(t * 17)) * (i > 8)), z - (.05 * math.sin(t * 5) if i == 10 else 0)] for i, (r, z) in enumerate(zip(rr, zz)) for t in th]); n = k - 1; F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(rr) - 1) for j in range(n)]; U = [(V[q][0], V[q][1]) for f in F for q in f]
    if cloth: wh.raw(V + c, F, U)
    P = lambda x, y, z: c + R @ np.array([x, y, z])
    for i, (x, y, a) in enumerate(((-.12, .10, .15), (-.09, .12, .32), (.20, -.16, -.5))): pa.boxes([P(x, y, .741 + i * .0012)], [(.21, .297, .0009)], R @ rotz(a), ch=.0002)
    ora.boxes([P(.22, .16, .744)], [(.225, .31, .006)], R @ rotz(-.25), ch=.001)
    for b, x, y in ((cup, -.36, -.20), (tea, .38, -.02)): b.lathe([(0, .742), (.036, .742), (.040, .75), (.041, .83), (.038, .832), (.036, .75), (0, .748)], P(x, y, 0), 28); b.sweep([P(x + .038 + .024 * math.sin(a), y, .787 + .026 * math.cos(a)) for a in np.linspace(0, np.pi, 9)], circ(.005, 6))
    for i in range(chairs): a = yaw + i * math.pi * (2 / chairs) + .35; chair(wood, c + [math.cos(a) * .92, math.sin(a) * .92, 0], a + math.pi / 2 + (.25 if i else -.2), i + 5)
    return [o for o in (b.done() for b in (wood, wh, pa, cup, tea, ora)) if o]
def dock(a, b, w=1.7, z=.32): # planks from a to b
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); L = np.linalg.norm(b - a); u = (b - a) / L; yaw = math.atan2(u[1], u[0]); R = rotz(yaw); g = np.random.default_rng(3); wd = Batch('dock', M.timber('grey', (.075, .064, .052), (.255, .225, .190), .8, .5)); n = int(L / .152); wd.boxes([a + u * (i + .5) * .152 + R @ np.array([0, g.normal(0, .015), z + g.normal(0, .003)]) for i in range(n)], [(.143, w + g.normal(0, .02), .034) for _ in range(n)], np.array([R @ rotz(g.normal(0, .006)) for _ in range(n)]), ch=.005, seed=3); wd.boxes([a + u * L / 2 + R @ np.array([0, s * w * .4, z - .07]) for s in (-1, 1)], [(L, .06, .12)] * 2, R, ch=.004)
    for i in range(4):
        for s in (-1, 1): p = a + u * (L * (i + .5) / 4 + .3) + R @ np.array([0, s * (w / 2 + .05), 0]); wd.cyl(p + [0, 0, -1.], p + [0, 0, z + .42 + g.uniform(-.06, .1)], .072, 14)
    return [wd.done()]
def boat(c, yaw, L=3.7, B=1.32):
    out, ins, thw, ora, rope = Batch('hull', M.paint('hullp', '#0a3f4b', .38, .03, .3, coat=.3)), Batch('hulli', M.timber('hulli', (.13, .075, .038), (.36, .225, .125), .55)), Batch('thw', M.timber('thw', (.16, .095, .05), (.42, .27, .155), .5)), Batch('oar', M.paint('oarp', '#ee5a10', .4, .02, .15)), Batch('rope', M.cloth('ropem', (.55, .46, .33), .1, 9.)); R = rotz(yaw); c = np.asarray(c, float); T = lambda P: np.asarray(P, float) @ R.T + c; n = 40; m = 13; s = np.linspace(0, 1, n); hw = B / 2 * np.where(s < .62, .74 + .26 * np.sin(np.clip(s / .62, 0, 1) * np.pi / 2), np.cos(np.clip((s - .62) / .38, 0, 1) * np.pi / 2) ** .72); hw[-1] = .012; sheer = .44 + .10 * (2 * s - .9) ** 2 + .10 * np.clip(s - .6, 0, 1); keel = .06 + .20 * np.clip((s - .72) / .28, 0, 1) ** 2.2
    def shell(k, dz, t0=0.):
        V = []
        for i in range(n):
            for j in range(m): q = j / (m - 1) * 2 - 1; a = abs(q); y = np.sign(q) * (hw[i] - k) * math.sin(min(1, a * 1.02) * math.pi / 2) ** .8; z = keel[i] + dz + (sheer[i] - keel[i] - dz * .2) * a ** 2.3 + .006 * math.cos(a * 18.8); V.append(((s[i] - .45) * L, y, z))
        F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; U = [((V[q][0]), (V[q][1] + V[q][2])) for f in F for q in f]; return V, F, U
    V, F, U = shell(0, 0); out.raw(T(V), F, U); V, F, U = shell(.022, .026); ins.raw(T(V), [f[::-1] for f in F], [u for i in range(len(F)) for u in U[i * 4:i * 4 + 4][::-1]]); t = np.linspace(-.45 * L, .55 * L, 34)
    for q in (-1, 1): thw.sweep(T([(x, q * np.interp((x / L + .45), s, hw), np.interp(x / L + .45, s, sheer) + .008) for x in t]), [(-.022, -.018), (.022, -.018), (.022, .018), (-.022, .018)], smooth=False)
    tr = [(-.45 * L, y, z) for y, z in ((-hw[0], sheer[0]), (hw[0], sheer[0]), (hw[0] * .55, keel[0] + .05), (-hw[0] * .55, keel[0] + .05))]; thw.raw(T(tr), [(0, 1, 2, 3)], [(p[1], p[2]) for p in tr], .3, False)
    for x, z in ((-.30, .30), (.02, .30), (.30, .36)): w_ = 2 * np.interp(x + .45, s, hw) - .06; thw.boxes([T([x * L, 0, z])], [(.24, w_, .026)], R, ch=.006, seed=int(x * 99))
    for x in np.arange(-.38, .40, .085): w_ = np.interp(x + .45, s, hw); ins.sweep(T([(x * L, (w_ - .035) * math.sin(q * np.pi / 2) ** .8 * sg if q > 0 else 0, np.interp(x + .45, s, keel) + .04 + (np.interp(x + .45, s, sheer) - np.interp(x + .45, s, keel) - .03) * q ** 2.3) for sg in (1,) for q in np.linspace(0, 1, 9)]), circ(.011, 6)); ins.sweep(T([(x * L, -(w_ - .035) * math.sin(q * np.pi / 2) ** .8, np.interp(x + .45, s, keel) + .04 + (np.interp(x + .45, s, sheer) - np.interp(x + .45, s, keel) - .03) * q ** 2.3) for q in np.linspace(0, 1, 9)]), circ(.011, 6))
    for sg, a in ((-1, .10), (1, -.06)): p0, p1 = np.array([-.25 * L, sg * .20, .36]), np.array([.30 * L, sg * (.26 + a), .42]); d = (p1 - p0) / np.linalg.norm(p1 - p0); thw.cyl(T(p0), T(p1), .019, 10); ora.boxes([T(p1 + d * .22)], [(.48, .125, .014)], R @ rotz(math.atan2(d[1], d[0])), ch=.005)
    t = np.linspace(0, 14, 120); rope.sweep(T(np.stack([.42 * L + .012 * t * np.cos(t), .012 * t * np.sin(t), np.full_like(t, .44) + .0 * t], 1) + np.array([-.05, 0, -.03])), circ(.008, 6)); return [b.done() for b in (out, ins, thw, ora, rope)]
def bale(c, yaw, r=.76, w=1.25, seed=0): # a round bale
    g = np.random.default_rng(seed); b = Batch('bale', straw()); R = rotz(yaw); c = np.asarray(c, float); n = 72; k = 14; t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; V = []
    for i in range(k): x = (i / (k - 1) - .5) * w; e = r * (1 - .045 * (abs(2 * i / (k - 1) - 1) ** 6)); V += [(x, (e + .010 * math.sin(a * 31 + i) + .012 * math.sin(a * 7 + i * .3)) * math.cos(a), (e + .010 * math.sin(a * 29 + i * 2)) * math.sin(a) * .97 + r * .95) for a in t]
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)]; U = [(math.atan2(V[q][2] - r, V[q][1]) * r, V[q][0]) for f in F for q in f]; b.raw(np.array(V) @ R.T + c, F, U, .4)
    for sg in (-1, 1): # the coil seen from the side
        q = 60; rr = np.linspace(0, r * .955, 26); V = [(sg * (w / 2 + .018 * math.sin(p * 46) + .010), p * math.cos(a), p * math.sin(a) * .97 + r * .95) for p in rr for a in np.linspace(0, 2 * np.pi, q + 1)[:-1]]; F = [(i * q + j, i * q + (j + 1) % q, (i + 1) * q + (j + 1) % q, (i + 1) * q + j) for i in range(25) for j in range(q)]; U = [(math.atan2(V[z][2] - r, V[z][1]) * .5, math.hypot(V[z][1], V[z][2] - r)) for f in F for z in f]; b.raw(np.array(V) @ R.T + c, F if sg < 0 else [f[::-1] for f in F], U if sg < 0 else [u for i in range(len(F)) for u in U[i * 4:i * 4 + 4][::-1]], .6)
    h = g.normal(size=(900, 3)); a = g.uniform(0, 6.283, 900); x = g.uniform(-.5, .5, 900) * w; P = np.stack([x, np.cos(a) * r, np.sin(a) * r * .97 + r * .95], 1); D = np.stack([h[:, 0] * .5, -np.sin(a) + h[:, 1] * .4 + np.cos(a) * .35, np.cos(a) + h[:, 2] * .4 + np.sin(a) * .35], 1); D /= np.linalg.norm(D, axis=1)[:, None]; l = g.uniform(.04, .12, 900)[:, None]; s = np.cross(D, UP); s /= np.linalg.norm(s, axis=1)[:, None]; V = np.stack([P - s * .002, P + s * .002, P + D * l + s * .001, P + D * l - s * .001], 1).reshape(-1, 3); b.raw(V @ R.T + c, np.arange(3600).reshape(-1, 4), None, .8); return [b.done()]
@M.once
def straw(name='straw', lo=(.16, .115, .05), hi=(.52, .40, .20)):
    m, t, b = material(name); w = t.sep(M.tx(t, 'wood', t.uv(1.6, 1.9))); n = t.sep(M.tx(t, 'noise', t.obj(.8), box=True)); c = t.mix(w[0], lo, hi); c = t.mix(t.math('MULTIPLY', t.rng(n[0], .4, 1.), .4), c, tuple(x * .5 for x in lo)); t.put(b.inputs['Base Color'], c); b.inputs['Roughness'].default_value = .85; t.put(b.inputs['Normal'], t.bump(t.math('ADD', w[0], t.math('MULTIPLY', n[2], .5)), .012)); return m
def wall(pts, h=.95, w=.62, seed=4): # dry stones along a line
    g = np.random.default_rng(seed); s = Batch('wall', M.stone()); P = np.array(pts, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; C, S, R = [], [], []
    for lay in range(6):
        for side in (-1, 0, 1):
            x = g.uniform(0, .2)
            while x < L[-1]:
                l = g.uniform(.16, .46); m_ = x + l / 2; p = np.array([np.interp(m_, L, P[:, j]) for j in range(2)]); q = np.array([np.interp(m_ + .1, L, P[:, j]) for j in range(2)]) - p; a = math.atan2(q[1], q[0]); t = h / 6; ww = w * (1 - lay * .06); C.append([p[0] - math.sin(a) * side * ww / 3, p[1] + math.cos(a) * side * ww / 3, lay * t + t / 2 + g.normal(0, .012)]); S.append((l * 1.03, ww / 2.6 * g.uniform(.85, 1.2), t * g.uniform(.95, 1.25))); R.append(rotz(a + g.normal(0, .07)) @ rotx(g.normal(0, .06)) @ roty(g.normal(0, .06))); x += l
    s.boxes(C, S, np.array(R), ch=.035, seed=seed); return [s.done()]
