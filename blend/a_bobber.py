from dm import *
def shell(name, col):
    q = NT(name); p = q.obj(); s = scratch(q, p, 1.1, .5); sm = smudge(q, p, .06); sp = q.vor(p, .8, 'F1'); sp = q.m('LESS_THAN', sp, .10); sp = q.mul(sp, q.mr(q.noise(p, .05, 2, .5), .5, .6)); c = q.mix(q.mr(sm, .3, .8, 0., .18), col, tuple(x*.75 for x in col)); c = q.mix(q.mul(s, .4), c, tuple(min(1, x*.8+.16) for x in col)); c = q.mix(q.mul(sp, .7), c, (.16, .12, .08))
    return q.done(c, q.add(q.add(.17, q.mul(q.m('SUBTRACT', sm, .5), .20)), q.mul(s, .22)), 0., h=q.mul(s, -.06), hd=.3, coat=.3, coat_r=.05)
def build():
    R = 34; o_ = shell('bo', (.88, .105, .008)); w_ = shell('bw', (.80, .76, .67)); br = brass('bb', (.80, .60, .30), .2); ph = np.linspace(math.radians(1.4), math.pi/2-.12, 80); up = [(0, 0)]
    top = lathe('t', [(R-2.2, .2), (R-.7, .25), (R-.12, .8)]+[(math.cos(a)*R, math.sin(a)*R) for a in np.linspace(.045, math.pi/2-.24, 70)]+[(7.6, R*.975), (7.6, R+1.0), (7.0, R+1.7), (0, R+1.7)], 160, o_); bot = lathe('b', [(0, -R-1.0), (6.2, -R-1.0), (6.8, -R-.4), (6.8, -R*.98)]+[(math.cos(a)*R, math.sin(a)*R) for a in np.linspace(-math.pi/2+.21, -.045, 70)]+[(R-.12, -.8), (R-.7, -.25), (R-2.2, -.2)], 160, w_); band = lathe('m', [(R-2.0, -1), (R-1.7, 0), (R-2.0, 1)], 160, w_)
    stem = lathe('s', [(0, R+1), (4.7, R+1), (4.7, R+10.4), (4.2, R+11.2), (3.2, R+11.2), (3.0, R+10.6), (0, R+10.6)], 64, o_); wire = [(2.6, 0, R+8), (2.6, 0, R+14), (2.2, 0, R+16.6), (0, 0, R+18.4), (-2.2, 0, R+16.6), (-2.6, 0, R+14), (-2.6, 0, R+11.2), (-2.6, 0, R+8)]; hk = tube('h', spline(wire, 90), .95, br, 14); low = tube('l', spline([(0, 0, -R+2), (0, 0, -R-5), (0, 0, -R-8.5), (2.6, 0, -R-11.6), (5.0, 0, -R-9.4), (4.4, 0, -R-6.2)], 70), .95, br, 14)
    o = join([top, bot, band, stem, hk, low], 'bobber'); return o, dict(top=R+17.4)
if __name__ == '__main__':
    A = sys.argv[-1]; reset(); o, ex = build()
    if A == 'look': room(o, OUT+'/bobber.jpg', (460, 460), 32, tilt=4, turn=-20)
    else: unwrap(o, .004); bake(o, 'bobber', 1024 if MAC else 256); save(o, 'bobber', ex); room(o, OUT+'/bobber.jpg', (900, 900), 96, tilt=4, turn=-20)
