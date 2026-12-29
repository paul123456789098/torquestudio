# what life adds to the yard
import bpy, math, numpy as np
from kit import Batch, rotx, roty, rotz
import mats as M, props
circ = props.circ
def add(ev, K):
    land, C, HX, HY = K['land'], K['C'], K['HX'], K['HY']; TX = .5625; TY = TX * 827 / 1512; pit = math.atan((3.0 - 1.95) / 30)
    def scr(p): x, y, z = p; z -= 1.95; d = y * math.cos(pit) + z * math.sin(pit); u = z * math.cos(pit) - y * math.sin(pit); return .5 + .5 * x / d / TX, .5 + .5 * u / d / TY
    def box(P, m=.012): q = [scr(p) for p in P]; x = [a for a, _ in q]; y = [b for _, b in q]; return (max(0, min(x) - m), min(1, max(x) + m), max(0, min(y) - m), min(1, max(y) + m))
    if ev == 'swing':
        x, y = 15.4, 36.6; z = land(x, y); rp = Batch('ropes', M.cloth('ropem', (.62, .50, .34), .1, 9.)); st = Batch('seat', M.paint('seat', '#f0560a', .4, .01, .15, coat=.3)); br = Batch('limb', M.timber('limb', (.06, .045, .034), (.17, .13, .10), .9, .2)); top = z + 5.1; br.sweep([(19.4, 38.3, z + 4.4), (17.9, 36.75, z + 4.98), (15.6, 36.3, z + 5.16), (13.6, 35.9, z + 5.35)], circ(.10, 10), scale=[1.5, 1.15, .9, .5]); R = rotz(.25); x = 17.75; top = z + 4.93; d = np.array([-math.sin(.045), 0, -math.cos(.045)]); s = np.array([x, y, 0]) + d * 4.12 + [0, 0, top]
        for q in (-1, 1): o = R @ np.array([.30 * q, .02, 0]); rp.sweep([np.array([x, y, top]) + o, s + o + [0, 0, .30]], circ(.021, 8))
        B_ = lambda *q: s + R @ np.array(q); st.boxes([B_(0, 0, 0), B_(0, .17, .24), B_(-.29, 0, .15), B_(.29, 0, .15), B_(0, -.17, .13), B_(0, -.19, .30)], [(.60, .38, .05), (.60, .05, .50), (.05, .38, .32), (.05, .38, .32), (.60, .05, .24), (.66, .07, .07)], R, ch=.02); [b.done() for b in (rp, st, br)]; return box([(13.4, 35.5, z), (19.6, 38.5, z), (13.4, 35.5, z + 5.6), (18.4, 36.6, z)], .008)
    if ev == 'ladder':
        x, y = 1.3, 26.5; z = land(x, y); w = Batch('ladder', M.timber('ladder', (.20, .13, .07), (.50, .35, .20), .6)); R = rotz(-.35) @ rotx(-.16); L = 15.; P = lambda a, h: np.array([x, y, z - .05]) + R @ np.array([a, 0, h])
        for q in (-1, 1): w.sweep([P(q * (.30 - .006 * h), h) for h in np.linspace(0, L, 12)], [(-.018, -.036), (.018, -.036), (.018, .036), (-.018, .036)], up=(0, 1, 0), smooth=False)
        for h in np.arange(.35, L, .31): w.cyl(P(-.29, h), P(.29, h), .016, 8, rnd=(h * 7) % 1)
        w.done(); return box([(x - .7, y, z), (x + 4.4, y, z), P(0, 7.8), P(.6, 0), (x + 3., y + 1, z)], .01)
    if ev == 'chairs':
        for x, y, a, c in ((-6.4, 26.4, .30, '#0b4350'), (-4.9, 26.0, -.15, '#f0560a')):
            z = land(x, y); b = Batch('adir', M.paint('adir' + c[1:], c, .42, .01, .2, coat=.25)); R = rotz(a); P = lambda p: np.array([x, y, z]) + R @ np.asarray(p, float); bk = rotx(math.radians(-24)); se = rotx(math.radians(12))
            for i in range(6): b.boxes([P([(i - 2.5) * .096, .30 - .0, .40])] if False else [P(np.array([(i - 2.5) * .096, .34, .22]) + bk @ np.array([0, 0, .45]))], [(.088, .018, .86 + .10 * math.cos((i - 2.5) * .55))], R @ bk, ch=.004, seed=i)
            for i in range(5): b.boxes([P([0, -.24 + i * .115, .36 - i * .024])], [(.56, .105, .018)], R @ se, ch=.004, seed=i + 9)
            for q in (-1, 1): b.boxes([P([q * .36, .02, .56])], [(.14, .74, .020)], R, ch=.006); b.boxes([P([q * .31, -.28, .275])], [(.022, .10, .55)], R, ch=.004); b.boxes([P([q * .29, .10, .19])], [(.022, .98, .11)], R @ se, ch=.004)
            b.done()
        x, y = -5.64, 25.8; z = land(x, y); t = Batch('sidet', M.timber('sidet', (.20, .13, .07), (.50, .35, .20), .6)); t.lathe([(0, .46), (.24, .46), (.245, .445), (.24, .43), (0, .43)], (x, y, z), 28); [t.cyl((x + .06 * math.cos(q), y + .06 * math.sin(q), z + .43), (x + .19 * math.cos(q), y + .19 * math.sin(q), z), .014, 8) for q in (0.3, 2.4, 4.5)]; t.done(); m = Batch('mugs', M.paint('mugsp', '#f6f2e8', .25, 0, .05, coat=.5)); [m.lathe([(0, .462), (.036, .462), (.040, .47), (.041, .55), (.036, .55), (.034, .48), (0, .475)], (x + dx, y + dy, z), 20) for dx, dy in ((-.09, .02), (.10, -.05))]; m.done(); return box([(-7.2, 26, z), (-1.6, 26.4, z), (-7., 26.6, z + 1.35), (-5, 25.2, z)], .008)
    if ev == 'scope':
        x, y = -.4, 23.2; z = land(x, y); b = Batch('tube', M.paint('tube', '#f3efe4', .28, 0, .08, coat=.5, brush=0.)); o = Batch('tubeo', M.paint('tubeo', '#f0560a', .3, 0, .08, coat=.5, brush=0.)); k = Batch('tubek', M.metal('tubek', (.12, .12, .12), .45, .3)); w = Batch('trip', M.timber('trip', (.20, .13, .07), (.50, .35, .20), .5)); c = np.array([x, y, z + 1.32]); d = np.array([-.50, .35, .79]); d /= np.linalg.norm(d); b.cyl(c - d * .42, c + d * .46, .062, 28); o.cyl(c + d * .44, c + d * .62, .074, 28); k.cyl(c + d * .60, c + d * .625, .066, 28); k.cyl(c - d * .56, c - d * .40, .032, 20); k.cyl(c - d * .56, c - d * .56 + np.array([-.02, -.07, .05]), .022, 14); k.cyl(c - d * .1 + np.array([0, 0, -.16]), c - d * .1, .035, 14)
        for q in (.5, 2.6, 4.7): f = np.array([x + .52 * math.cos(q), y + .52 * math.sin(q), z]); w.sweep([c - d * .1 + np.array([0, 0, -.14]), f], [(-.022, -.012), (.022, -.012), (.022, .012), (-.022, .012)], smooth=False)
        [q.done() for q in (b, o, k, w)]; return box([(x - 1.1, y, z), (x + 3.4, y, z), (x - 1.1, y, z + 2.2), (x, y - .9, z)], .008)
    if ev == 'umbrella':
        x, y = 4.0 - 1.9, 25.4; z = land(x, y); a = Batch('cana', M.cloth('cana', (.86, .17, .012), .42, 2.)); b = Batch('canb', M.cloth('canb', (.88, .84, .76), .42, 2.)); p = Batch('pole', M.timber('pole', (.20, .13, .07), (.50, .35, .20), .5)); top = np.array([x, y, z + 2.95]); R = 1.75; tl = rotx(.10) @ roty(-.12); n = 8
        for i in range(n):
            V = []; k = 9; m = 10
            for r in range(m):
                u = r / (m - 1)
                for j in range(k): t = j / (k - 1); th = (i + t) * 6.2832 / n; e = 4 * t * (1 - t); rr = R * u * (1 - .10 * e * u); h = -.62 * u ** 1.7 - .10 * e * u * u * (1 if u > .4 else .4); V.append(tl @ np.array([rr * math.cos(th), rr * math.sin(th), h]) + top)
            F = [(r * k + j, r * k + j + 1, (r + 1) * k + j + 1, (r + 1) * k + j) for r in range(m - 1) for j in range(k - 1)]; (a if i % 2 else b).raw(V, F, [(V[q][0], V[q][1]) for f in F for q in f], i / n); th = i * 6.2832 / n; p.sweep([tl @ np.array([R * u * math.cos(th), R * u * math.sin(th), -.62 * u ** 1.7 - .02]) + top for u in np.linspace(0, 1, 9)], circ(.008, 6))
        p.cyl(top + tl @ np.array([0, 0, .12]), top + tl @ np.array([0, 0, -2.98]), .024, 14); [q.done() for q in (a, b, p)]; return box([(x - 2.2, y, z), (x + 6.5, y + 1, z), (x - 2, y, z + 3.2), (x, y - 1.6, z)], .008)
