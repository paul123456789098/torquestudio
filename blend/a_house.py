from dm import *
def build():
    q, col, por, fib, late, early = wood('oak', (.66, .44, .235), (.47, .275, .125), (.27, .14, .055), axis='x', ring=6.2, off=(0, 48, -70), pore=.75)
    ed = q.edge(1.2); dirt = q.m('SUBTRACT', 1., q.ao(6.)); col = q.mix(q.mul(dirt, .55), col, (.10, .055, .025)); col = q.mix(q.mul(ed, .8), col, (.70, .50, .30))
    oak = q.done(col, q.add(.40, q.add(q.mul(por, .25), q.mul(q.m('SUBTRACT', fib, .5), .25))), 0., h=q.add(q.mul(por, -.55), q.add(q.mul(late, .22), q.mul(fib, .25))), hd=.5, coat=.12, coat_r=.35)
    # dipped paint: the grain still telegraphs through the coat
    k, c2, p2, f2, l2, e2 = wood('dip', (.5, .3, .1), (.4, .2, .1), (.2, .1, .05), axis='x', ring=6.2, off=(0, 48, -70)); pp = k.obj(); s = scratch(k, pp, .8, .4); wear = k.mr(k.add(k.edge(1.6), k.mul(k.m('SUBTRACT', k.noise(pp, .16, 4, .7), .5), .3)), .19, .25, 0., 1., True); base = k.mix(k.mr(smudge(k, pp, .05), .4, .8, 0., .25), (.0060, .046, .060), (.0025, .026, .036)); base = k.mix(k.mul(l2, .10), base, (.02, .09, .11)); base = k.mix(wear, base, (.52, .33, .16))
    dip = k.done(base, k.add(k.add(.27, k.mul(k.m('SUBTRACT', smudge(k, pp, .06), .5), .22)), k.add(k.mul(s, .2), k.mul(wear, .25))), 0., h=k.add(k.add(k.mul(l2, .16), k.mul(p2, -.18)), k.add(k.mul(s, -.05), k.mul(wear, -.35))), hd=.5, coat=.5, coat_r=.12)
    W, D, H, R = 92, 70, 60, 103; wi = lambda cx, cz, w=15, h=19: [(cx-w/2, cz-h/2), (cx-w/2, cz+h/2), (cx+w/2, cz+h/2), (cx+w/2, cz-h/2)]
    body = slab('body', [[(-W/2, 0), (W/2, 0), (W/2, H), (0, R), (-W/2, H)], wi(-26, 36), wi(26, 36), circ(5.6, 40, 0, 76)], D, 1.3, oak, seg=5)
    parts = [body]; th = 8.2; ov = 8.5; ang = math.atan2(R-H, W/2); L = math.hypot(R-H, W/2)+ov
    for sx in (1, -1): # two boards meeting at a mitred ridge
        n = np.array([math.sin(ang)*sx, math.cos(ang)]); d = np.array([math.cos(ang)*sx, -math.sin(ang)]); p0 = np.array([0, R+.4]); up = np.array([0, th/math.cos(ang)]); a = p0; b = p0+d*L; loop = [tuple(a), tuple(b), tuple(b+n*th), tuple(a+up)]; loop = loop if sx < 0 else loop[::-1]; parts.append(slab('roof%d' % sx, [loop], D+17, 1.5, dip, seg=5))
    parts.append(box('chim', (15, 15, 34), 1.2, dip, (25, 9, 101), 5)); parts.append(box('cap', (19, 19, 4.6), 1.1, dip, (25, 9, 119), 5))
    door = slab('door', [[(-8.5, .6), (8.5, .6), (8.5, 24), *[(8.5*math.cos(a), 24+8.5*math.sin(a)) for a in np.linspace(.15, math.pi-.15, 16)], (-8.5, 24)]], 5, 1.0, paint('door', (.86, .118, .012), .3, 1.1), seg=5); door.location = (0, -D/2-1.2, 0); parts.append(door)
    br = brass('brs', rough=.24); knob = lathe('knob', [(0, 0), (2.0, 0), (2.0, .7), (.9, 1.1), (.9, 1.9), (1.9, 2.7), (2.2, 3.6), (1.7, 4.5), (0, 4.9)], 32, br); knob.rotation_euler = (math.pi/2, 0, 0); knob.location = (5.2, -D/2-3.6, 15.5); parts.append(knob)
    top = R+.4+th/math.cos(ang); parts.append(lathe('eye0', [(0, -.4), (4.6, -.4), (4.6, .9), (3.0, 1.5), (1.5, 2.2), (1.5, 6)], 40, br)); parts[-1].location = (0, 0, top-1.2); parts.append(tube('eye1', [(math.cos(a)*5.2, 0, math.sin(a)*5.2) for a in np.linspace(0, 2*np.pi, 48, endpoint=False)], 1.35, br, 14, True)); parts[-1].location = (0, 0, top+9)
    o = join(parts, 'house'); o.data.transform(Matrix.Translation((0, 0, -58))); return o, dict(top=top+9+4.4-58)
if __name__ == '__main__':
    A = sys.argv[-1]; reset(); o, ex = build()
    if A == 'look': room(o, OUT+'/house.jpg', (620, 620), 40, tilt=6, turn=-26)
    else: unwrap(o, .003); bake(o, 'house', 2048 if MAC else 256); save(o, 'house', ex); room(o, OUT+'/house.jpg', (900, 900), 96, tilt=6, turn=-26)
