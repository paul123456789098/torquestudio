# storm light: three houses on a ridge, the slope runs down to the lens. the only sun is a hole in the clouds and the page moves it
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, field, plants, props, tree, house, mats as M
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 700)); spp = int(A.get('spp', 10)); out = A.get('o', '/tmp/s5')
SUN = (-138., 13.); D = 64.; TX = .50; T0, T1 = .30, -1.0 # what the picture covers above and below the horizon, as tangents
s = stage.reset(None if A.get('gpu') else False); C = s.collection; g = np.random.default_rng(11); t0 = time.time(); XS = (-21.4, -1.8, 16.4)
def land(x, y): r = D + 1.6 * math.sin(x * .07 + 1.); d = r - y; z = -.235 * max(d - 5, 0) ** 1.03 if d > 0 else -.10 * max(-d - 7, 0) ** 1.2; return z + .30 * math.sin(x * .16 + y * .09) * min(1, abs(d) / 12) + .22 * math.sin(x * .33 - y * .21) * min(1, abs(d) / 12) + .5 * math.sin(x * .05 + .6)
path = lambda i, y: XS[i] + (D - 8 - y) * (.05, -.04, -.10)[i] + 1.1 * math.sin((D - y) * .11 + i * 2.)
n = 240; u = np.linspace(-1, 1, n); X, Y = np.meshgrid(u * 62, np.linspace(8, 128, n)); Z = np.array([land(a, b) for a, b in zip(X.ravel(), Y.ravel())]); i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); me = bpy.data.meshes.new('g'); me.from_pydata(np.stack([X.ravel(), Y.ravel(), Z], 1).tolist(), [], np.stack([i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j], 1).tolist()); me.materials.append(plants.soil('sl', (.055, .042, .026), (.20, .15, .095), .4)); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); C.objects.link(bpy.data.objects.new('g', me))
gr = plants.green('gr', (.030, .058, .016), (.090, .125, .036), .42, tip=((.36, .28, .11), .34), big=.05, amount=.8); T = [plants.blades('a%d' % i, 1., 1500, gr, 20 + i, h=.34, w=.0065, lean=.35, wind=.5, bend=1.1, var=.5, seg=3) for i in range(9)]; T1_ = [plants.blades('b%d' % i, 2., 420, gr, 40 + i, h=.36, w=.013, lean=.35, wind=.5, bend=1.1, var=.5, seg=2) for i in range(6)]; sh = [plants.blades('c%d' % i, 1., 1700, gr, 60 + i, h=.10, w=.007, lean=.6, bend=.7, var=.5) for i in range(5)]; hd = field.wheat('seed', (.42, .33, .14), (.50, .37, .17), trans=.5); T2 = [field.tile('s%d' % i, 1., 26, 1, hd, 80 + i, hgt=.62, lean=.15, wind=.5, var=.2) for i in range(6)]
tilt = lambda x, y, r: (math.atan(land(x, y + .5) - land(x, y - .5)), -math.atan(land(x + .5, y) - land(x - .5, y)), r)
near_house = lambda x, y: any(abs(x - (XS[k] + (2.6 if k == 2 else 0))) < (5., 6.6, 11.2)[k] and abs(y - (D + 1.2)) < 7.6 for k in range(3)); cnt = 0
for y in np.arange(14, 104, 1.):
    for x in np.arange(-y * TX * 1.12 - 4, y * TX * 1.12 + 4, 1.):
        q = min(abs(x + .5 - path(k, y + .5)) for k in range(3)) if y < D - 5 else 9; far = y > 44
        if far and (int(x) % 2 or int(y) % 2): continue
        if q < .75: continue
        nh = near_house(x, y); TT = sh if (nh or q < 1.6) else T1_ if far else T; o = bpy.data.objects.new('t', TT[g.integers(len(TT))]); o.location = (x + .5, y + .5, land(x + .5, y + .5) - .02); o.rotation_euler = tilt(x + .5, y + .5, g.normal(0, .3)); z = g.uniform(.7, 1.25); o.scale = (1.05, 1.05, z); C.objects.link(o); cnt += 1
        if not nh and q > 1.6 and g.random() < (.55 if y < 40 else .25): o = bpy.data.objects.new('s', T2[g.integers(6)]); o.location = (x + .5, y + .5, land(x + .5, y + .5)); o.rotation_euler = (0, 0, g.normal(0, .3)); C.objects.link(o)
def put(obs, x, y, yaw, grp):
    e = bpy.data.objects.new('e', None); C.objects.link(e); [setattr(o, 'parent', e) for o in obs.values()]; z = min(land(x + a, y + b) for a in (-4, 4) for b in (-4, 4)); e.location = (x, y, z + .95); e.rotation_euler = (0, 0, yaw); stage.group(grp, [o for k, o in obs.items() if o.type == 'LIGHT' or k == 'lamp']); f = house.foundation(); f.location = e.location; f.rotation_euler = e.rotation_euler; return e
house.cfg(**house.CABIN); put(house.build(grip=.66, under=False), XS[0], D + 1., .16, 'l0'); house.cfg(); put(house.build(grip=1.02, under=False), XS[1], D + 1., .02, 'l1'); house.cfg(**house.WING); put(house.build(porch=False, door=False, grip=0, under=False), XS[2] + 7.9, D + 1.7, -.10, 'l2'); house.cfg(); put(house.build(grip=1.28, under=False), XS[2], D + 1., -.10, 'l2')
b, l = tree.bark(), tree.leafmat('leafs', (.028, .058, .014), (.080, .115, .030)); o = bpy.data.objects.new('oak', tree.load('oak1', b, l)); o.location = (-31.5, D + 9, land(-31.5, D + 9)); o.scale = (1.15,) * 3; C.objects.link(o); bu = tree.load('bush1', b, l)
for x, y, sc in ((-15.4, D + 2, .55), (-10.8, D + 4, .7), (8.2, D + 3.2, .6), (10.6, D + 4.6, .8), (-27, D + 1, .6), (33, D + 2, .7)): o = bpy.data.objects.new('bush', bu); o.location = (x, y, land(x, y) - .1); o.rotation_euler = (0, 0, x); o.scale = (sc,) * 3; C.objects.link(o)
# rails along the ridge
from kit import Batch, rotz; fe = Batch('fence', M.timber('fencew', (.10, .08, .062), (.30, .25, .19), .85, .5))
for a, c in ((-34, -26.5), (-15.6, -7.6), (7.6, 13.4)):
    xs = np.arange(a, c, 2.4); [fe.boxes([(x, D - 3.2, land(x, D - 3.2) + .55)], [(.12, .12, 1.35)], rotz(.1 * x), ch=.012, seed=int(abs(x))) for x in xs]
    for x in xs[:-1]:
        for h in (.45, .95): p = np.array([[x, D - 3.28, land(x, D - 3.2) + h], [x + 2.4, D - 3.28, land(x + 2.4, D - 3.2) + h + g.normal(0, .03)]]); fe.sweep(p, [(-.012, -.065), (.012, -.065), (.012, .065), (-.012, .065)], smooth=False, rnd=g.random())
fe.done()
sun, d = stage.sky(SUN[1], SUN[0], .055, 5.2, (1., .70, .42), size=.6); stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'
cam = stage.camera((0, 0, 3.0), (0, 50, 3.0), 18 / TX); H = round(W * (T0 - T1) / (2 * TX)); cam.data.sensor_fit = 'HORIZONTAL'; cam.data.shift_y = (T0 + T1) / 2 / (2 * TX); stage.settings(W, H, spp, bounces=5, transparent=True); print('set', round(time.time() - t0, 1), cnt, (W, H), flush=True); stage.multi(out); stage.note(out, sun=SUN, tan=[T0, T1, TX], xs=XS, d=D)
