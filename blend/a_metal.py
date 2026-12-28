from dm import *
LG = json.load(open(ROOT+'/logo.json'))
def handle():  # a turned grip: whoever holds it holds everything below
    la = paint('lac', (.90, .118, .010), .22, .55, chip=1., under=(.62, .43, .22)); br = brass('hb', rough=.2, sc=.7); L = 74; x = np.linspace(-L, L, 160); r = 10.6+2.6*np.cos(x/L*np.pi*.5)**1.4-1.1*np.exp(-((np.abs(x)-60)/5.)**2)
    pr = [(0, -L)]+[(r[0]-1.6, -L), (r[0]-.4, -L+.5)]+[(a, b) for a, b in zip(r, x) if abs(b) < L-1.4]+[(r[-1]-.4, L-.5), (r[-1]-1.6, L), (0, L)]; g = lathe('g', pr, 128, la); g.rotation_euler = (0, math.pi/2, 0); parts = [g]
    for s in (1, -1):
        c = lathe('cap', [(0, 0), (11.2, 0), (11.9, .7), (11.9, 7.4), (11.2, 8.2), (8.6, 9.6), (4.2, 10.8), (0, 11)], 96, br); c.rotation_euler = (0, s*math.pi/2, 0); c.location = (s*(L-1), 0, 0); parts.append(c)
        parts.append(tube('ey', [(math.cos(a)*4.9, 0, math.sin(a)*4.9) for a in np.linspace(0, 2*np.pi, 48, endpoint=False)], 1.6, br, 16, True)); parts[-1].location = (s*(L+3.4), 0, -14.8)
    k = .30; mk = [slab('m%d' % i, [[(a*k, b*k) for a, b in LG[n]]], 1.5, .3, br, seg=3) for i, n in enumerate('DT')]
    for m in mk: m.location = (0, -13.1, 0)
    o = join(parts+mk, 'handle'); return o, dict(top=0, ex=77.4, ey=-19.6)
def slider():
    k = .62; sc = lambda L: [(x*k, y*k) for x, y in L]; la = paint('lac2', (.90, .118, .010), .24, 1.2, chip=1., under=(.62, .43, .22)); a = slab('d', [sc(LG['D'])], 9, 1.05, la, seg=6); b = slab('t', [sc(LG['T'])], 9, 1.05, la, seg=6); return join([a, b], 'slider'), {}
def rings():
    g1 = brass('au', (.88, .60, .27), .12, 1.6, .22); g2 = brass('au2', (.90, .70, .44), .12, 1.6, .2)
    def band(n, R, w, th, m, mil):
        a = np.linspace(0, 2*np.pi, 33)[:-1]; pr = [(R+th*.5+math.copysign(abs(math.cos(t))**.75, math.cos(t))*th*.5, math.copysign(abs(math.sin(t))**.55, math.sin(t))*w*.5) for t in a]; o = lathe(n, pr+[pr[0]], 220, m); ps = [o]
        if mil: # beaded edge
            for s in (1, -1):
                for i in range(110): t = 2*np.pi*i/110; ps.append((math.cos(t)*(R+th*.72), math.sin(t)*(R+th*.72), s*w*.40))
            pts = [p for p in ps if isinstance(p, tuple)]; bm = bmesh.new()
            for p in pts: bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.52, matrix=Matrix.Translation(p))
            me = bpy.data.meshes.new('bd'); bm.to_mesh(me); bm.free(); q = link(bpy.data.objects.new('bd', me)); me.materials.append(m); me.shade_smooth(); q.data.uv_layers.new(name='UV'); return join([o, q], n)
        return o
    a = band('r1', 26, 8.4, 3.4, g1, False); a.rotation_euler = (math.pi/2, 0, 0); a.rotation_euler.rotate_axis('X', .18); a.location = (0, 0, 0)
    b = band('r2', 21.5, 5.6, 2.8, g2, True); b.rotation_euler = (math.radians(78), math.radians(14), math.radians(74)); b.location = (3, 0, -45.6); return join([a, b], 'rings'), dict(top=29.4)
def key():
    br = brass('kb', (.90, .61, .29), .22, 1.2, .55); bow = [(math.cos(a)*15.5, 46+math.sin(a)*14.5) for a in np.linspace(-1.18, math.pi+1.18, 70)]; cuts = [(-5.4, 28)]; z = 26; depth = [3.2, 1.0, 4.4, 2.2, 3.6]
    for d in depth: cuts += [(-5.4+0*d, z), (-5.4+d, z-2.2), (-5.4+d, z-4.0), (-5.4, z-6.4)] if d else []; z -= 7.6
    cuts += [(-5.4, -12), (-1.6, -16.4), (1.4, -16.4), (5.4, -12)]; pts = bow+[(-7.6, 32.6), (-7.6, 30)]+cuts+[(5.4, 30), (7.6, 30), (7.6, 32.6)]; o = slab('key', [pts, circ(3.3, 40, 0, 52.8)], 3.4, .42, br, seg=4)
    for x, w in ((1.9, 1.7), (-1.0, .9)):
        for s in (1, -1):
            c = box('c', (w, 1.7, 47), .22, None, (x, s*2.05, 6), 3); m = o.modifiers.new('b', 'BOOLEAN'); m.object = c; m.solver = 'EXACT'; apply(o); bpy.data.objects.remove(c)
    o.data.materials.clear(); o.data.materials.append(br); smooth(o, 32); rim = tube('rim', [(math.cos(a)*12.6, 0, 46+math.sin(a)*11.6) for a in np.linspace(0, 2*np.pi, 90, endpoint=False)], 1.9, br, 14, True); o = join([o, rim], 'key'); o.data.transform(Matrix.Translation((0, 0, -20))); return o, dict(top=38)
def plumb():
    br = brass('pb', (.89, .585, .26), .17, .55, .5); sl = brass('ps', (.62, .62, .61), .2, .8, .35); prof = spline([(0, 84), (6.2, 84), (7.4, 82.6), (7.4, 74), (9, 72.4)], 24).tolist()+[(9, 72), (17.6, 71), (19.6, 69)]
    top = lathe('pt', prof, 144, br); NU, NV = 288, 40; U = np.linspace(0, 2*np.pi, NU+1); Vv = np.linspace(69, 53, NV); uu, vv = np.meshgrid(U, Vv, indexing='ij'); n = 36; p = 2*np.pi*20/n; k = np.abs(((uu*n/(2*np.pi)+vv/p) % 1)-.5)*2; m = np.abs(((uu*n/(2*np.pi)-vv/p) % 1)-.5)*2; h = np.minimum(k, m)*1.5*np.clip((69-vv)/1.2, 0, 1)*np.clip((vv-53)/1.2, 0, 1); r = 19.6+h
    kn = mesh('kn', np.stack([r*np.cos(uu), r*np.sin(uu), vv], -1).reshape(-1, 3), [f[::-1] for f in grid(NU+1, NV)], np.stack([uu/(2*np.pi), (69-vv)/16], -1).reshape(-1, 2), br, smooth=True); smooth(kn, 30)
    b = [(19.6, 53), (18.6, 52.2), (18.6, 50.4), (20.4, 49.4)]+spline([(20.4, 49.4), (23.6, 40), (24.4, 26), (21.6, 6), (15.2, -20), (8.6, -44), (6.6, -52)], 90).tolist(); groove = lambda z0: None
    body = lathe('body', b+[(6.6, -53), (5.6, -53.6), (5.6, -55)], 192, br); tip = lathe('tip', [(5.6, -55), (6.2, -55.8), (6.2, -60), (5.4, -66), (1.0, -92), (.5, -94.4), (0, -95)], 96, sl)
    ring = tube('pr', [(math.cos(a)*4.6, 0, 88+math.sin(a)*4.6) for a in np.linspace(0, 2*np.pi, 48, endpoint=False)], 1.3, br, 14, True); return join([top, kn, body, tip, ring], 'plumb'), dict(top=94)
def star():
    br = brass('sb', (.90, .59, .255), .23, .7, .6); v, f = [], []; Ro, Ri, H = 60, 25.5, 15; P = [((Ro if i % 2 == 0 else Ri)*math.sin(i*math.pi/5), (Ro if i % 2 == 0 else Ri)*math.cos(i*math.pi/5)) for i in range(10)]; v = [(x, 0, z) for x, z in P]+[(0, -H, 0)]; f = [(10, (i+1) % 10, i) for i in range(10)]
    o = mesh('star', v, f, None, br, smooth=False); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 1.7; s.offset = 1; apply(o); weld(o); b = o.modifiers.new('b', 'BEVEL'); b.width = .75; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(18); apply(o); smooth(o, 28)
    r = tube('sr', [(math.cos(a)*3.6, -.6, 62+math.sin(a)*3.6) for a in np.linspace(0, 2*np.pi, 40, endpoint=False)], 1.05, br, 12, True); return join([o, r], 'star'), dict(top=66.5)
ALL = dict(handle=(handle, 2048), slider=(slider, 512), rings=(rings, 1024), key=(key, 1024), plumb=(plumb, 2048), star=(star, 1024))
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; look = 'look' in A
    for n in (os.environ.get('DM_ONLY', '').split(',') if os.environ.get('DM_ONLY') else ALL):
        reset(); REG.clear(); o, ex = ALL[n][0]()
        if look: room(o, f'{OUT}/{n}.jpg', (420, 420), 24, tilt=5, turn=-24)
        else: unwrap(o, .004); bake(o, n, ALL[n][1] if MAC else 256); save(o, n, ex); room(o, f'{OUT}/{n}.jpg', (900, 900), 96, tilt=5, turn=-24)
