from dm import *
import json
def wheel():  # the pulley the washing line runs on: cast iron under old teal paint, bright where the rope rubs
    q = NT('iron'); p = q.obj(); s = q.sep(p); r = q.m('SQRT', q.add(q.mul(s[0], s[0]), q.mul(s[2], s[2]))); an = q.m('ARCTAN2', s[2], s[0]); gr = q.mul(q.mr(r, 121.6, 118.6, 0., 1., True), q.mr(r, 109., 112., 0., 1., True)); gr = q.mul(gr, q.mr(q.m('ABSOLUTE', s[1]), 4.6, 3.0, 0., 1., True))
    ed = q.edge(1.6); n1 = q.noise(p, .16, 5, .68); n2 = q.noise(p, .9, 3, .6); ch = q.mr(q.add(ed, q.add(q.mul(q.m('SUBTRACT', n1, .5), .62), q.mul(q.m('SUBTRACT', n2, .5), .2))), .19, .235, 0., 1., True); bare = q.m('MAXIMUM', q.mul(ch, .95), gr)
    cast = q.noise(p, 1.9, 4, .62); lay = q.noise(p, .045, 3, .55); pc = q.mix(q.mr(lay, .35, .7), (.0016, .050, .066), (.0030, .078, .098)); grime = q.mr(q.ao(9.), .35, .95, .45, 0.); pc = q.mix(grime, pc, (.004, .020, .022)); st = q.noise(q.comb(q.mul(r, 2.4), q.mul(an, .8), 0.), 1., 3, .7); mc = q.mix(st, (.42, .40, .38), (.66, .63, .60)); rust = q.mr(q.noise(p, .11, 4, .7), .54, .70, 0., .65); mc = q.mix(q.mul(rust, q.m('SUBTRACT', 1., gr)), mc, (.20, .085, .035))
    col = q.mix(bare, pc, mc); rough = q.mix(bare, q.comb(q.add(.30, q.mul(q.m('SUBTRACT', cast, .5), .22)), 0, 0), q.comb(q.add(.30, q.mul(st, .22)), 0, 0)); ro = q.sep(rough)[0]; iron = q.done(col, ro, bare, h=q.add(q.mul(cast, .42), q.mul(bare, -.55)), hd=.55, coat=.35, coat_r=.16)
    br = brass('wb', (.90, .61, .29), .22, 1.2, .5); parts = []
    pr = spline([(96.6, 0), (97.2, -4.4), (99.4, -6.6), (104, -7.6), (111, -7.7), (118, -7.6), (121.8, -7.0), (123.2, -5.6), (122.4, -4.0), (118.6, -2.9), (114.6, -1.9), (113.2, 0), (114.6, 1.9), (118.6, 2.9), (122.4, 4.0), (123.2, 5.6), (121.8, 7.0), (118, 7.6), (111, 7.7), (104, 7.6), (99.4, 6.6), (97.2, 4.4)], 132, True); o = lathe('rim', np.vstack([pr, pr[:1]]), 288, iron); o.data.flip_normals(); o.rotation_euler = (math.pi/2, 0, 0); parts.append(o)
    for y in (-7.4, 7.4): parts.append(tube('bead', [(math.cos(a)*106.5, y, math.sin(a)*106.5) for a in np.linspace(0, 2*np.pi, 240, endpoint=False)], 1.5, iron, 12, True))
    for i in range(5):
        a0 = i*2*np.pi/5+.3; t = np.linspace(0, 1, 60); R = 17+t*82; th = a0+.62*np.sin(t*np.pi*.5)**1.3-.18*t; pts = np.stack([R*np.cos(th), 0*t, R*np.sin(th)], -1); w = np.interp(t, [0, .10, .32, .62, .88, .96, 1.], [13.5, 10.2, 7.0, 5.9, 7.4, 10.2, 13.]); o = tube('sp', pts, w, iron, 22); o.scale = (1, .52, 1); parts.append(o)
        q0 = np.stack([R*np.cos(th), np.full(60, -0.0), R*np.sin(th)], -1)[8:-8]; rib = tube('rib', q0, np.interp(t[8:-8], [0, 1], [1.5, 1.1]), iron, 10); rib.location = (0, -float(np.interp(.5, [0, 1], [3.5, 3.1])), 0); parts.append(rib)
    hub = lathe('hub', [(0, -12), (11, -12), (12.4, -11.2), (12.8, -9.6)]+[(20.5, -9.2), (24.2, -8.0), (25.6, -5.6), (25.8, 0), (25.6, 5.6), (24.2, 8.0), (20.5, 9.2), (12.8, 9.6), (12.4, 11.2), (11, 12), (0, 12)], 120, iron); hub.rotation_euler = (math.pi/2, 0, 0); parts.append(hub)
    bush = lathe('bush', [(9.6, 0), (15.6, 0), (16.4, .7), (16.4, 2.4), (15.6, 3.1), (9.6, 3.1)], 100, br); bush.rotation_euler = (math.pi/2, 0, 0); bush.location = (0, -9.2, 0); parts.append(bush)
    CA = json.load(open(ROOT+'/cast.json')); word = 'DOMAIN MONEY'; ch = 7.2; r0 = 111.1; adv = [(CA[c]['w'] if c in CA else .55)*ch*1.16 for c in word]; tot = sum(adv)
    for side in (0, 1):
        a = math.pi/2+tot/2/114.5+side*math.pi
        for c, w in zip(word, adv):
            a -= w/2/114.5
            if c in CA:
                lp = [[((x-CA[c]['w']/2)*ch, (y-.5)*ch) for x, y in L] for L in CA[c]['l']]; g = slab('cl', lp, 1.9, .2, br, seg=3); g.rotation_euler = (0, -(a-math.pi/2), 0); g.location = (math.cos(a)*114.6, -8.05, math.sin(a)*114.6); parts.append(g)
            a -= w/2/114.5
        a = side*math.pi; d = lathe('dt', [(0, 1.0), (1.4, .8), (2.2, 0)], 20, br); d.rotation_euler = (math.pi/2, 0, 0); d.location = (math.cos(a)*114.6, -7.6, math.sin(a)*114.6); parts.append(d)
    hexo = [(math.cos(math.radians(60*i+12))*9.4, math.sin(math.radians(60*i+12))*9.4) for i in range(6)]; nut = slab('nut', [hexo], 6.4, .7, br, seg=4); nut.location = (0, -15.2, 0); parts.append(nut); dome = lathe('dome', [(0, 7.2)]+[(7.6*math.sin(a), 7.2*math.cos(a)) for a in np.linspace(.12, math.pi/2, 18)]+[(7.6, 0)], 72, br); dome.data.flip_normals(); dome.rotation_euler = (math.pi/2, 0, 0); dome.location = (0, -18.2, 0); parts.append(dome)
    for i in range(5):
        a = i*2*np.pi/5+.3+math.pi/5; c = lathe('riv', [(0, 2.2), (1.6, 2.0), (2.6, 1.1), (2.9, 0)], 24, br); c.rotation_euler = (math.pi/2, 0, 0); c.location = (math.cos(a)*20.8, -9.0, math.sin(a)*20.8); parts.append(c)
    o = join(parts, 'wheel'); weld(o, 1e-5); smooth(o, 40); return o, {}
if __name__ == '__main__':
    A = sys.argv; reset(); REG.clear(); o, ex = wheel()
    if 'look' in A: room(o, f'{OUT}/wheel.jpg', (760, 760), 40, tilt=4, turn=-22)
    else: unwrap(o, .003); bake(o, 'wheel', 2048 if MAC else 512); save(o, 'wheel', ex); room(o, f'{OUT}/wheel.jpg', (1000, 1000), 128, tilt=4, turn=-22)
