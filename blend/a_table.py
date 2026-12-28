from dm import *
# The table edge of the first screen: three flat-sawn oak staves, oiled. The web side draws the board, only the skin is baked.
X, D, H, R, LT = 1700., 330., 38., 11., 400.
def profile(n=14):
    a = np.linspace(0, math.pi/2, n); p = [(0., 0.)] + [(D-R+math.sin(t)*R, -R+math.cos(t)*R) for t in a] + [(D-R+math.cos(t)*R, -H+R-math.sin(t)*R) for t in a]; return np.array(p)
def oak():
    q = NT('plank'); p = q.obj(); x, y, z = q.sep(p); a = q.mul(y, -1.); w = 110.4; k = q.m('FLOOR', q.m('DIVIDE', a, w)); wn = q.n('TexWhiteNoise', noise_dimensions='1D'); q.put(wn.inputs['W'], q.add(k, 3.7)); r = q.sep(wn.outputs['Color']); la = q.m('SUBTRACT', a, q.mul(q.add(k, .5), w))
    L = q.add(x, q.mul(k, 811.)); s = q.m('SUBTRACT', q.mul(r[0], 2.), 1.); la = q.mul(la, q.m('SIGN', s)); la2 = q.add(la, q.mul(q.m('SUBTRACT', r[1], .5), 46.)); K = q.mul(k, 53.)
    big = q.noise(q.comb(q.mul(L, .0022), q.mul(la2, .007), K), 1., 3, .5); mid = q.noise(q.comb(q.mul(L, .0042), q.mul(la2, .030), q.add(K, 9.)), 1., 2, .5); wob = q.noise(q.comb(q.mul(L, .045), q.mul(la2, .42), q.add(K, 5.)), 1., 3, .62)
    A = q.add(la2, q.mul(q.m('SUBTRACT', big, .5), 40.)); B = q.add(q.add(q.add(z, 64.), q.mul(L, q.add(.046, q.mul(r[2], .03)))), q.add(q.mul(q.m('SUBTRACT', mid, .5), 22.), q.mul(q.m('SUBTRACT', wob, .5), 3.4)))
    rad = q.m('SQRT', q.add(q.mul(q.mul(A, A), .62), q.mul(B, B))); rn = q.add(6.3, q.mul(q.m('SUBTRACT', q.noise(q.comb(q.mul(rad, .02), K, 0.), 1., 1, .5), .5), 1.6)); f = q.m('FRACT', q.m('DIVIDE', rad, rn)); late = q.mul(q.m('POWER', f, 2.6), q.mr(f, .97, 1., 1., 0.)); early = q.m('SUBTRACT', 1., q.mr(f, 0., .36, 0., 1., True))
    fib = q.noise(q.comb(q.mul(L, .012), q.mul(la2, .9), q.add(q.mul(z, .9), K)), 1., 4, .62); fin = q.noise(q.comb(q.mul(L, .05), q.mul(la2, 4.2), q.add(q.mul(z, 4.2), K)), 1., 2, .6); pv = q.noise(q.comb(q.mul(L, .075), q.mul(la2, 2.7), q.add(q.mul(z, 2.7), K)), 1., 1, .4)
    por = q.mul(q.mr(pv, .56, .64, 0., 1., True), q.mr(early, 0., 1., .16, 1.)); ray = q.mr(q.noise(q.comb(q.mul(L, .10), q.mul(la2, .42), K), 1., 2, .6), .62, .74, 0., 1., True)
    t = q.add(q.add(q.mul(late, .40), q.mul(q.m('SUBTRACT', fib, .5), .80)), q.add(q.mul(q.m('SUBTRACT', big, .5), .34), q.add(q.mul(q.m('SUBTRACT', fin, .5), .26), q.mul(q.m('SUBTRACT', r[1], .5), .20)))); t = q.add(t, .10)
    col = q.ramp(t, [(0., (.60, .375, .185)), (.36, (.435, .240, .104)), (.92, (.215, .100, .036))]); col = q.mix(q.mul(ray, .22), col, (.66, .44, .24)); col = q.mix(q.mul(por, .78), col, (.075, .030, .010))
    dj = q.m('ABSOLUTE', q.m('SUBTRACT', q.m('FRACT', q.m('DIVIDE', a, w)), .5)); joint = q.mr(dj, .4955, .4985, 0., 1., True); col = q.mix(q.mul(joint, .62), col, (.06, .025, .010)); sm = smudge(q, p, .012); sc = scratch(q, p, .22, .5); wear = q.mr(q.add(q.mr(a, 300., 326.), q.mul(q.m('SUBTRACT', q.noise(p, .05, 3, .6), .5), .8)), .7, 1.3, 0., .45, True); col = q.mix(wear, col, (.66, .43, .22))
    return q.done(col, q.add(q.add(.36, q.mul(por, .22)), q.add(q.mul(q.m('SUBTRACT', sm, .5), .26), q.mul(sc, .10))), 0., h=q.add(q.add(q.mul(por, -.5), q.mul(late, .16)), q.add(q.mul(fib, .30), q.add(q.mul(joint, -.7), q.mul(sc, -.05)))), hd=.9)
def build():
    p = profile(); L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; n = len(p); xs = np.linspace(-X/2, X/2, 18); v = [(x, -a, z) for x in xs for a, z in p]; uv = [((x+X/2)/X, 1-l/LT) for x in xs for l in L]; f = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(xs)-1) for j in range(n-1)]
    print('profile', L[-1]); o = mesh('table', v, f, uv, oak()); o.data.shade_smooth(); return o
if __name__ == '__main__':
    reset(); o = build(); bake(o, 'table', (4096, 1024), 16, ao=False); print('ok')
