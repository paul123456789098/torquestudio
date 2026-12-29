# the farmhouse with a handle. x along the ridge, front looks to -y, z=0 is the floor
import bpy, math, numpy as np
from kit import Batch, rotx, roty, rotz
import mats as M
LX, LY, WH, SL = 5.0, 3.7, 5.5, .9; RZ = WH + LY * SL; ANG = math.atan(SL); GZ = -.78; EX = .112
WIN = {'front': [(-3.65, .72, .92, 1.62), (-1.95, .72, .92, 1.62), (1.95, .72, .92, 1.62), (3.65, .72, .92, 1.62), (-3.65, 3.42, .88, 1.46), (-1.85, 3.42, .88, 1.46), (0, 3.42, .88, 1.46), (1.85, 3.42, .88, 1.46), (3.65, 3.42, .88, 1.46)],
       'back': [(-3.4, .72, .92, 1.62), (-1.2, 1.1, .92, 1.2), (2.9, .72, .92, 1.62), (-3.4, 3.42, .88, 1.46), (0, 3.42, .88, 1.46), (3.4, 3.42, .88, 1.46)],
       'right': [(-1.75, .72, .92, 1.62), (1.75, .72, .92, 1.62), (-1.55, 3.42, .88, 1.46), (1.55, 3.42, .88, 1.46)], 'left': [(-1.75, .72, .92, 1.62), (1.75, .72, .92, 1.62), (-1.55, 3.42, .88, 1.46), (1.55, 3.42, .88, 1.46)]}
WALL = {'front': (np.array([0, -LY, 0.]), np.array([1., 0, 0]), np.array([0, -1., 0]), LX), 'back': (np.array([0, LY, 0.]), np.array([-1., 0, 0]), np.array([0, 1., 0]), LX), 'right': (np.array([LX, 0, 0.]), np.array([0, 1., 0]), np.array([1., 0, 0]), LY), 'left': (np.array([-LX, 0, 0.]), np.array([0, -1., 0]), np.array([-1., 0, 0]), LY)}
UP = np.array([0, 0, 1.]); PXS = [-4.86, -2.92, -1.05, 1.05, 2.92, 4.86]; AZ = 6.95
def cfg(lx=5., ly=3.7, wh=5.5, win=None, px=None, az=None): # other sizes of the same house
    global LX, LY, WH, RZ, WIN, WALL, PXS, AZ
    LX, LY, WH = lx, ly, wh; RZ = WH + LY * SL; WIN = win or WIN0; AZ = az or WH + 1.45; PXS = px or [-4.86, -2.92, -1.05, 1.05, 2.92, 4.86]
    WALL = {'front': (np.array([0, -LY, 0.]), np.array([1., 0, 0]), np.array([0, -1., 0]), LX), 'back': (np.array([0, LY, 0.]), np.array([-1., 0, 0]), np.array([0, 1., 0]), LX), 'right': (np.array([LX, 0, 0.]), np.array([0, 1., 0]), np.array([1., 0, 0]), LY), 'left': (np.array([-LX, 0, 0.]), np.array([0, -1., 0]), np.array([-1., 0, 0]), LY)}
WIN0 = WIN
CABIN = dict(lx=3.3, ly=2.9, wh=3.55, az=4.72, px=[-3.16, -1.05, 1.05, 3.16], win={'front': [(-2.1, .72, .92, 1.62), (2.1, .72, .92, 1.62)], 'back': [(-1.6, .72, .92, 1.62), (1.6, .72, .92, 1.62)], 'right': [(-1.3, .72, .86, 1.62), (1.3, .72, .86, 1.62)], 'left': [(-1.3, .72, .86, 1.62), (1.3, .72, .86, 1.62)]})
WING = dict(lx=3.6, ly=2.8, wh=4.6, az=5.7, px=None, win={'front': [(-2.4, .72, .92, 1.62), (0, .72, .92, 1.62), (2.4, .72, .92, 1.62), (-2.4, 2.9, .80, 1.15), (0, 2.9, .80, 1.15), (2.4, 2.9, .80, 1.15)], 'back': [(-1.6, .72, .92, 1.62), (1.6, .72, .92, 1.62)], 'right': [(0, .72, .92, 1.62)], 'left': [(-1.2, .72, .92, 1.62), (1.2, .72, .92, 1.62)]})
def fr(w): o, u, n, L = WALL[w]; return np.stack([u, n, UP], 1) # columns: along, out, up
def build(col=None, lit=True, under=True, lamps=1., seed=3, lod=0, porch=True, grip=1., chim=True, door=True, tag=''):
    rg = np.random.default_rng(seed); B = {}
    def b(k, mat): B.setdefault(k, Batch(k, mat)); return B[k]
    sid = b('siding', M.paint('siding', '#ece6d8', .55, .022, .55)); tri = b('trim', M.paint('trim', '#f1ece0', .46, .016, .42)); tea = b('shutter', M.paint('shutter', '#0b4350', .42, .02, .30, coat=.2)); ora = b('door', M.paint('door', '#e8540a', .34, .006, .18, coat=.35, brush=.05)); gla = b('glass', M.glass()); shg = b('shingles', M.slate()); dek = b('deck', M.paint('deck', '#7f8a87', .62, .10, .7)); blu = b('ceiling', M.paint('ceiling', '#b9cfca', .5, .004, .25)); inn = b('inner', M.flat('inner', (.42, .36, .28))); cur = b('curtain', M.cloth('curtain', (.70, .66, .58), .5, 3.)); brk = b('bricks', M.brick()); mor = b('mortar', M.mortar()); gal = b('zinc', M.metal('zinc', (.50, .50, .49), .42, .5)); bra = b('brass', M.metal('brass', (.62, .40, .15), .26, .5)); irn = b('iron', M.metal('iron', (.10, .10, .10), .5, .4)); und = b('beams', M.timber('beams', (.055, .036, .024), (.17, .115, .07), .82, .25)); lam = b('lamp', M.glow('lamp', (1., .50, .18), 14. * lamps))
    # ---- walls: clapboards row by row, cut round every opening
    for w in WALL:
        o, u, n, L = WALL[w]; R = fr(w) @ rotx(math.radians(-6.6)); ops = [(q[0], q[1] - .10, q[2] / 2 + .10, q[1] + q[3] + .12) for q in WIN[w]]
        if w == 'front' and door: ops.append((0, -.6, 1.02, 2.66))
        C, S = [], []; z = -.24
        while z < (WH - .05 if w in ('front', 'back') else RZ - .12):
            zc = z + EX / 2; hw = L if zc < WH else (RZ - zc) / SL - .02; iv = [(-hw, hw)]; cut = [(a - k, a + k) for a, z0, k, z1 in ops if z + EX > z0 and z < z1]
            if w in ('right', 'left') and abs(zc - AZ) < .56: k = math.sqrt(max(0, .56 ** 2 - (zc - AZ) ** 2)); cut.append((-k, k))
            for a, c in cut: iv = [q for i in iv for q in ((i[0], min(i[1], a)), (max(i[0], c), i[1])) if q[1] - q[0] > .03]
            for a, c in iv:
                x = a
                while x < c - .01:
                    e = min(c, x + rg.uniform(1.7, 3.9)); e = c if c - e < .35 else e; C.append(o + u * (x + e) / 2 + n * (.012 + rg.normal(0, .0012)) + UP * (zc + rg.normal(0, .0012))); S.append((e - x - .0025, .0165, EX + .030)); x = e
            z += EX
        sid.boxes(C, S, R, ch=.0025, seed=ord(w[0])); inn.boxes([o - n * .09 + UP * 2.7], [(2 * L - .02, .02, 5.6)], fr(w), ch=0) if False else None
        # inner skin with the openings left out, so that rooms are rooms
        zs = sorted({0., WH} | {v for a, z0, k, z1 in ops for v in (max(0, z0 + .1), min(WH, z1 - .12))})
        for z0, z1 in zip(zs[:-1], zs[1:]):
            zc = (z0 + z1) / 2; iv = [(-L, L)]
            for a, y0, k, y1 in ops:
                if y0 + .1 < zc < y1 - .12: iv = [q for i in iv for q in ((i[0], min(i[1], a - k + .1)), (max(i[0], a + k - .1), i[1])) if q[1] - q[0] > .01]
            for a, c in iv: inn.boxes([o + u * (a + c) / 2 - n * .08 + UP * zc], [(c - a, .10, z1 - z0)], fr(w), ch=0)
        for q in WIN[w]: window(b, o, u, n, *q, rg, lit)
    for sx in (-1, 1):
        for sy in (-1, 1): tri.boxes([(sx * (LX + .012 - .055), sy * (LY + .026), WH / 2 - .15), (sx * (LX + .026), sy * (LY + .012 - .055), WH / 2 - .15)], [(.135, .024, WH + .26), (.024, .135, WH + .26)], ch=.004)
    tri.boxes([(0, -LY - .03, -.33), (0, LY + .03, -.33)], [(2 * LX + .1, .035, .2)] * 2, ch=.006); tri.boxes([(LX + .03, 0, -.33), (-LX - .03, 0, -.33)], [(.035, 2 * LY + .1, .2)] * 2, ch=.006); tri.boxes([(0, -LY - .03, WH - .16), (0, LY + .03, WH - .16)], [(2 * LX + .1, .03, .26)] * 2, ch=.005)
    # ---- attic round windows
    for w in ('right', 'left'):
        o, u, n, L = WALL[w]; t = np.linspace(0, 2 * np.pi, 49)[:-1]; ring = lambda r, d: [o + u * math.cos(a) * r + UP * (AZ + math.sin(a) * r) + n * d for a in t]; tri.sweep(ring(.49, .02), [(-.055, -.018), (.055, -.018), (.055, .02), (.02, .03), (-.055, .02)], up=n, closed=True, smooth=False); tri.sweep(ring(.40, -.02), [(-.03, -.03), (.03, -.03), (.03, .03), (-.03, .03)], up=n, closed=True, smooth=False); F = fr(w); tri.boxes([o + UP * AZ - n * .02], [(.8, .03, .026)], F, ch=.003); tri.boxes([o + UP * AZ - n * .02], [(.026, .03, .8)], F, ch=.003)
        for sx in (-1, 1):
            for sy in (-1, 1): pane(gla, o + u * sx * .2 + UP * (AZ + sy * .2) - n * .02, u, .4, .4, n, rg)
    if door:
        # ---- door
        dr = np.array([0, -LY, 0.]); F = fr('front'); D = lambda x, y, z: dr + np.array([x, -y, z]); ora.boxes([D(0, -.03, 1.06)], [(.92, .045, 2.10)], F, ch=.004)
        for x in (-.21, .21): ora.boxes([D(x, .0, .52)], [(.30, .02, .62)], F, ch=.012); ora.boxes([D(x, .006, .52)], [(.20, .02, .50)], F, ch=.012)
        ora.boxes([D(x, .0, z) for x, z in ((-.21, .175), (.21, .175))], [(.40, .012, .06)], F, ch=.004); tri.boxes([D(0, .02, 1.0 + .60 + q) for q in (-.42, 0, .42)], [(.70, .03, .03)], F, ch=.003) if False else None
        for ix in (-1, 0, 1):
            for iz in range(3): pane(gla, D(ix * .235, .002, 1.20 + iz * .29), F[:, 0], .20, .25, F[:, 1], rg); 
        for ix in range(4): ora.boxes([D(-.352 + ix * .235, .004, 1.49)], [(.035, .024, .90)], F, ch=.004)
        for iz in range(4): ora.boxes([D(0, .004, 1.055 + iz * .29)], [(.74, .024, .035)], F, ch=.004)
        bra.lathe([(0, .085), (.022, .082), (.033, .062), (.030, .042), (.012, .030), (.012, .010), (.036, .006), (.038, 0)], D(.385, .0, .98), 24, R=np.stack([F[:, 0], F[:, 2], F[:, 1]], 1)); irn.boxes([D(.385, -.002, 1.12)], [(.04, .01, .12)], F, ch=.004)
        for sx in (-1, 1):
            tri.boxes([D(sx * .52, .005, 1.24)], [(.10, .075, 2.52)], F, ch=.005); tri.boxes([D(sx * .96, .012, 1.24)], [(.12, .06, 2.56)], F, ch=.005); tri.boxes([D(sx * .74, -.02, .36)], [(.34, .03, .72)], F, ch=.004); tri.boxes([D(sx * .74, .0, .38)], [(.22, .02, .46)], F, ch=.01)
            for iz in range(4): pane(gla, D(sx * .74, -.02, .92 + iz * .345), F[:, 0], .33, .32, F[:, 1], rg); tri.boxes([D(sx * .74, -.01, .745 + iz * .345)], [(.34, .035, .028)], F, ch=.003)
        tri.boxes([D(0, .01, 2.155), D(0, .015, 2.56)], [(1.94, .07, .08), (2.04, .07, .14)], F, ch=.005); tri.boxes([D(0, .05, 2.65)], [(2.16, .13, .035)], F, ch=.006)
        for ix in range(-2, 3): pane(gla, D(ix * .36, -.02, 2.345), F[:, 0], .33, .28, F[:, 1], rg); tri.boxes([D(ix * .36 + .18, -.01, 2.345)], [(.028, .035, .30)], F, ch=.003)
        dek.boxes([D(0, .06, -.01)], [(1.3, .22, .035)], F, ch=.006)
    if porch:
        # ---- porch
        x = -LX
        C, S = [], []
        while x < LX: C.append((x + .046, -LY - 1.14 + rg.normal(0, .003), -.045 + rg.normal(0, .0012))); S.append((.0895, 2.30, .028)); x += .092
        dek.boxes(C, S, ch=.003, seed=7); tri.boxes([(0, -LY - 2.27, -.16)], [(2 * LX + .06, .03, .20)], ch=.004)
        PX = PXS; py = -LY - 2.12
        for x in PX:
            tri.boxes([(x, py, 1.28), (x, py, .10), (x, py, 2.40), (x, py, 2.46), (x, py, .235)], [(.125, .125, 2.6), (.17, .17, .22), (.165, .165, .07), (.20, .20, .045), (.15, .15, .03)], ch=.010)
            for s in (-1, 1): # a small sawn bracket on either side of every post
                if abs(x + s * .3) < LX: t = np.linspace(0, np.pi / 2, 9); p = [(x + s * (.07 + .30 * (1 - math.sin(a))), py, 2.44 - .30 * (1 - math.cos(a))) for a in t]; tri.sweep(p, [(-.022, -.022), (.022, -.022), (.022, .022), (-.022, .022)], up=(0, 1, 0), smooth=False)
        tri.boxes([(0, py, 2.60)], [(2 * LX + .1, .15, .24)], ch=.006); tri.boxes([(sx * (LX - .07), (py - LY) / 2, 2.60) for sx in (-1, 1)], [(.13, 2.0, .22)] * 2, ch=.006)
        for a, c in [(a, c) for a, c in zip(PXS[:-1], PXS[1:]) if not (a < 0 < c)]:
            l = c - a - .12; m_ = (a + c) / 2; tri.boxes([(m_, py, .90), (m_, py, .13)], [(l, .085, .05), (l, .06, .05)], ch=.010); k = int(l / .115); xs = m_ + (np.arange(k) - (k - 1) / 2) * l / k; tri.boxes(np.stack([xs, np.full(k, py), np.full(k, .51)], 1), (.034, .034, .74), ch=.004)
        for sx in (-1, 1):
            l = 1.98; m_ = -LY - 1.06; x = sx * (LX - .14); tri.boxes([(x, m_, .90), (x, m_, .13)], [(.085, l, .05), (.06, l, .05)], ch=.010); k = 17; ys = m_ + (np.arange(k) - 8) * l / k; tri.boxes(np.stack([np.full(k, x), ys, np.full(k, .51)], 1), (.034, .034, .74), ch=.004)
        a = math.atan(.56 / 2.55); C, S = [], []; x = -LX - .1
        while x < LX + .1: C.append((x + .045, -LY - 1.1, 2.735)); S.append((.088, 2.15, .014)); x += .09
        blu.boxes(C, S, ch=.004, seed=9); shingle(shg, rg, -LX - .28, LX + .28, np.array([0, -LY - .0, 3.36]), np.array([0, -math.cos(a), -math.sin(a)]), 2.62, a, 1); tri.boxes([(0, -LY - 2.56, 2.765)], [(2 * LX + .56, .03, .14)], ch=.005); gutter(gal, tri, -LX - .28, LX + .28, -LY - 2.62, 2.80); tri.boxes([(0, -LY - 1.30, 2.99)], [(2 * LX + .5, 2.5, .02)], rotx(a), ch=0); tri.boxes([(sx * (LX + .27), -LY - 1.28, 3.0) for sx in (-1, 1)], [(.03, 2.62, .14)] * 2, rotx(a), ch=.004)
        for i in range(4): dek.boxes([(0, -LY - 2.45 - i * .27, -.21 - i * .175)], [(1.95, .30, .032)], ch=.006); tri.boxes([(0, -LY - 2.33 - i * .27, -.30 - i * .175)], [(1.9, .02, .15)], ch=.003)
        for sx in (-1, 1): p = [(sx * .97, -LY - 2.3, -.32), (sx * .97, -LY - 3.36, -.99)]; tri.sweep(p, [(-.02, -.13), (.02, -.13), (.02, .13), (-.02, .13)], smooth=False)
        # crossed laths under the porch
        C, S, R = [], [], []
        for d in (-1, 1):
            for x in np.arange(-LX - .2, LX + .3, .15):
                if abs(x) < .8 or abs(x) > LX + .28: continue
                r_ = roty(d * math.radians(46)); lo, hi = (1.045, LX - .01) if x > 0 else (-LX + .01, -1.045); t0, t1 = sorted(((lo - x) / r_[0, 0], (hi - x) / r_[0, 0])); t0, t1 = max(t0, -.38), min(t1, .38) # laths end at the posts
                if t1 - t0 > .05: C.append(np.array([x, -LY - 2.24 - .004 * d, -.50]) + r_[:, 0] * (t0 + t1) / 2); S.append((t1 - t0, .006, .032)); R.append(r_)
        tri.boxes(C, S, np.array(R), ch=.001, seed=12); tri.boxes([(sx * (LX + 1.04) / 2, -LY - 2.255, -.74) for sx in (-1, 1)], [(LX - 1.04, .022, .08)] * 2, ch=.003)
        # a lantern by the door, a bench, pots
        lan = np.array([1.32, -LY - .17, 1.92]); irn.boxes([lan + (0, .12, .05), lan + (0, .05, .18), lan + (0, 0, .13), lan + (0, 0, -.13)], [(.09, .02, .16), (.02, .16, .02), (.15, .15, .02), (.12, .12, .02)], ch=.003); irn.boxes([lan + (sx * .055, sy * .055, 0) for sx in (-1, 1) for sy in (-1, 1)], [(.010, .010, .25)] * 4, ch=.001); irn.lathe([(.10, .14), (.06, .20), (.02, .235), (.0, .24)], lan, 4); lam.lathe([(0, .055), (.022, .045), (.03, .0), (.02, -.05), (0, -.06)], lan, 16)
        bx = -3.0 if LX > 4 else 99.; dek.boxes([(bx, -LY - .42, .44), (bx, -LY - .56, .44), (bx, -LY - .28, .44)], [(1.5, .12, .03)] * 3, ch=.006); dek.boxes([(bx, -LY - .19, z) for z in (.62, .78)], [(1.5, .025, .12)] * 2, ch=.006); irn.boxes([(bx + sx * .66, -LY - .42, .21) for sx in (-1, 1)], [(.04, .42, .42)] * 2, ch=.006)
    # ---- the roof
    for sg in (-1, 1):
        d = np.array([0, sg * math.cos(ANG), -math.sin(ANG)]); shingle(shg, rg, -LX - .36, LX + .36, np.array([0, 0, RZ + .06]), d, (LY + .44) / math.cos(ANG), ANG * (1 if sg < 0 else -1), sg); m_ = np.array([0, 0, RZ + .02]) + d * (LY + .42) / math.cos(ANG) / 2; und.boxes([m_], [(2 * LX + .68, (LY + .42) / math.cos(ANG), .03)], rotx(-sg * ANG), ch=0)
        ez = RZ - (LY + .43) * SL; tri.boxes([(0, sg * (LY + .42), ez - .06)], [(2 * LX + .74, .028, .20)], ch=.005); tri.boxes([(0, sg * (LY + .21), ez - .145)], [(2 * LX + .66, .42, .018)], ch=.003); gutter(gal, tri, -LX - .37, LX + .37, sg * (LY + .50), ez + .0, sg)
        for sx in (-1, 1): l = (LY + .45) / math.cos(ANG); c = np.array([sx * (LX + .345), 0, RZ - .05]) + d * l / 2; tri.boxes([c], [(.03, l, .19)], rotx(-sg * ANG), ch=.005); c = np.array([sx * (LX + .17), 0, RZ - .135]) + d * l / 2; tri.boxes([c], [(.36, l, .016)], rotx(-sg * ANG), ch=.003); c = np.array([sx * (LX + .366), 0, RZ + .02]) + d * l / 2; tri.boxes([c], [(.02, l, .05)], rotx(-sg * ANG), ch=.004)
    x = -LX - .36; C, S, R = [], [], []
    while x < LX + .3:
        for sg in (-1, 1): C.append((x + .15, sg * .085, RZ + .055)); S.append((.33, .22, .012)); R.append(rotx(-sg * ANG) @ roty(math.radians(1.4)) @ rotz(rg.normal(0, .012)))
        x += .24
    shg.boxes(C, S, np.array(R), ch=.002, seed=21)
    if chim: chimney(brk, mor, b, rg)
    if grip: handle(b, grip)
    # ---- inside
    for z in (-.03, 2.72): inn.boxes([(0, 0, z)], [(2 * LX - .1, 2 * LY - .1, .06)], ch=0)
    inn.boxes([(0, 0, WH)], [(2 * LX - .1, 2 * LY - .1, .04)], ch=0); fl = [(1.35, 2.6)] + ([(2.76 + (WH - 2.8) / 2, WH - 2.8)] if WH > 4.1 else []); [(inn.boxes([(x, 0, z) for x in (-1.5, 1.5)], [(.1, 2 * LY - .2, h)] * 2, ch=0), inn.boxes([(sx * (LX + 1.5) / 2, .4, z) for sx in (-1, 1)], [(LX - 1.6, .1, h)] * 2, ch=0)) for z, h in fl]
    if under: below(b, und, rg)
    obs = {k: v.done(col) for k, v in B.items()}; obs = {k: v for k, v in obs.items() if v}
    if lit:
        for i, (x, y, z, e) in enumerate([(3.0, -1.9, 1.7, 1.), (-3.1, -1.9, 1.7, .55), (0, -1.6, 2.2, .8), (1.9, -1.9, 4.6, .7), (3.6, 1.9, 1.8, .8), (3.7, -.8, 4.5, .35)]):
            if z > WH: continue
            x, y = x * LX / 5, y * LY / 3.7
            l = bpy.data.lights.new('room%d' % i, 'POINT'); l.energy = 62 * e * lamps; l.color = (1., .56, .24); l.shadow_soft_size = .12; o = bpy.data.objects.new(l.name, l); o.location = (x, y, z); (col or bpy.context.scene.collection).objects.link(o); obs[l.name] = o
        if not door: return obs
        l = bpy.data.lights.new('porch', 'POINT'); l.energy = 26 * lamps; l.color = (1., .55, .22); l.shadow_soft_size = .035; o = bpy.data.objects.new('porch', l); o.location = lan + (0, -.0, .0); (col or bpy.context.scene.collection).objects.link(o); obs['porch'] = o
    return obs
def pane(g, c, u, w, h, n, rg): # one sheet of old glass, a degree or two out of true
    u, n = np.asarray(u, float), np.asarray(n, float); a, e = rg.normal(0, .010, 2); U = u + n * a; V = UP + n * e; V4 = [c - U * w / 2 - V * h / 2, c + U * w / 2 - V * h / 2, c + U * w / 2 + V * h / 2, c - U * w / 2 + V * h / 2]; k = rg.random(2) * 9; g.raw(V4, [(0, 1, 2, 3)], [(k[0], k[1]), (k[0] + w, k[1]), (k[0] + w, k[1] + h), (k[0], k[1] + h)], rg.random(), False)
def window(b, o, u, n, x, zb, w, h, rg, lit):
    tri, gla, cur, tea = b('trim', None), b('glass', None), b('curtain', None), b('shutter', None); F = np.stack([u, n, UP], 1); P = lambda a, d, z: o + u * (x + a) + n * d + UP * (zb + z); T = lambda c, s, ch=.004: tri.boxes(c, s, F, ch=ch)
    T([P(-w / 2 - .052, .028, h / 2), P(w / 2 + .052, .028, h / 2)], [(.105, .030, h + .02)] * 2); T([P(0, .030, h + .065)], [(w + .23, .034, .13)]); T([P(0, .058, h + .145)], [(w + .30, .10, .032)], .008); T([P(0, .055, -.026)], [(w + .28, .13, .046)], .010); T([P(0, .026, -.095)], [(w + .20, .022, .09)])
    T([P(-w / 2 - .008, -.05, h / 2), P(w / 2 + .008, -.05, h / 2)], [(.018, .13, h)] * 2, .002); T([P(0, -.05, h + .006)], [(w, .13, .018)], .002)
    for k, d in ((1, -.012), (0, -.050)): # upper sash outside, lower inside
        z0 = h / 2 * k; hh = h / 2 + (.02 if k == 0 else 0); T([P(-w / 2 + .024, d, z0 + hh / 2), P(w / 2 - .024, d, z0 + hh / 2)], [(.046, .034, hh)] * 2, .003); T([P(0, d, z0 + (.034 if k == 0 else .019))], [(w - .09, .034, .068 if k == 0 else .038)], .003); T([P(0, d, z0 + hh - (.019 if k == 0 else .023))], [(w - .09, .034, .038 if k == 0 else .046)], .003); T([P(0, d, z0 + hh / 2)], [(.021, .026, hh - .06)], .002)
        for sx in (-1, 1): pane(gla, P(sx * (w - .09) / 4, d - .002, z0 + hh / 2 + (.012 if k == 0 else 0)), u, (w - .09) / 2, hh - .07, n, rg)
    op = rg.uniform(.18, .42); 
    for s in (-1, 1): # drapes
        k = 46; t = np.linspace(0, 1, k); a = s * (w / 2 + .06 - t * op * w * .55); fold = .024 * np.sin(t * 40 + rg.uniform(0, 6)) + .012 * np.sin(t * 91 + rg.uniform(0, 6)); zz = np.array([h + .02, h * .72, h * .46, h * .2, -.02]); pin = np.array([1., .97, .93, .96, 1.0]); V = [P(s * (w / 2 + .06) + (aa - s * (w / 2 + .06)) * q, -.17 + f, z) for z, q in zip(zz, pin) for aa, f in zip(a, fold)]; i, j = np.meshgrid(np.arange(4), np.arange(k - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); Fq = np.stack([i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j], 1); L = np.r_[0, np.cumsum(np.hypot(np.diff(a), np.diff(fold)))]; U = np.stack([np.stack([L[j], zz[i]], 1), np.stack([L[j + 1], zz[i]], 1), np.stack([L[j + 1], zz[i + 1]], 1), np.stack([L[j], zz[i + 1]], 1)], 1); cur.raw(V, Fq, U, rg.random())
    if zb > 2.5 or abs(n[0]) > .5 or LX < 4: # shutters with real louvres
        sw = .40
        for s in (-1, 1):
            c = s * (w / 2 + .115 + sw / 2); S = lambda C, Z, ch=.003: tea.boxes(C, Z, F, ch=ch); S([P(c - sw / 2 + .025, .042, h / 2), P(c + sw / 2 - .025, .042, h / 2)], [(.05, .030, h + .03)] * 2); S([P(c, .042, z) for z in (.02, h / 2, h - .015)], [(sw - .08, .030, .075)] * 3); zs = [z for z in np.arange(.08, h - .06, .034) if abs(z - h / 2) > .05]; tea.boxes([P(c, .040, z) for z in zs], [(sw - .09, .006, .040)] * len(zs), F @ rotx(math.radians(38)), ch=.001); b('iron', None).boxes([P(c - s * sw / 2, .052, z) for z in (.2, h - .2)], [(.05, .006, .028)] * 2, F, ch=.001)
def shingle(g, rg, x0, x1, top, d, L, ang, sg):
    e = .138; k = int(L / e) + 1; C, S, R = [], [], []; Rb = rotx(-math.copysign(1, d[1]) * abs(math.atan2(-d[2], abs(d[1]))))
    nrm = np.cross(np.array([1., 0, 0]), d); nrm = nrm if nrm[2] > 0 else -nrm
    for i in range(k):
        y = L - i * e; x = x0 - rg.uniform(0, .2)
        while x < x1:
            w = rg.uniform(.17, .33); a, c = max(x, x0), min(x + w, x1); x += w
            if c - a < .05: continue
            l = .40; p = top + d * (y - l / 2 + rg.normal(0, .004)) + nrm * (.010 + rg.uniform(0, .004)); p[0] = (a + c) / 2; C.append(p); S.append((c - a - .005, l, .009)); R.append(Rb @ rotx(math.copysign(1, d[1]) * math.radians(1.7 + rg.normal(0, .25))) @ rotz(rg.normal(0, .006)))
    g.boxes(C, S, np.array(R), ch=.0018, seed=int(top[2] * 100) + (sg > 0))
def gutter(gal, tri, x0, x1, y, z, sg=-1):
    t = np.linspace(np.pi, 2 * np.pi, 13); sec = [(math.cos(a) * .062, math.sin(a) * .062) for a in t] + [(.066, .008), (.058, .004)] + [(math.cos(a) * .056, math.sin(a) * .056) for a in t[::-1]]; xs = np.linspace(x0, x1, 24); w = .006 * np.sin(xs * 1.3); gal.sweep([(x, y, z - .0 + q) for x, q in zip(xs, w)], sec, up=(0, 0, 1)); gal.boxes([(x, y, z - .02) for x in np.arange(x0 + .3, x1, .8)], (.02, .13, .10), ch=.002)
def chimney(brk, mor, b, rg):
    cx, cy, W, D = 3.35 * LX / 5, .55, .62, .86; z = RZ - .55; k = 0; C, S = [], []
    while z < RZ + 1.62:
        g = .0 if z < RZ + 1.22 else .035 if z < RZ + 1.30 else .07 if z < RZ + 1.52 else .035; w, d = W + 2 * g, D + 2 * g
        for s in (-1, 1):
            for L, ax in ((w, 0), (d, 1)):
                n = max(1, round(L / .215)); l = L / n; off = l / 2 if k % 2 else 0
                for i in range(n + 1):
                    a = -L / 2 + i * l - off; a0, a1 = max(a, -L / 2), min(a + l, L / 2)
                    if a1 - a0 < .04: continue
                    m_ = (a0 + a1) / 2; p = (cx + m_, cy + s * (d / 2 - .048), z) if ax == 0 else (cx + s * (w / 2 - .048), cy + m_, z); q = (a1 - a0 - .010, .095, .062) if ax == 0 else (.095, a1 - a0 - .010, .062); C.append(np.array(p) + rg.normal(0, .0016, 3)); S.append(q)
        z += .0735; k += 1
    brk.boxes(C, S, ch=.005, seed=31); mor.boxes([(cx, cy, RZ + .5)], [(W - .014, D - .014, 2.2)], ch=0); mor.boxes([(cx, cy, RZ + 1.40), (cx, cy, RZ + 1.66)], [(W + .10, D + .10, .2), (W + .02, D + .02, .06)], ch=.01)
    pot = b('pot', M.mortar('clay', (.36, .16, .085)))
    for s in (-1, 1): pot.lathe([(.10, 0), (.115, .02), (.105, .06), (.095, .30), (.115, .33), (.118, .37), (.095, .375), (.085, .33), (.078, .02)], (cx, cy + s * .21, RZ + 1.68), 28)
    zin = b('zinc', None); zin.boxes([(cx, cy - D / 2 - .012, RZ + .02), (cx - W / 2 - .012, cy, RZ - .05), (cx + W / 2 + .012, cy, RZ - .05)], [(W + .06, .012, .34), (.012, D + .1, .5), (.012, D + .1, .5)], ch=.002)
def handle(b, gs=1.): # what the whole life is held by
    g = b('grip', M.paint('grip', '#f0560a', .26, .012, .22, under=(.30, .30, .30), coat=.6, brush=.03, hue=0.)); bra, irn = b('brass', None), b('iron', None); S, H = 2.35 * gs, 1.55 * gs; z0 = RZ + .30
    t = np.linspace(0, 1, 97); th = np.pi * (1 - t); q = 2.9; x = S * np.sign(np.cos(th)) * np.abs(np.cos(th)) ** (2 / q); z = z0 + H * np.abs(np.sin(th)) ** (2 / q); P = np.stack([x, np.zeros_like(x), z], 1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = d / d[-1]; ui = np.linspace(0, 1, 121); P = np.stack([np.interp(ui, u, P[:, k]) for k in range(3)], 1)
    sec = [(.172 * np.sign(math.cos(a)) * abs(math.cos(a)) ** .62, .122 * np.sign(math.sin(a)) * abs(math.sin(a)) ** .62) for a in np.linspace(0, 2 * np.pi, 41)[:-1]]; m_ = (ui > .13) & (ui < .87); mid = (ui - .5) / .37; g.sweep(P[m_], sec, up=(0, 1, 0), scale=1.0 + .20 * np.clip(1 - mid[m_] ** 2, 0, 1) ** .8)
    for a, c in ((.055, .137), (.863, .945)): k = (ui >= a) & (ui <= c); bra.sweep(P[k], np.array(sec) * 1.10, up=(0, 1, 0), scale=.96 + .06 * np.sin(np.linspace(0, np.pi, k.sum())))
    for a, c in ((0., .062), (.938, 1.)): k = (ui >= a) & (ui <= c); irn.sweep(P[k], np.array(sec) * .74, up=(0, 1, 0))
    for s in (-1, 1):
        for y in (-.17, .17): irn.lathe([(0, .02), (.17, .02), (.18, .01), (.18, -.01), (.17, -.02), (0, -.02)], (s * S, y, z0 + .02), 32, R=np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]])); irn.boxes([(s * S, y, z0 - .16)], [(.34, .04, .34)], ch=.01)
        bra.cyl((s * S, -.24, z0 + .02), (s * S, .24, z0 + .02), .055, 24)
        for y in (-1, 1): bra.lathe([(0, .05), (.05, .045), (.078, .02), (.08, 0)], (s * S, y * .235, z0 + .02), 24, R=np.array([[1., 0, 0], [0, 0, y * 1.], [0, -1. * y, 0]]) @ np.diag([1., 1, 1]))
        for sg in (-1, 1): # saddle plates over the ridge, bolted through the shingles
            c = np.array([s * S, sg * .36 * math.cos(ANG), RZ + .10 - .36 * math.sin(ANG)]); R = rotx(-sg * ANG); irn.boxes([c], [(.74, .82, .022)], R, ch=.008); bp = [c + R @ np.array([i * .28, j * .30, .02]) for i in (-1, 0, 1) for j in (-1, 1)]; irn.boxes(bp, (.055, .055, .035), R @ rotz(.4), ch=.012)
        irn.boxes([(s * S, 0, RZ + .13)], [(.74, .30, .05)], ch=.012)
def below(b, und, rg): # what nobody sees until the house is lifted
    und.boxes([(0, s * (LY - .1), -.32) for s in (-1, 1)] + [(0, s * 1.25, -.36) for s in (-1, 1)], [(2 * LX, .2, .22)] * 2 + [(2 * LX - .3, .18, .28)] * 2, ch=.012, seed=41); und.boxes([(s * (LX - .1), 0, -.32) for s in (-1, 1)], [(.2, 2 * LY - .4, .22)] * 2, ch=.012); xs = np.arange(-LX + .42, LX - .2, .42); und.boxes([(x + rg.normal(0, .01), 0, -.17) for x in xs], (.05, 2 * LY - .4, .20), ch=.004, seed=42)
    C, S = [], []; y = -LY + .1
    while y < LY - .1:
        x = -LX + .05
        while x < LX - .05: e = min(LX - .05, x + rg.uniform(1.6, 3.4)); C.append(((x + e) / 2, y + .07, -.062 + rg.normal(0, .002))); S.append((e - x - .006, .136, .024)); x = e
        y += .142
    und.boxes(C, S, ch=.002, seed=43); br = [(x + .21, y0, -.17, s) for x in xs[:-1] for y0 in (-2.4, 0., 2.4) for s in (-1, 1)]; und.boxes([(x, y, z) for x, y, z, s in br], (.44, .035, .035), np.array([roty(s * .42) for *_, s in br]), ch=.002, seed=44)
    cop = b('copper', M.metal('copper', (.50, .22, .11), .38, .6)); irn, zin = b('iron', None), b('zinc', None); sec = lambda r, n=14: [(math.cos(a) * r, math.sin(a) * r) for a in np.linspace(0, 2 * np.pi, n + 1)[:-1]]
    def pipe(g, pts, r): # rounded corners
        P = np.array(pts, float); o = [P[0]]
        for i in range(1, len(P) - 1):
            a, c, d = P[i - 1], P[i], P[i + 1]; l = min(r * 3.2, np.linalg.norm(c - a) * .45, np.linalg.norm(d - c) * .45); p, q = c + (a - c) / np.linalg.norm(a - c) * l, c + (d - c) / np.linalg.norm(d - c) * l; o += [(1 - t) ** 2 * p + 2 * t * (1 - t) * c + t * t * q for t in np.linspace(0, 1, 7)]
        g.sweep(o + [P[-1]], sec(r), caps=False)
    pipe(irn, [(-3.9, .5, -.1), (-3.9, .5, -.56), (.8, .5, -.62), (.8, .5, -1.35)], .055); pipe(irn, [(2.6, -.8, -.1), (2.6, -.8, -.58), (.9, -.8, -.61), (.9, .42, -.62)], .04); pipe(cop, [(-3.4, 1.8, -.1), (-3.4, 1.8, -.50), (2.2, 1.8, -.50), (2.2, 2.6, -.50), (2.2, 2.6, -.1)], .011); pipe(cop, [(-3.3, 1.9, -.1), (-3.3, 1.9, -.52), (1.2, 1.9, -.52), (1.2, 1.9, -1.1)], .011); pipe(zin, [(3.9, -1.9, -.1), (3.9, -1.9, -.66), (-1.6, -1.9, -.66), (-1.6, -2.7, -.66), (-1.6, -2.7, -.1)], .125)
    for _ in range(26): # roots, wires, threads that tore
        x, y = rg.uniform(-LX + .2, LX - .2), rg.uniform(-LY + .2, LY - .2); l = rg.uniform(.15, .95); k = 12; w = np.cumsum(rg.normal(0, .03, (k, 2)), 0); p = [(x + w[i, 0], y + w[i, 1], -.34 - l * i / (k - 1)) for i in range(k)]; und.sweep(p, sec(rg.uniform(.004, .012), 6), scale=np.linspace(1, .25, k), caps=False)
def foundation(col=None, seed=5): # stays in the ground: a dry fieldstone ring and the dark hole inside it
    rg = np.random.default_rng(seed); s = Batch('stones', M.stone()); C, S, R = [], [], []
    for w, (o, u, n, L) in WALL.items():
        F = np.stack([u, n, UP], 1); z = -1.5
        while z < -.46:
            h = rg.uniform(.13, .24); h = min(h, -.43 - z); x = -L - .1
            while x < L + .1: l = rg.uniform(.22, .62); C.append(o + u * (x + l / 2) - n * (.12 + rg.normal(0, .012)) + UP * (z + h / 2)); S.append((l - .018, .34 + rg.uniform(0, .06), h - .014)); R.append(F @ rotz(rg.normal(0, .03)) @ rotx(rg.normal(0, .03))); x += l
            z += h
    s.boxes(C, S, np.array(R), ch=.035, seed=51); return s.done(col)
if __name__ == '__main__': pass
