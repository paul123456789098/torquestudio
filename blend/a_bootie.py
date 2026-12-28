from dm import *
NS, SPP = 26, 12
def surf():
    fr = [(16, 82), (16, 66), (16.5, 52), (20, 41), (30, 34.5), (43, 31), (56, 26.5), (66, 19.5), (71, 12.5), (72.2, 9.5)]; bk = [(-19, 82), (-18.5, 66), (-19.5, 50), (-24.5, 31), (-24, 11), (-9, -.5), (14, -2), (36, -1.5), (55, .5), (67, 5)]; wd = [17, 16.6, 16.8, 19.2, 21.6, 22.6, 22.8, 21, 15, 7.4]; n = 400
    t = np.linspace(0, 1, len(fr)); T = np.linspace(0, 1, n); cr = lambda P: np.stack([spl(t, np.asarray(P, float)[:, k], T) for k in range(np.asarray(P).shape[1])], 1); Fq, Bq, Wq = cr(fr), cr(bk), cr(np.asarray(wd, float)[:, None])[:, 0]; mid = (Fq+Bq)/2; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(mid*.45+Fq*.15+Bq*.4, axis=0), axis=1))]
    def at(v, th): # v in mm along the foot
        F_ = np.stack([np.interp(v, L, Fq[:, k]) for k in (0, 1)], -1); B_ = np.stack([np.interp(v, L, Bq[:, k]) for k in (0, 1)], -1); W_ = np.interp(v, L, Wq); c = (F_+B_)/2; N = (F_-B_)/2; ct, sn = np.cos(th), np.sin(th); sq = np.sign(ct)*np.abs(ct)**.92; return np.stack([c[..., 0]+N[..., 0]*sq, W_*np.sign(sn)*np.abs(sn)**.92, c[..., 1]+N[..., 1]*sq], -1)
    def nrm(v, th): e = 1e-2; a = at(v+e, th)-at(v-e, th); b = at(v, th+e)-at(v, th-e); k = np.cross(a, b); return k/np.maximum(np.linalg.norm(k, axis=-1, keepdims=True), 1e-9)
    return at, nrm, L[-1]
def spl(x, y, X): # natural cubic spline
    n = len(x); h = np.diff(x); A = np.eye(n); r = np.zeros(n)
    for i in range(1, n-1): A[i, i-1:i+2] = [h[i-1], 2*(h[i-1]+h[i]), h[i]]; r[i] = 6*((y[i+1]-y[i])/h[i]-(y[i]-y[i-1])/h[i-1])
    m = np.linalg.solve(A, r); k = np.clip(np.searchsorted(x, X)-1, 0, n-2); a = (x[k+1]-X)/h[k]; b = (X-x[k])/h[k]; return a*y[k]+b*y[k+1]+((a**3-a)*m[k]+(b**3-b)*m[k+1])*h[k]**2/6
def build():
    at, nrm, L = surf(); row = 3.35; nr = int((L-1.5)/row); rib = 7; V, Fc, UVs, C = [], [], [], []; off = 0; seg = 7; rng = np.random.default_rng(3); t = np.linspace(0, 2*np.pi*NS, NS*SPP, endpoint=False); wool = np.array((.80, .735, .62)); org = np.array((.86, .115, .012)); teal = np.array((.012, .085, .105))
    for j in range(-1, nr): # one closed yarn per course, looped through the course before it
        base = (j+.5)*row; purl = np.where((np.floor(t/(2*np.pi)).astype(int) % 2 == 0) & (j < rib), -1., 1.); wal = 2*np.pi/NS; loc = np.linalg.norm(at(np.array([max(base, .1)]), np.array([.05]))-at(np.array([max(base, .1)]), np.array([.05+wal])), axis=-1)[0]; th = (t/(2*np.pi)+.25*np.sin(2*t)*.98)*wal+.02*rng.normal(); vv = base+np.cos(t)*row*.93+rng.normal(0, .05); roll = 0
        ring = at(np.full(24, max(base, .2)), np.linspace(0, 2*np.pi, 24, endpoint=False)); W = np.linalg.norm(np.roll(ring, 1, 0)-ring, axis=1).sum()/NS; yr = min(.93, .235*W); out = (.62*yr/.93)*(-np.cos(2*t))*purl*1.0; swell = 2.3*np.exp(-((j-3.)/3.3)**2) if j < rib+1 else 0; v0 = np.clip(vv, -1.5, L-.4); P = at(v0, th)+nrm(np.clip(v0, .05, L-.5), th)*(out+swell)[:, None]; P += np.stack([np.interp(np.arange(len(t)), np.linspace(0, len(t), 60), rng.normal(0, .10, 60)) for _ in range(3)], 1)
        vtx, f, uv = sweep(P, yr, seg, True, cap=False); n = len(vtx); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uv = np.stack([np.repeat(LL/6.0, seg), np.tile(np.arange(seg)/seg, len(P))], 1); V.append(vtx); Fc += [tuple(q+off for q in g[::-1]) for g in f]; UVs.append(uv); off += n; c = org if (j in (1, 2) or j >= nr-7) else wool; C.append(np.tile(c, (n, 1)))
    V = np.vstack(V); UVs = np.vstack(UVs); C = np.vstack(C); y = NT('yarn'); X = y.sep(y.uv()); ply = y.m('SINE', y.mul(y.add(X[0], y.mul(X[1], 1.)), 6.2832*2)); fz = y.noise(y.obj(), 2.6, 4, .75); col = y.attr('Col'); cc = y.mix(y.mr(fz, .3, .75, 0., .35), col, y.mix(1., col, (.55, .50, .45), 'MULTIPLY')); m = y.done(cc, .9, 0., h=y.add(y.mul(ply, .5), y.mul(fz, .5)), hd=.35, sheen=.5); body = mesh('knit', V, Fc, UVs, m, cols=C)
    # lining keeps daylight out of the gaps
    vv, th = np.meshgrid(np.linspace(-.5, L-.6, 60), np.linspace(0, 2*np.pi, 49), indexing='ij'); P = at(vv, th)-nrm(np.clip(vv, .05, L-.7), th)*1.35; ln = mesh('lin', P.reshape(-1, 3), [q[::-1] for q in grid(60, 49)], np.zeros((60*49, 2)), m, cols=np.tile(wool*.55, (60*49, 1)))
    parts = [body, ln]; o_ = np.tile(org, (1, 1))
    def cordy(path, r=1.15): P = np.asarray(path); v, f, uv = sweep(P, r, 9, False); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uv = np.vstack([np.stack([np.repeat(LL/4.2, 9), np.tile(np.arange(9)/9, len(P))], 1), [[0, 0], [0, 0]]]); return mesh('cord', v, [q[::-1] for q in f], uv, m, cols=np.tile(teal, (len(v), 1)))
    va = 27.5; a = np.linspace(-.16, 2*np.pi+.16-.32, 120); ankle = at(np.full(120, va), a+.16)+nrm(np.full(120, va), a+.16)*1.9; parts.append(cordy(ankle)); f0 = at(np.array([va]), np.array([0.]))[0]+np.array([2.6, 0, 0]); b = lambda pts: parts.append(cordy(spline([f0+np.array(p) for p in pts], 90)))
    b([(0, 0, 0), (2.4, -6, 4), (4.5, -15, 5.5), (5.2, -19, 0), (4.0, -14, -3.6), (1.6, -5, -1.4), (0, 0, 0)]); b([(0, 0, 0), (2.4, 6, 4.4), (4.8, 15, 4.6), (5.4, 18.5, -1.6), (4.0, 13, -4.6), (1.6, 5, -1.6), (0, 0, 0)]); b([(0, 0, 0), (3.6, -3.6, -3), (6.4, -8, -9), (9.6, -9.4, -15.6), (13.6, -11, -18.6)]); b([(0, 0, 0), (3.8, 3.6, -3.4), (7.0, 7.4, -8.4), (11.4, 10.4, -13.6), (17, 12.6, -15.4)]); k = np.linspace(0, 2*np.pi, 40); parts.append(cordy(f0+np.stack([1.2+np.cos(k)*1.5, np.sin(k)*2.6, np.cos(k)*2.0], 1), 1.25))
    tp = at(np.array([1.0]), np.array([np.pi]))[0]; parts.append(cordy(spline([tp+np.array(p) for p in [(1.5, 0, -7), (.6, 0, 0), (.8, 0, 8), (3.4, 0, 19), (8.6, 0, 26.5), (12.2, 0, 27.4), (12.8, 0, 24), (9.6, 0, 16), (4.6, 0, 8), (2.4, 0, 0), (2.2, 0, -7)]], 130)))
    o = join(parts, 'bootie'); R = Matrix.Rotation(math.radians(17), 4, 'Y'); o.data.transform(Matrix.Translation((-8, 0, -40))); o.data.transform(R); top = R @ Vector((tp[0]+12-8, 0, tp[2]+27-40)); o.data.transform(Matrix.Translation((-top.x, 0, 0))); return o, dict(top=top.z)
if __name__ == '__main__':
    A = sys.argv; reset(); o, ex = build(); print('tris', sum(len(p.vertices)-2 for p in o.data.polygons))
    if 'look' in A: room(o, OUT+'/bootie.jpg', (700, 700), 32, tilt=10, turn=-22)
    else:
        c = np.empty(len(o.data.vertices)*4, np.float32); o.data.color_attributes['Col'].data.foreach_get('color', c); c = c.reshape(-1, 4); a = vao(o); c[:, 3] = a; o.data.color_attributes.active_color = o.data.color_attributes['Col']; save(o, 'bootie', ex, c); room(o, OUT+'/bootie.jpg', (900, 900), 96, tilt=10, turn=-22)
