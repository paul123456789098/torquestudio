from dm import *
def build(hi=True):
    # nut: a turned profile with faint longitudinal flutes; colour runs from the paler shoulder to a dark tip
    q = NT('nut'); u = q.sep(q.uv()); p = q.obj(); st = q.noise(q.comb(q.mul(u[0], 46.), q.mul(u[1], 1.1), 0.), 1., 3, .6); fine = q.noise(q.comb(q.mul(u[0], 210.), q.mul(u[1], 3.), 0.), 1., 2, .6); blot = q.noise(p, .075, 4, .6)
    t = q.add(q.mul(u[1], .82), q.add(q.mul(q.m('SUBTRACT', st, .5), .5), q.mul(q.m('SUBTRACT', blot, .5), .45))); col = q.ramp(t, [(0., (.50, .30, .10)), (.22, (.40, .17, .045)), (.62, (.25, .080, .020)), (.93, (.10, .030, .010))])
    nut = q.done(col, q.add(.20, q.add(q.mul(q.m('SUBTRACT', st, .5), .16), q.mul(q.mr(blot, .5, .8), .10))), 0., h=q.add(q.mul(st, .5), q.mul(fine, .16)), hd=.4, coat=.55, coat_r=.1)
    prof = spline([(23.4, 6), (24.6, -2), (24.7, -12), (23.6, -24), (20.6, -36), (15, -46.5), (8, -53), (3.0, -55.6), (1.7, -58.6), (.9, -61.2), (0, -61.8)], 120); nut_o = lathe('nut', prof, 160, nut)
    v = nut_o.data; co = np.empty(len(v.vertices)*3, np.float32); v.vertices.foreach_get('co', co); co = co.reshape(-1, 3); a = np.arctan2(co[:, 1], co[:, 0]); k = 1+.006*np.sin(a*5+.6)+.004*np.sin(a*11); co[:, 0] *= k; co[:, 1] *= k*.985; v.vertices.foreach_set('co', co.ravel()); v.update()
    # cup: overlapping woody scales, real relief, in a phyllotaxis-like stagger that shrinks to the stem
    NU, NV = (560, 230) if hi else (280, 120); U = np.linspace(0, 1, NU+1); V = np.linspace(0, 1, NV); cp = spline([(0, 17.6), (7, 17.2), (15, 14.4), (22, 8.6), (26.6, .8), (28.0, -6.5), (27.6, -11.5)], NV); R, Z = cp[:, 0], cp[:, 1]; tn = np.gradient(cp, axis=0); tn /= np.linalg.norm(tn, axis=1)[:, None]; nr = np.stack([-tn[:, 1], tn[:, 0]], 1); nr *= np.sign((nr[:, 0]+nr[:, 1]*.6).mean())
    rows = 11.; n0 = 30; uu, vv = np.meshgrid(U, V, indexing='ij'); ri = vv**.92*rows; h = np.zeros_like(uu); idc = np.zeros_like(uu); rng = np.random.default_rng(4)
    for d in (0, 1): # each scale covers a bit more than its own row
        rk = np.floor(ri)-d; fr = ri-rk; cnt = n0; ph = uu*cnt+.5*(rk % 2)+.11*np.sin(rk*2.1); ck = np.floor(ph); fx = ph-ck-.5; jit = np.modf(np.sin((ck % cnt)*12.9898+rk*78.233)*43758.5453)[0]; w = .56*(1-np.clip((fr-.5)/1.25, 0, 1)**2.2); body = np.clip(1-(np.abs(fx)/np.maximum(w, .04))**2.6, 0, 1)**.6; tip = 1/(1+np.exp((fr-1.62-.10*jit)*26)); lift = .34+.62*np.clip(fr, 0, 1.6)/1.6+.16*jit; hh = body*tip*lift*(fr > 0); up = hh > h; idc = np.where(up, jit, idc); h = np.where(up, hh, h)
    taper = np.clip(vv/.12, 0, 1)*np.clip((1-vv)/.02, 0, 1)**.5; h = h*taper*2.15*np.interp(vv, [0, .3, 1], [.55, 1, 1.0]); ang = uu*2*np.pi; Rr = R[None]+nr[None, :, 0]*h; Zz = Z[None]+nr[None, :, 1]*h; vtx = np.stack([Rr*np.cos(ang), Rr*np.sin(ang), Zz], -1).reshape(-1, 3); inner = []
    uv = np.stack([uu, vv], -1).reshape(-1, 2); c = NT('cup'); pp = c.obj(); at = c.sep(c.attr('Col')); g = c.noise(pp, .55, 5, .66); fz = c.noise(pp, 2.6, 2, .6); hv = at[0]; cc = c.ramp(c.add(c.mul(hv, .72), c.add(c.mul(c.m('SUBTRACT', g, .5), .55), c.mul(at[1], .18))), [(0., (.020, .011, .006)), (.35, (.115, .066, .034)), (.75, (.27, .175, .098)), (1., (.44, .33, .215))])
    cup = c.done(cc, c.add(.72, c.mul(c.m('SUBTRACT', g, .5), .25)), 0., h=c.add(c.mul(g, .6), c.mul(fz, .3)), hd=.5, sheen=.12)
    co_ = mesh('cup', vtx, [f[::-1] for f in grid(NU+1, NV)], uv, cup, cols=np.stack([(h/2.4).ravel(), (idc*.5+.5).ravel(), np.zeros(h.size)], 1)); rim = lathe('rim', [(27.6, -11.5), (26.6, -12.6), (24.9, -11.6), (23.9, -4)], 160, cup); rim.data.color_attributes.new(name='Col', type='FLOAT_COLOR', domain='POINT'); [setattr(d, 'color', (.55, .5, 0, 1)) for d in rim.data.color_attributes[0].data]
    st_ = spline([(0, 0, 15.5), (.4, .3, 21), (2.2, .4, 27), (5.6, .2, 32.5), (8.2, 0, 34.6)], 60); rr_ = np.interp(np.linspace(0, 1, 60), [0, .12, .5, .9, 1], [4.6, 2.9, 2.3, 2.9, 3.2]); stem = tube('stem', st_, rr_, cup, 20); stem.data.color_attributes.new(name='Col', type='FLOAT_COLOR', domain='POINT'); [setattr(d, 'color', (.6, .4, 0, 1)) for d in stem.data.color_attributes[0].data]
    o = join([co_, nut_o, rim, stem], 'acorn'); o.data.transform(Matrix.Translation((0, 0, 16))); return o, dict(top=16+22)
if __name__ == '__main__':
    A = sys.argv[-1]; reset(); o, ex = build(A != 'look')
    if A == 'look': room(o, OUT+'/acorn.jpg', (520, 520), 32, tilt=4, turn=-20)
    else: pack(o, .006); bake(o, 'acorn', 2048 if MAC else 256); save(o, 'acorn', ex); room(o, OUT+'/acorn.jpg', (900, 900), 96, tilt=4, turn=-20)
