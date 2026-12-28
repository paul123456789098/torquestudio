from dm import *
def paper(name, col, img=None, lay=0., rough=.78, sc=1., ink=None):
    q = NT(name); p = q.obj(); f1 = q.noise(p, 1.6*sc, 5, .72); f2 = q.noise(q.scale(p, (.5*sc, 3.4*sc, 3.4*sc)), 1., 3, .7); cl = q.noise(p, .04*sc, 3, .6); c = q.mix(q.mr(f1, .3, .75, 0., .10), col, tuple(x*.80 for x in col)); c = q.mix(q.mr(cl, .4, .75, 0., .10), c, (col[0]*.86, col[1]*.78, col[2]*.62)); h = q.add(q.mul(f1, .6), q.mul(f2, .3))
    if lay: X = q.sep(p); w = q.m('SINE', q.mul(X[2], lay)); h = q.add(h, q.mul(w, .09))
    r = rough
    if img: t = q.img(img, q.uv('IMG'), True, 'CLIP'); c = q.mix(1., t, q.mix(.5, c, (1, 1, 1)), 'MULTIPLY'); lum = q.sep(t)[0]; r = q.m('SUBTRACT', rough, q.mul(q.m('SUBTRACT', 1., lum), .22))
    if ink: t = q.img(ink, q.uv('IMG'), False, 'EXTEND'); k = q.m('SUBTRACT', 1., q.sep(t)[0]); c = q.mix(k, c, (.003, .030, .042)); r = q.m('SUBTRACT', rough, q.mul(k, .25)); h = q.add(h, q.mul(k, -.5))
    return q.done(c, r, 0., h=h, hd=.12*sc**-.5, sheen=.05)
def imguv(o, fn):
    l = o.data.uv_layers.new(name='IMG'); n = len(o.data.loops); vi = np.empty(n, np.int32); o.data.loops.foreach_get('vertex_index', vi); co = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', co); l.data.foreach_set('uv', fn(co.reshape(-1, 3))[vi].astype(np.float32).ravel())
def steel(name, col=(.60, .59, .57), r=.24): return brass(name, col, r, 1.1, .3)
def taxes():
    W, Hh, N = 130., 168.2, 9; nu, nv = 40, 52; pf = paper('form', (.93, .91, .86), TX+'form.png'); pb = paper('blank', (.90, .87, .80)); rng = np.random.default_rng(5); objs = []; acc = np.zeros((nu, nv)); u = np.linspace(-.5, .5, nu); s = np.linspace(0, 1, nv); U, S = np.meshgrid(u, s, indexing='ij')
    for i in range(N): # back to front; every sheet rides on the one behind it
        gap = .20+rng.uniform(.25, .9)*S**1.7*(1+.5*np.sin(U*3+i)); 
        if i == N-1: gap = .22+1.0*S**1.6+46*np.clip((U+.5)*.62+S*.86-1.02, 0, 1)**1.6
        if i == N-2: gap = .22+1.5*S**1.8+4*np.clip((U+.5)*.62+S*.86-1.0, 0, 1)**1.6
        acc = acc+gap; bow = 5.5*S**1.5*np.cos(U*2.3)-2.6*S*(1-S); rot = rng.normal(0, .011) if i < N-1 else 0.004; X = U*W; Z = -S*Hh; Xr = X*math.cos(rot)-Z*math.sin(rot)+rng.normal(0, .5); Zr = X*math.sin(rot)+Z*math.cos(rot)+rng.normal(0, .4)*(i < N-1); v = np.stack([Xr, -(acc+bow), Zr], -1).reshape(-1, 3); f = grid(nu, nv); f = [q[::-1] for q in f]
        uv = np.stack([U+.5, 1-S], -1).reshape(-1, 2); o = mesh('s%d' % i, v, f, uv, pf if i == N-1 else pb); lay = o.data.uv_layers.new(name='IMG'); n = len(o.data.loops); vi = np.empty(n, np.int32); o.data.loops.foreach_get('vertex_index', vi); lay.data.foreach_set('uv', uv[vi].astype(np.float32).ravel()); objs.append(o)
    top = objs.pop(); l = top.data.uv_layers['UV']; n = len(top.data.loops); a = np.empty(n*2, np.float32); l.data.foreach_get('uv', a); a = a.reshape(-1, 2)*[.7727, 1]; l.data.foreach_set('uv', a.astype(np.float32).ravel())
    k = NT('enam'); p = k.obj(); e = k.mr(k.add(k.edge(.9), k.mul(k.m('SUBTRACT', k.noise(p, .3, 4, .7), .5), .3)), .24, .30, 0., 1., True); sc_ = scratch(k, p, 1.2, .5); en = k.done(k.mix(e, (.010, .012, .013), (.42, .41, .39)), k.add(k.add(.24, k.mul(sc_, .2)), k.mul(smudge(k, p, .08), .12)), k.mul(e, .9), h=k.mul(k.noise(p, .8, 3, .6), .25), hd=.2, coat=.5, coat_r=.1)
    ym = -2.6; th = .85; hz = 21.; prof = [(-2.0, 0), (-2.5, 1.0), (-10.2, hz-1.5), (-10.2, hz), (-9.2, hz+1), (9.2, hz+1), (10.2, hz), (10.2, hz-1.5), (2.5, 1.0), (2.0, 0)]; inn = [(1.3, .2), (1.7, 1.5), (9.1, hz-1.6), (9.1, hz-.4), (8.6, hz), (-8.6, hz), (-9.1, hz-.4), (-9.1, hz-1.6), (-1.7, 1.5), (-1.3, .2)]
    clip = slab('clip', [(prof+inn)[::-1]], 48, .28, en, seg=3); clip.rotation_euler = (0, 0, math.pi/2); clip.location = (0, ym, -13.6); parts = [clip]
    for sy in (-1, 1): parts.append(tube('roll', [(x, ym+sy*2.6, -13.2) for x in np.linspace(-24, 24, 30)], 1.35, en, 14))
    st = steel('wire')
    for sy in (-1, 1):
        w = spline([(-13.5, 0, 0), (-10.5, 0, 0), (-8.2, 0, 2.4), (-8.0, 0, 8), (-10.6, 0, 18), (-10.4, 0, 27), (-5.6, 0, 33.6), (0, 0, 35), (5.6, 0, 33.6), (10.4, 0, 27), (10.6, 0, 18), (8.0, 0, 8), (8.2, 0, 2.4), (10.5, 0, 0), (13.5, 0, 0)], 130); t = tube('w', w, 1.15, st, 14); t.rotation_euler = (sy*-.27, 0, 0); t.location = (0, ym+sy*2.7, -11.8); parts.append(t)
    fl = NT('flag'); flag = mesh('flag', [(x, -(5.4+1.2*(x-52)/30), z) for x in np.linspace(52, 82, 8) for z in (-118.5, -109.5)], [q[::-1] for q in grid(8, 2)], np.stack([np.repeat(np.linspace(0, 1, 8), 2), np.tile([0, 1], 8)], 1), fl.done((.92, .16, .012), .38, coat=.2)); parts.append(flag); 
    for x in parts+[flag]:
        if 'IMG' not in x.data.uv_layers: x.data.uv_layers.new(name='IMG')
    rest = join(objs+parts, 'rest'); keep = np.empty(len(rest.data.loops)*2, np.float32); unwrap(rest, .008); rest.data.uv_layers.new(name='IMG'); l = rest.data.uv_layers['UV']; l.data.foreach_get('uv', keep); keep = keep.reshape(-1, 2)*[.215, 1]+[.783, 0]; l.data.foreach_set('uv', keep.astype(np.float32).ravel()); o = join([rest, top], 'taxes'); o.data.uv_layers.active = o.data.uv_layers['UV']; o.data.transform(Matrix.Translation((0, 4, 74))); return o, dict(top=74+20.5)
def will():
    W, Hh = 156., 107.; pa = paper('laid', (.80, .70, .52), None, 7.5, .82, 1., TX+'will.png'); nu, nv = 60, 42; u = np.linspace(-1, 1, nu); w = np.linspace(-1, 1, nv); U, V = np.meshgrid(u, w, indexing='ij'); puff = 1.1+2.4*(1-U**6)*(1-V**6)+.35*np.sin(U*4+1)*np.cos(V*3); co = .985+.0; X = U*W/2; Z = V*Hh/2; parts = []
    for sy in (-1, 1):
        o = mesh('b%d' % sy, np.stack([X, sy*puff, Z], -1).reshape(-1, 3), [q if sy > 0 else q[::-1] for q in grid(nu, nv)], np.stack([(U+1)/2, (V+1)/2], -1).reshape(-1, 2), pa); parts.append(o)
    ed = []; # closed side wall
    ring = [(i, 0) for i in range(nu)]+[(nu-1, j) for j in range(1, nv)]+[(i, nv-1) for i in range(nu-2, -1, -1)]+[(0, j) for j in range(nv-2, 0, -1)]; vv = []; 
    for i, j in ring: vv += [(X[i, j], -puff[i, j], Z[i, j]), (X[i, j], puff[i, j], Z[i, j])]
    n = len(ring); parts.append(mesh('side', vv, [(2*i, 2*((i+1) % n), 2*((i+1) % n)+1, 2*i+1) for i in range(n)], None, pa, smooth=False))
    def flapmesh(poly, th, lift, name):
        o = slab(name, [poly], th, .16, pa, seg=2); m = o.modifiers.new('s', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = 0; bpy.context.view_layer.objects.active = o; only(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); [bpy.ops.mesh.subdivide(number_cuts=1) for _ in range(3)]; bpy.ops.object.mode_set(mode='OBJECT'); o.modifiers.clear(); c = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); a = c[:, 0]/(W/2); b = c[:, 2]/(Hh/2); pf = 1.1+2.4*(1-np.clip(np.abs(a), 0, 1)**6)*(1-np.clip(np.abs(b), 0, 1)**6)+.35*np.sin(a*4+1)*np.cos(b*3); c[:, 1] -= pf+lift(a, b); o.data.vertices.foreach_set('co', c.ravel()); o.data.update(); return o
    w2, h2 = W/2, Hh/2; bot = [(-w2+1, -h2), (-9, 5), (-4, 8.4), (4, 8.4), (9, 5), (w2-1, -h2)]; parts.append(flapmesh(bot, .5, lambda a, b: .30, 'fb')); tp = [(-w2, h2), (w2, h2), (12, -9), (6, -13.6), (-6, -13.6), (-12, -9)]; parts.append(flapmesh(tp, .6, lambda a, b: .95+.9*np.clip(.55-b, 0, 1), 'ft'))
    for x in parts:
        if 'IMG' not in x.data.uv_layers: imguv(x, lambda c: np.where((c[:, 1:2] < 0), np.stack([c[:, 0]/W+.5, c[:, 2]/Hh+.5], 1), np.full((len(c), 2), -.5)))
    # wax: poured, pressed, a little overflowed
    nr, na = 70, 220; r = np.linspace(0, 1, nr); a = np.linspace(0, 2*np.pi, na+1); Rr, A = np.meshgrid(r, a, indexing='ij'); edge = 18.6*(1+.055*np.sin(A*3+.7)+.035*np.sin(A*5+2)+.022*np.sin(A*9)+.05*np.exp(-((np.mod(A-.9, 2*np.pi)-.2)/.35)**2)); rad = Rr*edge; img = bpy.data.images.load(TX+'mark.png'); iw = img.size[0]; px = np.array(img.pixels[:], np.float32).reshape(iw, iw, 4)[:, :, 0]; x = rad*np.cos(A); z = rad*np.sin(A); ix = np.clip((x/26+.5)*iw, 0, iw-1).astype(int); iz = np.clip((z/26+.5)*iw, 0, iw-1).astype(int); mk = px[iz, ix]; t = rad/13.4; rim = np.exp(-((rad-edge*.86)/2.7)**2); h = np.where(rad < 13.4, 3.0+mk*1.0, 3.0+2.1*np.clip((rad-13.4)/1.1, 0, 1))*np.clip((edge-rad)/2.9, 0, 1)**.42; vtx = np.stack([x, -(5.35+h), z-9.5], -1).reshape(-1, 3)
    wq = NT('wax'); p = wq.obj(); sw = wq.noise(p, .11, 5, .7, 1.6); c = wq.mix(wq.mr(sw, .38, .68, 0., .55), (.86, .105, .010), (.50, .042, .004)); wax = wq.done(c, wq.add(.24, wq.mul(wq.noise(p, .25, 3, .6), .18)), 0., h=wq.add(wq.mul(wq.noise(p, .35, 3, .55), .7), wq.mul(wq.noise(p, 1.5, 2, .6), .12)), hd=.4, coat=.35, coat_r=.12); s = mesh('wax', vtx, grid(nr, na+1), np.stack([Rr*np.cos(A)*.5+.5, Rr*np.sin(A)*.5+.5], -1).reshape(-1, 2), wax); parts.append(s)
    tw = NT('twine'); p = tw.uv(); X_ = tw.sep(p); c = tw.mix(tw.mr(tw.noise(tw.obj(), 1.4, 3, .7), .35, .7, 0., .5), (.72, .60, .42), (.42, .31, .18)); twm = tw.done(c, .85, 0., h=tw.noise(tw.scale(tw.obj(), 3.), 1., 3, .7), hd=.25, sheen=.3)
    def ply(path, nm): # two strands laid round each other
        P = np.asarray(path); n = len(P); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; u_ = np.cross(t, [.31, .22, .93]); u_ /= np.linalg.norm(u_, axis=1)[:, None]; v_ = np.cross(t, u_); return [tube(nm+str(k), P+(np.cos(L*1.25+k*math.pi)[:, None]*u_+np.sin(L*1.25+k*math.pi)[:, None]*v_)*.62, .74, twm, 8) for k in (0, 1)]
    yf = lambda x, z: -(1.1+2.4*(1-abs(x/w2)**6)*(1-abs(min(1, abs(z/h2)))**6)+.35*math.sin(x/w2*4+1)*math.cos(z/h2*3)+2.6); loop = [(1.2, yf(1.2, z), z) for z in np.linspace(h2-.5, -h2+.5, 40)]+[(1.2, y, -h2-1.6) for y in np.linspace(-1.6, 1.6, 6)]+[(1.2, -yf(1.2, z)-1.6, z) for z in np.linspace(-h2+.5, h2-.5, 40)]+[(1.0, 1.6, h2+1.6)]; parts += ply(spline(loop[::2]+[(.6, .6, h2+4)], 420), 'tv'); lp = [(0, -.6, h2+2), (-1.4, -.6, h2+8), (-3.4, 0, h2+15), (-2.2, 0, h2+21), (.8, 0, h2+22.6), (3.6, 0, h2+20), (3.4, 0, h2+14), (1.4, .4, h2+7), (.4, .4, h2+2)]; parts += ply(spline(lp, 160), 'tl'); kn = [(math.cos(t_)*2.3, math.sin(t_*2)*1.6-.2, h2+3.4+math.sin(t_)*1.9) for t_ in np.linspace(0, 2*np.pi, 60)]; parts += ply(kn, 'tk')
    for x in parts:
        if 'IMG' not in x.data.uv_layers: x.data.uv_layers.new(name='IMG')
    o = join(parts, 'will'); o.data.uv_layers.active = o.data.uv_layers['UV']; return o, dict(top=h2+22.4)
def finish_uv(o, m=.004): # new atlas for baking, artwork map kept for the shaders
    l = o.data.uv_layers; l.active = l['UV']; only(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=m); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=m, rotate=True); bpy.ops.object.mode_set(mode='OBJECT'); l['UV'].active_render = True
ALL = dict(taxes=(taxes, 2048, 0), will=(will, 2048, 1))
if __name__ == '__main__':
    A = sys.argv; look = 'look' in A
    for n in (os.environ.get('DM_ONLY', '').split(',') if os.environ.get('DM_ONLY') else ALL):
        reset(); REG.clear(); o, ex = ALL[n][0]()
        if look: room(o, f'{OUT}/{n}.jpg', (560, 560), 28, tilt=5, turn=-20)
        else:
            if ALL[n][2]: finish_uv(o)
            o.data.uv_layers['UV'].active_render = True; bake(o, n, ALL[n][1] if MAC else 256); save(o, n, ex); room(o, f'{OUT}/{n}.jpg', (900, 900), 96, tilt=5, turn=-20)
