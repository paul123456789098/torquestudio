# sixteen mailboxes on a country road, a long lens beside them
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import Batch, rotz, rotx, roty, material, image, Nt
import mats as M
def row_top(P, gh): # as small as they are from the air
    b, p, f = Batch('mbx', M.metal('mbox', (.46, .47, .47), .4, .5)), Batch('mpost', M.timber('mpost', (.09, .065, .045), (.26, .19, .13), .8)), Batch('mflag', M.paint('mflag', '#f0560a', .4, 0, .1)); t = np.linspace(0, np.pi, 11); sec = [(-.085, 0)] + [(-.085 * math.cos(a), .11 + .085 * math.sin(a)) for a in t] + [(.085, 0)]
    for i, (x, y) in enumerate(P): z = gh(x, -y); p.boxes([(x, y, z + .5), (x, y - .05, z + 1.02)], [(.09, .09, 1.1), (.14, .5, .035)], ch=.004); b.sweep([(x, y + .24, z + 1.04), (x, y - .26, z + 1.04)], sec, smooth=False); f.boxes([(x + .10, y - .02, z + 1.2)], [(.008, .03, .20)], ch=.001)
    return [q.done() for q in (b, p, f)]
COL = ['#efe9dc', '#0b4350', '#8fa9a4', '#f0560a', '#efe9dc', '#b9b8b2', '#0b4350', '#efe9dc', '#d8b27a', '#0b4350', '#f0560a', '#efe9dc', '#8fa9a4', '#0b4350', '#efe9dc', '#f0560a']; INK = {'#efe9dc': '#0a3440', '#d8b27a': '#0a3440', '#8fa9a4': '#0a3440', '#b9b8b2': '#0a3440'}
STEP = .74
def box(i, x, z, yaw, tilt, C): # door to the left, the painted side to the lens
    import bpy; g = np.random.default_rng(40 + i); L, w, h = .50, .082, .125; bare = COL[i] in ('#b9b8b2', '#aeb3b0', '#c9c6bd'); mt = M.metal('gal%d' % i, (.52, .53, .52), .38, .7) if bare else M.paint('mb%d' % i, COL[i], .40, .035 + .03 * (i % 3), .50, under=(.36, .36, .35), coat=.35, brush=.05, hue=0.); b = Batch('b%d' % i, mt); f = Batch('f%d' % i, M.metal('hw', (.40, .40, .39), .4, .6)); R = rotz(yaw) @ roty(tilt); o = np.array([x, 0, z]); t = np.linspace(0, np.pi, 25); arch = [(-w * math.cos(a), h + w * math.sin(a)) for a in t]; sec = [(-w, 0)] + arch + [(w, 0)]; T = lambda P: np.asarray(P, float) @ R.T + o
    k = 26; xs = np.linspace(-L / 2, L / 2, k); V = []; n1, n2 = g.uniform(0, 6, 2)
    for q in xs: V += [(q, sy * (1 + .008 * math.sin(q * 19 + n1) + .006 * math.sin(sz * 40 + n2)), sz * (1 + .006 * math.sin(q * 13 + n2))) for sy, sz in sec]
    m = len(sec); F = [(a * m + j, a * m + j + 1, (a + 1) * m + j + 1, (a + 1) * m + j) for a in range(k - 1) for j in range(m - 1)] + [(a * m + m - 1, a * m, (a + 1) * m, (a + 1) * m + m - 1) for a in range(k - 1)]; d = np.r_[0, np.cumsum([math.dist(sec[j], sec[j + 1]) for j in range(m - 1)])]; U = [(xs[q // m], d[q % m]) for fc in F for q in fc]; b.raw(T(V), F, U, .37)
    for q, sc in ((-L / 2 + .010, 1.035), (L / 2 - .012, 1.025), (L / 2 - .10, 1.015), (-L / 2 + .085, 1.015)): b.sweep(T([(q, sy * sc, sz * sc) for sy, sz in sec]), [(-.006, -.004), (.006, -.004), (.006, .004), (-.006, .004)], up=R @ np.array([1., 0, 0]), smooth=False, rnd=.37) # rolled ribs
    for sg, q in ((-1, -L / 2 - .006), (1, L / 2 - .004)): c = np.array([[q, 0, h * .55]]); V = np.r_[[(q + sg * .010 * (1 - (abs(sy) / w) ** 2), sy * 1.02, sz) for sy, sz in sec], c + [[sg * .014, 0, 0]]]; b.raw(T(V), [(j, (j + 1) % m, m) if sg > 0 else ((j + 1) % m, j, m) for j in range(m)], None, .37)
    f.boxes([T([-L / 2 - .022, 0, h + w * .66])], [(.022, .028, .05)], R, ch=.003); f.boxes([T([-L / 2 + .02, -w * 1.04, h * .72])], [(.05, .006, .022)], R, ch=.001) # latch
    f.cyl(T([.185, -w * .98, .100]), T([.185, -w * 1.16, .100]), .010, 14) # hinge of the flag
    im = image(os.path.join(M.T, 'labels', '%02d.png' % i)); m_, t_, p = material('lab%d' % i); a = t_.img(im, t_.uv()); n = t_.sep(M.tx(t_, 'chips', t_.uv(1.7, .8, .13 * i, .2))); al = t_.math('MULTIPLY', a, t_.math('SUBTRACT', 1., t_.math('MULTIPLY', t_.rng(n[0], .935, .955), .85))); from kit import col; p.inputs['Base Color'].default_value = col(INK.get(COL[i], '#fbf6ea')); p.inputs['Roughness'].default_value = .5; p.inputs['Coat Weight'].default_value = .2; t_.put(p.inputs['Alpha'], al); lb = Batch('l%d' % i, m_); lw, lh = .312, .104; cx, cz = -.008, .070; lb.raw(T([(cx - lw / 2, -w * 1.013, cz - lh / 2), (cx + lw / 2, -w * 1.013, cz - lh / 2), (cx + lw / 2, -w * 1.013, cz + lh / 2), (cx - lw / 2, -w * 1.013, cz + lh / 2)]), [(0, 1, 2, 3)], [(0, 0), (1, 0), (1, 1), (0, 1)]); [q.done(C) for q in (b, f, lb)]; return [float(q) for q in T([.185, -w * 1.14, .100])]
if __name__ == '__main__' or 'ARGS' in globals():
    import bpy, stage, field, plants, tree, props
    A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 800)); spp = int(A.get('spp', 16)); what = A.get('what', 'row'); out = A.get('o', '/tmp/s3' + what); k = float(A.get('k', 0)); SUN = (-62., 17.); s = stage.reset(None if A.get('gpu') else False); C = s.collection; g = np.random.default_rng(5); t0 = time.time(); X0 = -STEP * 7.5; HG = []; TX = .50
    zs = [1.10 + .055 * math.sin(i * 2.1) + .03 * math.sin(i * 5.3) for i in range(16)]
    if what == 'row':
        wd = Batch('post', M.timber('postw', (.075, .055, .040), (.27, .215, .160), .85, .45)); gg = np.random.default_rng(9)
        for i in range(16): HG.append(box(i, X0 + i * STEP, zs[i], gg.normal(0, .035), gg.normal(0, .022), C)); x = X0 + i * STEP; wd.boxes([(x, .0, zs[i] - .020)], [(.44, .17, .032)], roty(gg.normal(0, .01)), ch=.004, seed=i); wd.boxes([(x + .03, .02, zs[i] / 2 - .25)], [(.092, .092, zs[i] + .42)], rotz(gg.normal(0, .08)) @ roty(gg.normal(0, .02)), ch=.008, seed=i + 40); wd.boxes([(x - .10, .02, zs[i] - .15)], [(.30, .045, .05)], roty(-.78), ch=.004, seed=i + 80)
        wd.done()
        for o in bpy.data.objects:
            if o.type == 'MESH': o.pass_index = 2
        wl = plants.green('verge', (.040, .062, .018), (.115, .135, .042), .45, tip=((.42, .32, .14), .40), big=.05, amount=.5); T = [plants.blades('v%d' % i, .5, 1500, wl, 20 + i, h=.42, w=.0060, lean=.30, bend=1.0, var=.45, seg=4) for i in range(8)]; sd = field.wheat('seed2', (.46, .35, .15), (.52, .39, .18), trans=.5); T2 = [field.tile('q%d' % i, .5, 60, 0, sd, 80 + i, hgt=.70, lean=.14, var=.22) for i in range(6)]
        for x in np.arange(-9, 9, .5):
            for y in np.arange(-.75, 1.6, .5): o = bpy.data.objects.new('v', T[g.integers(8)]); o.location = (x + .25, y + .25, 0); o.rotation_euler = (0, 0, g.uniform(0, 6.28)); z = g.uniform(.6, 1.35) * (.75 if y < -.3 else 1.); o.scale = (1, 1, z); C.objects.link(o); o = bpy.data.objects.new('q', T2[g.integers(6)]); o.location = (x + .25, y + .25, 0); o.hide_render = g.random() > .75; C.objects.link(o)
        me = bpy.data.meshes.new('g'); me.from_pydata([(-14, -1.2, 0), (14, -1.2, 0), (14, 6, 0), (-14, 6, 0)], [], [(0, 1, 2, 3)]); me.materials.append(plants.soil('vs', (.06, .045, .03), (.17, .125, .08))); C.objects.link(bpy.data.objects.new('g', me)); cam = stage.camera((k, -2.62, 1.36), (k, 0, 1.36), 18 / TX, fstop=None); Hh = round(W * .547)
    if what == 'rib': # the verge on its own, one period of it, seen straight: a ribbon in front of the posts, one behind them, one further back
        PER, NC = STEP * 6, 9; ce = PER / NC; wl = plants.green('verge', (.040, .062, .018), (.115, .135, .042), .45, tip=((.42, .32, .14), .40), big=.05, amount=.5); T = [plants.blades('v%d' % i, ce, 1500, wl, 20 + i, h=.42, w=.0060, lean=.30, bend=1.0, var=.45, seg=4) for i in range(8)]; sd = field.wheat('seed2', (.46, .35, .15), (.52, .39, .18), trans=.5); T2 = [field.tile('q%d' % i, ce, 60, 0, sd, 80 + i, hgt=.70, lean=.14, var=.22) for i in range(8)]; RB = {}
        def put(me, x, y, z, rot, r):
            for q in (-1, 0, 1):
                X = x + q * PER
                if -2.6 < X < PER + 2.6: o = bpy.data.objects.new('v', me); o.location = (X, y, 0); o.rotation_euler = (0, 0, rot); o.scale = (1, 1, z); C.objects.link(o); RB.setdefault(r, []).append(o)
        for r, ys, dn in (('front', (-.24,), .36), ('mid', (.30, .30 + ce), .9), ('far', (.30 + 2 * ce, .30 + 3 * ce, .30 + 4 * ce), .8)):
            for y in ys:
                for i in range(NC):
                    x = (i + .5) * ce; v = T[g.integers(8)]; q = T2[g.integers(8)]; z = g.uniform(.6, 1.35); rt = g.uniform(0, 6.28); put(v, x, y, z * (.75 if r == 'front' else 1), rt, 'under' if r == 'front' else r)
                    if g.random() < dn: put(q, x, y, z ** .6 * (.86 if r == 'front' else 1.), rt + 1.3, r)
        wd = Batch('post', M.flat('wd', (.2, .16, .12))); [wd.boxes([(i * STEP + STEP / 2, 0, zs[(i % 6) + 5] / 2 - .25)], [(.092, .092, zs[(i % 6) + 5] + .42)], ch=0) or wd.boxes([(i * STEP + STEP / 2, 0, zs[(i % 6) + 5] + .09)], [(.50, .16, .19)], ch=0) for i in range(-4, 11)]; wo = wd.done()
        me = bpy.data.meshes.new('g'); me.from_pydata([(-14, -3, 0), (18, -3, 0), (18, 6, 0), (-14, 6, 0)], [], [(0, 1, 2, 3)]); me.materials.append(plants.soil('vs', (.06, .045, .03), (.17, .125, .08))); go = bpy.data.objects.new('g', me); C.objects.link(go); go.visible_camera = False
        for o in bpy.data.objects:
            if o.name.startswith('post'): o.visible_camera = False
        sun, d = stage.sky(SUN[1], SUN[0], .16, 4.6, (1., .74, .48), size=.6); stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'; l = bpy.data.lights.new('fill', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = 60, 4; l.energy = 160 * 60 / 14; l.color = (1., .93, .84); o = bpy.data.objects.new('fill', l); o.location = (PER / 2, -9, 4.2); o.rotation_euler = (math.radians(66), 0, 0); C.objects.link(o); stage.group('sky', [o])
        for r, z0, z1, px in (('front', .62, 1.14, 760), ('mid', .40, 1.14, 757), ('far', .34, 1.16, 568)):
            if A.get('part') and r not in A['part'].split(','): continue
            for q, os_ in RB.items():
                for o in os_: o.visible_camera = q == r
            Wp = round(PER * px * W / 2400); cam = stage.camera((PER / 2, -6, (z0 + z1) / 2), (PER / 2, 0, (z0 + z1) / 2)); cam.data.type = 'ORTHO'; cam.data.ortho_scale = PER; Hh = round((z1 - z0) / PER * Wp); stage.settings(Wp, Hh, spp, bounces=5, transparent=True); stage.multi(out + r, z=False); stage.note(out + r, per=PER, z0=(z0 + z1) / 2 - Hh / Wp * PER / 2, z1=(z0 + z1) / 2 + Hh / Wp * PER / 2)
        print('ribbons done', round(time.time() - t0, 1), flush=True); sys.exit()
    if what == 'back': # everything behind them, thrown out of focus by the long lens
        al = plants.green('alf', (.012, .046, .020), (.040, .112, .040), .35, tip=((.13, .20, .06), .06), big=.017, amount=.8); T = [plants.rows('rw%d' % i, .75, al, 60 + i) for i in range(10)]
        for x in np.arange(-64, 64, .75):
            for y in np.arange(2.2, 46, .75):
                if abs(x) < y * .95 + 8: o = bpy.data.objects.new('rw', T[g.integers(10)]); o.location = (x + y * .28, y, 0); o.rotation_euler = (0, 0, -.273); o.scale = (1, 1.05, g.uniform(.8, 1.15)); C.objects.link(o)
        me = bpy.data.meshes.new('g'); me.from_pydata([(-400, 1.4, -.01), (400, 1.4, -.01), (400, 700, 5), (-400, 700, 5)], [], [(0, 1, 2, 3)]); me.materials.append(M.flat('grd', (.052, .060, .028))); C.objects.link(bpy.data.objects.new('g', me)); b_, l_ = tree.bark(), tree.leafmat(); TT = [tree.load(n, b_, l_) for n in ('oak2', 'elm1', 'elm2', 'bush1', 'poplar', 'oak1')]
        for i in range(120): x = g.uniform(-170, 170); y = g.uniform(85, 130); o = bpy.data.objects.new('w', TT[g.choice(5, p=(.3, .25, .25, .12, .08))]); o.location = (x, y, 0); o.rotation_euler = (0, 0, g.uniform(0, 6.3)); o.scale = (g.uniform(.7, 1.3),) * 3; C.objects.link(o)
        o = bpy.data.objects.new('w', TT[5]); o.location = (13.5, 30, 0); C.objects.link(o); o = bpy.data.objects.new('w', TT[1]); o.location = (-26, 44, 0); C.objects.link(o); m = M.flat('far', (.055, .068, .040))
        for r, h in ((500, 20), (1100, 60), (2400, 150)): a = np.radians(np.linspace(-60, 60, 400)); y = sum(math.pow(q, -1.1) * np.sin(a * q * 4. + g.uniform(0, 6.3)) for q in range(1, 9)); y = h * (.55 + .3 * y); V = [(math.sin(t) * r, math.cos(t) * r, -30) for t in a] + [(math.sin(t) * r, math.cos(t) * r, z) for t, z in zip(a, y)]; me = bpy.data.meshes.new('h'); me.from_pydata(V, [], [(i, i + 1, 401 + i, 400 + i) for i in range(399)]); me.materials.append(m); C.objects.link(bpy.data.objects.new('h', me))
        TX = .95; cam = stage.camera((0, -2.62, 1.36), (0, 0, 1.36), 18 / TX, fstop=1.0 * .5, focus=2.62); Hh = round(W * .36); cam.data.shift_y = 0.
    if what == 'flag':
        f = Batch('fl', M.paint('flagp', '#f0560a', .36, .03, .25, under=(.4, .4, .4), coat=.4, brush=.03, hue=0.)); f.boxes([(0, 0, .080)], [(.015, .0024, .190)], ch=.0007); f.boxes([(.0365, .0012, .1555)], [(.060, .0016, .050)], rotz(-.10), ch=.0006); f.boxes([(.0365, -.0012, .1785), (.0365, -.0012, .1325)], [(.059, .0020, .0022)], rotz(-.10), ch=.0006); f.boxes([(.066, -.0040, .1555)], [(.0022, .0020, .048)], rotz(-.10), ch=.0006); f.lathe([(0, .004), (.012, .003), (.014, 0)], (0, -.0015, 0), 16, R=np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]])); f.done(C); cam = stage.camera((0, -3, .09), (0, 0, .09), 18 / .05); Hh = W
    sun, d = stage.sky(SUN[1], SUN[0], .16, 4.6, (1., .74, .48), size=.6); stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'
    if what == 'row': l = bpy.data.lights.new('fill', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = 14, 4; l.energy = 160; l.color = (1., .93, .84); o = bpy.data.objects.new('fill', l); o.location = (k * .5 + 2, -9, 4.2); o.rotation_euler = (math.radians(66), 0, math.radians(8)); C.objects.link(o); o.visible_glossy = True; stage.group('sky', [o])
    stage.settings(W, Hh, spp, bounces=5, transparent=True); print('set', round(time.time() - t0, 1), flush=True); stage.multi(out); stage.note(out, sun=SUN, k=k, step=STEP, x0=X0, zs=zs, hinge=HG, tx=TX)
