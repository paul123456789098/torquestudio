# the other shots -> pictures and numbers for the page.  python3 pack3.py s4 s5 ... [draft]
from comp import *; from enc import *; from pack1 import camn, holo
import skies2
O = '/home/claude/film/out/'
def smooth(z, w=300, h=None, k=1.): # one over distance, holes filled, soft
    h = h or round(w * z.shape[0] / z.shape[1]); q = np.where(z > 1e6, 0, 1 / np.maximum(z, 1e-3)).astype('f4'); W = (q > 0).astype('f4'); q, W = [cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA) for x in (q, W)]; s = 3.; q, W = cv2.GaussianBlur(q, (0, 0), 1.6 * k), cv2.GaussianBlur(W, (0, 0), 1.6 * k)
    for _ in range(9): bq, bw = cv2.GaussianBlur(q, (0, 0), s), cv2.GaussianBlur(W, (0, 0), s); a = np.clip(1 - W, 0, 1); q = q + a * bq * (bw > 1e-5); W = W + a * bw; s *= 1.5
    return q / np.maximum(W, 1e-7)
def sky_(k, name, w=1500, h=820, crf=18): q = skies2.Q[k]; return dict(az=[q['az'][0], q['az'][0] + (q['az'][1] - q['az'][0]) * .8], el=list(q['el']), g=light(skies2.make(k, w, h), name, crf, None, 6.))
def near_soft(x, v0, s): # the ground right before the lens is out of focus
    h, w = x.shape[:2]; v = np.clip((np.arange(h) / h - v0) / (1 - v0), 0, 1); sig = s * v ** 1.3; L = [0, .8, 1.6, 3.2, 6.4]; B = [x] + [cv2.GaussianBlur(x, (0, 0), q) for q in L[1:]]; o = np.zeros_like(x)
    for i in range(len(L)):
        a = L[i - 1] if i else -1; b = L[i + 1] if i + 1 < len(L) else 99; t = np.where(sig <= L[i], np.clip((sig - a) / (L[i] - a), 0, 1), np.clip((b - sig) / (b - L[i]), 0, 1)).astype('f4'); o += B[i] * t.reshape(-1, *([1] * (x.ndim - 1)))
    return o
def index(p): c = chans(p + '_z.exr'); i = [v for q, v in c.items() if q.startswith(('Object Index', 'IndexOB', 'Id'))][0]; return i.reshape(i.shape[0], i.shape[1], -1)[..., 0]
MIX3 = lambda L: L['sky'] * np.float32([.92, 1., 1.05]) * 1.15 + L['sun'] * 1.7
def split(p): # a key frame of the road: the boxes on their posts, and what grows behind them
    n = json.load(open(p + '.json')); L = layers(p); z = dist(p); i = index(p); h, w = z.shape; own = np.abs(i - 2) < .5; M = cv2.morphologyEx(own.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) > 0; M &= (z < 2.75) | own; c, l, st, _ = cv2.connectedComponentsWithStats(M.astype(np.uint8), connectivity=8); M = np.isin(l, [k for k in range(1, c) if st[k, 4] > 900]); X = MIX3(L); name3(X, z, own, n)
    E = cv2.erode(M.astype(np.uint8), np.ones((3, 3), np.uint8)).astype('f4'); f, g = X * E[..., None], E.copy(); XE = f.copy()
    for s in (1.2, 2.5, 5, 10, 20, 40, 80, 160): # what lies past the edge goes on in the colour of the edge
        q = max(1, int(s / 3)); r = lambda x: cv2.resize(cv2.GaussianBlur(cv2.resize(x, (w // q, h // q), interpolation=cv2.INTER_AREA) if q > 1 else x, (0, 0), s / q), (w, h), interpolation=cv2.INTER_LINEAR) if q > 1 else cv2.GaussianBlur(x, (0, 0), s)
        bf, bg = r(XE), r(E); k = np.clip(1 - g, 0, 1) * (bg > 2e-4); f += (bf / np.maximum(bg, 1e-5)[..., None]) * k[..., None]; g += k
    return n, f
def poses(n): # how every box stands
    gg = np.random.default_rng(9); o = []
    for i in range(16): y, t = gg.normal(0, .035), gg.normal(0, .022); s = gg.normal(0, .01); a, b = gg.normal(0, .08), gg.normal(0, .02); u, v = np.random.default_rng(40 + i).uniform(0, 6, 2); o.append([round(float(q), 5) for q in (n['x0'] + i * n['step'], n['zs'][i], y, t, s, a, b, u, v)])
    return o
def name3(X, z, own, n): # the name on the bare metal box is painted in cream
    from kit import rotz, roty
    h, w = z.shape; tx = n['tx']; ty = tx * h / w; gg = np.random.default_rng(9); W_, STEP = .082, .74
    for b in range(16):
        yaw, tilt = gg.normal(0, .035), gg.normal(0, .022); gg.normal(0, .01); gg.normal(0, .08); gg.normal(0, .02)
        if b != 5: continue
        R = rotz(yaw) @ roty(tilt); o = np.array([n['x0'] + b * STEP, 0, n['zs'][b]]); lw, lh, cx, cz = .312, .104, -.008, .070; P = np.array([(cx - lw / 2, -W_ * 1.013, cz + lh / 2), (cx + lw / 2, -W_ * 1.013, cz + lh / 2), (cx + lw / 2, -W_ * 1.013, cz - lh / 2), (cx - lw / 2, -W_ * 1.013, cz - lh / 2)]) @ R.T + o; Q = P - np.array([n['k'], -2.62, 1.36]); u = (.5 + .5 * Q[:, 0] / Q[:, 1] / tx) * w; r = (.5 - .5 * Q[:, 2] / Q[:, 1] / ty) * h
        if u.max() < 0 or u.min() > w: continue
        A = cv2.imread('/home/claude/film/tex/labels/%02d.png' % b, -1); A = (A[..., 3] if A.ndim == 3 and A.shape[2] == 4 else A if A.ndim == 2 else A[..., 0]).astype('f4') / 255; H = cv2.getPerspectiveTransform(np.float32([[0, 0], [A.shape[1], 0], [A.shape[1], A.shape[0]], [0, A.shape[0]]]), np.stack([u, r], 1).astype(np.float32)); m = cv2.warpPerspective(cv2.GaussianBlur(A, (0, 0), A.shape[1] / (u.max() - u.min()) * .45), H, (w, h), flags=cv2.INTER_LINEAR) * own
        q = cv2.erode((own & (z > 2.45) & (z < 2.66)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; lum = X.mean(-1); col = np.median(X[q & (lum > np.percentile(lum[q], 80))], 0) * 1.05; X[:] = X * (1 - m[..., None]) + col * m[..., None]
def disc(x, r): # a lens thrown out of focus, over the joint of the ribbon as well
    if r < .35: return x
    p = int(np.ceil(r)) + 2; q = np.pad(x, ((p, p), (p, p)) + ((0, 0),) * (x.ndim - 2), mode='wrap'); q[:p] = q[p:p + 1]; q[-p:] = 0 if False else q[-p - 1:-p]; yy, xx = np.mgrid[-p:p + 1, -p:p + 1]; k = np.clip(r + .5 - np.hypot(xx, yy), 0, 1).astype('f4'); return cv2.filter2D(q, -1, k / k.sum(), borderType=cv2.BORDER_REPLICATE)[p:-p, p:-p]
def ribbons(D, A=.024, F=2.6):
    o = []
    for i, (r, d, w, c, ca) in enumerate((('front', 2.38, 1900, 27, 26), ('mid', 3.10, 2300, 24, 25), ('far', 4.25, 1300, 24, 24))):
        L = layers(D + r); n = json.load(open(D + r + '.json')); q = L['a'].shape[1] / n['per'] * A * abs(d - F) / F / 2; X, a = disc(MIX3(L), q), disc(L['a'], q); g = light(np.maximum(X, 0), 's3_v%d' % i, c, w); mask(a, 's3_v%da' % i, ca, w); o.append(dict(g=g, r=[n['per'], n['z0'], n['z1'], d], h=size(a, w).shape[0])); print(r, 'blur', round(q, 2), 'px')
    return o
def s3(D, keys, W=2400, back='back', flag='flag', crf=17):
    ks = []
    for i, f in enumerate(keys):
        n, X = split(D + f); h, w = X.shape[:2]; O_ = np.array(n['cam']); ks.append(dict(p=[float(q) for q in O_[:3, 3]], tx=n['tx'], ty=n['tx'] * h / w, g=light(X, 's3_r%d' % i, crf), k=n['k'])); del X
    B = layers(D + back); B = {q: cv2.GaussianBlur(v, (0, 0), 2.4) for q, v in B.items()}; z = dist(D + back); nb = json.load(open(D + back + '.json')); g = [light(B['sun'], 's3_bs', 20), light(B['sky'], 's3_bk', 24)]; mask(B['a'], 's3_ba', 24); q = smooth(z, 300, k=2.); packz(np.sqrt(q / q.max()), 's3_bq', 15); F = layers(D + flag); fg = [light(F['sun'], 's3_fs', 18), light(F['sky'], 's3_fk', 20)]; mask(F['a'], 's3_fa', 18); m1 = json.load(open(W3 + 'meta.json'))['s1']
    return dict(keys=ks, box=poses(n), grass=ribbons(D + 'rib_'), plate=dict(camn(nb), g=g, q=float(q.max())), fg=fg, near=m1['near'], hinge=n['hinge'], x0=n['x0'], step=n['step'], sky=sky_('s4', 's3_sky'))
def s4(D, up='up', cut='cut', wall='wall', W=2400):
    U, C, Q = layers(D + up), layers(D + cut), layers(D + wall); n = json.load(open(D + up + '.json')); g = [light(U['sun'], 's4_us', 20, W), light(U['sky'], 's4_uk', 22, round(W * .75)), light(C['sun'], 's4_cs', 20, W), light(C['sky'], 's4_ck', 22, round(W * .75))]; mask(U['a'], 's4_ua', 22, W); mask(C['a'], 's4_ca', 22, W); gw = [light(Q['sun'], 's4_ws', 22), light(Q['sky'], 's4_wk', 24)]; return dict(plate=camn(n), g=g, gw=gw, sun=n['sun'], sky=sky_('s4', 's4_sky'))
def s5(D, f='ridge', W=2400):
    L = layers(D + f); z = dist(D + f); n = json.load(open(D + f + '.json')); g = [light(near_soft(L['sun'], .33, 3.4), 's5_s', 24, W), light(near_soft(L['sky'], .33, 3.4), 's5_k', 25, W)]; mask(L['a'], 's5_a', 22, W); lm = np.stack([L['l%d' % i].mean(-1) for i in range(3)], -1); gl = light(lm, 's5_l', 22, round(W * .75)); q = smooth(z, 400); packz(q / q.max(), 's5_q', 15); return dict(g=g, gl=gl, q=float(q.max()), tan=n['tan'], xs=n['xs'], d=n['d'], sun=n['sun'], sky=sky_('s5', 's5_sky', 2000, 900))
def air6(L, z): # the air between here and the wood
    h = 1 - np.exp(-np.minimum(z, 3e3) / 620.); h = np.where(z > 1e6, 0, h).astype('f4') * L['a']; h = cv2.GaussianBlur(h, (0, 0), .8)[..., None]
    L['sky'] = L['sky'] * (1 - h) + np.float32([.092, .118, .150]) * h; L['sun'] = L['sun'] * (1 - h) + np.float32([.066, .052, .040]) * h * .8; L['eve'] = L['eve'] * (1 - h) + np.float32([.076, .046, .026]) * h * .9; return L
MIST = dict(spring=(.0125, 2.3, .0034, 8.), summer=(.0042, 4.6, .0036, 13.), autumn=(.0145, 3.0, .0042, 8.), winter=(.0075, 4.6, .0045, 7.)) # morning: per metre at the grass, height; evening dust: the same
def tile(n=1024, seed=3, oct=6): # cloudy noise without a seam
    r = np.random.default_rng(seed); o = np.zeros((n, n), 'f4'); a = 1.
    for k in range(oct): s = 4 * 2 ** k; b = r.random((s, s)).astype('f4'); b = np.pad(b, 2, mode='wrap'); u = cv2.resize(b, None, fx=n // s, fy=n // s, interpolation=cv2.INTER_CUBIC)[2 * n // s:-2 * n // s, 2 * n // s:-2 * n // s]; o += a * u; a *= .55
    o -= o.min(); return o / o.max()
_N = {}
def mist(L, z, n, season, box=None): # breath of the field: lit by the low sun, cut into shafts by the crowns, gone by noon with that sun
    h, w = (n['h'], n['w']) if box else z.shape; _, e, d = rays(n, w, h); r1, h1, r2, h2 = MIST[season]
    if box: d = d[box[2]:box[3], box[0]:box[1]]
    A, B = _N.setdefault('a', tile(seed=5)), _N.setdefault('b', tile(seed=9, oct=5)); zz = np.where(z > 1e6, 1e5, z); q = lambda N, u, v: cv2.remap(N, (u * 1024 % 1024).astype('f4'), (v * 1024 % 1024).astype('f4'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); K = 20; sun = dict(spring=((-122., 17.), (1., .80, .56)), summer=((-126., 25.), (1., .86, .66)), autumn=((-116., 13.), (1., .74, .46)), winter=((-118., 10.), (1., .72, .50)))[season]; eve = dict(spring=((138., 11.), (1., .60, .32)), summer=((140., 12.), (1., .62, .34)), autumn=((136., 9.), (1., .54, .26)), winter=((134., 7.), (1., .50, .30)))[season]
    for key, (ang, col), rho, H, en in (('sun', sun, r1, h1, .78), ('eve', eve, r2, h2, .60)):
        a, el = np.radians(ang); s = np.array([np.sin(a) * np.cos(el), np.cos(a) * np.cos(el), np.sin(el)]); U = np.cross(s, [0, 0, 1.]); U /= np.linalg.norm(U); V = np.cross(U, s); T = np.ones(z.shape, 'f4'); I = np.zeros(z.shape, 'f4'); p = 0.
        for i in range(K):
            f = 520. * ((i + 1) / K) ** 2.4; t0 = np.minimum(p, zz); t1 = np.minimum(f, zz); ds = (t1 - t0).astype('f4'); m = (t0 + t1) * .5; X, Y, Z = (e[j] + d[..., j] * m for j in range(3)); b = q(A, X * .0062 + .1, Y * .0062); c = rho * np.exp(-np.maximum(Z, 0) / H) * np.clip(.25 + 2.1 * (b - .30), .08, 1.9) * np.clip((m - 13.) / 30., .06, 1.) ** 1.2; u = X * U[0] + Y * U[1]; v = X * V[0] + Y * V[1] + Z * V[2]; g = q(B, u * .021 + .37, v * .030 + .2); vis = .07 + .93 * np.clip((g - .42) / .12, 0, 1); k = 1 - np.exp(-c * ds); I += T * k * vis; T *= 1 - k; p = f
        L[key] = L[key] * T[..., None] + I[..., None] * np.float32(col) * en * (4.6 if season != 'winter' else 3.4) / 4.6 * 1.0
        if key == 'sun': j = (1 - T)[..., None] * .30; L['sky'] = L['sky'] * (1 - j) + np.float32([.150, .190, .235]) * j
    return L
def pull(x, m): # smooth picture for a hole, from its edge inwards
    w = (~m).astype('f4')[..., None]; A = [(x * w, w)]
    while min(A[-1][0].shape[:2]) > 3: a, b = A[-1]; A.append((cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).reshape((a.shape[0] + 1) // 2 if 0 else -1, max(1, round(a.shape[1] * .5)), 3), cv2.resize(b, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA).reshape(-1, max(1, round(a.shape[1] * .5)), 1)))
    y = A[-1][0] / np.maximum(A[-1][1], 1e-7)
    for a, b in A[-2::-1]: up = cv2.resize(y, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC).reshape(a.shape); c = np.minimum(b, 1); y = a + up * (1 - c)
    return y
def patch(x, left, src): # the last pixels: the mean of the clean ones around
    if left.any(): y, xx = np.where(left); a, b, c, e = max(0, y.min() - 90), y.max() + 91, max(0, xx.min() - 260), xx.max() + 261; q = pull(x[a:b, c:e].astype('f4'), ~src[a:b, c:e]); m = left[a:b, c:e]; x[a:b, c:e][m] = q[m]
def tidy(L, z, n, season, box=None): # what a still of the set would be retouched for
    H, W = n['h'], n['w']; _, e, d = rays(n, W, H); hz = int(np.argmin(np.abs(d[:, W // 2, 2])))
    if box: d = d[box[2]:box[3], box[0]:box[1]]; hz -= box[2]
    h, w = z.shape; P = e + d * np.where(z > 1e6, 0, z)[..., None]; rng = np.random.default_rng(4)
    if season == 'summer': return L # the wheat stands high enough to hide all that
    top = .75
    if not box: # the bare plate beyond the field: more field
        q = np.zeros((h, w), bool); q[hz - 5:hz + 13] = True; F = q & (((z > 180) & (z < 594) & (P[..., 2] < 3.4)) | ((np.arange(h)[:, None] > hz + 3) & (z > 594) & (z < 1e6))); F = F & (P[..., 2] < 6.); nn = cv2.GaussianBlur(rng.normal(1, 1, (h, w)).astype('f4'), (0, 0), 1.6, sigmaY=.6); nn = 1 + (nn - nn.mean()) / nn.std() * .10; near = (z > 100) & (z < 172) & (P[..., 2] < .8) & (np.abs(np.arange(h)[:, None] - hz - 17) < 6)
        for k in ('sun', 'eve', 'sky'): s = cv2.GaussianBlur((L[k] * near[..., None]).sum(0, keepdims=True).astype('f4'), (0, 0), 60, sigmaY=.01) / np.maximum(cv2.GaussianBlur(near.sum(0, keepdims=True).astype('f4'), (0, 0), 60, sigmaY=.01), 1e-3)[..., None]; L[k][F] = (np.broadcast_to(s, L[k].shape) * nn[..., None])[F]
        print('far plate', int(F.sum()), end=' ')
    Yk = [19, 20, 22, 24, 27, 30, 34, 38, 42, 46, 50, 53]; H1 = [.55, .56, .52, .60, .66, .71, .70, .66, .57, .46, .22, .1]; H2 = [1.04, 1.045, 1.055, 1.10, 1.15, 1.20, 1.20, 1.15, 1.05, .92, .83, .8]; rail = (np.abs(P[..., 0] + 3.25) < .085) & (P[..., 1] > 19.6) & (P[..., 1] < 52.5) & (P[..., 2] < 1.4) & (z < 1e6); rail = cv2.dilate(rail.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; grass = (P[..., 1] > 19.72) & (P[..., 2] < .75) & (P[..., 1] < 80) & (z < 1e6) & ~((P[..., 0] > 2.2) & (P[..., 1] > 24)); az = dict(sun=dict(spring=(-122., 17.), summer=(-126., 25.), autumn=(-116., 13.), winter=(-118., 10.))[season], eve=dict(spring=(138., 11.), summer=(140., 12.), autumn=(136., 9.), winter=(134., 7.))[season])
    for k, (a, el) in az.items(): # shadows of the rails that are gone
        a, el = np.radians(a), np.radians(el); s = np.array([np.sin(a) * np.cos(el), np.cos(a) * np.cos(el), np.sin(el)]); lam = (-3.25 - P[..., 0]) / s[0]; Qy, Qz = P[..., 1] + lam * s[1], P[..., 2] + lam * s[2]; r = .10 + .012 * np.maximum(lam, 0); m = grass & (lam > 0) & (Qy > 19.5) & (Qy < 53) & ((np.abs(Qz - np.interp(Qy, Yk, H1)) < r) | (np.abs(Qz - np.interp(Qy, Yk, H2)) < r)); m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; m &= grass; free = cv2.erode((grass & ~rail & (P[..., 2] < top)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; free &= ~m; free &= ~((cv2.dilate(cv2.morphologyEx(((P[..., 2] > .95) & (P[..., 1] > 21) & (z < 70) & (P[..., 0] < 2.)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((31, 31), np.uint8)) > 0) & (season == 'autumn')); left = m.copy(); q = n['w'] / 2400
        for s_ in (37, -37, 53, -53, 71, -71, 97, -97, 131, -131, 170, -170, 230, -230, 300, -300):
            s_ = int(s_ * q); f = np.roll(free, s_, 1) & (np.abs(np.roll(z, s_, 1) - z) < .16 * z); ok = left & f; L[k][ok] = np.roll(L[k], s_, 1)[ok]; left &= ~ok
            if not left.any(): break
        patch(L[k], left, free); print(k, 'shadow', int(m.sum()), 'left', int(left.sum()), end=' ')
    if season == 'winter' and not box: # snow over the open strip of the path
        x0, x1, y0, y1 = int(.690 * w), int(.806 * w), int(.6365 * h), int(.744 * h); S = {k: L[k][y0:y1, x0:x1].copy() for k in ('sun', 'eve', 'sky')}; lum = cv2.GaussianBlur(S['sky'].mean(-1), (0, 0), 1.2); m = lum < .55 * np.percentile(lum, 70); c, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); m = np.isin(lab, [i for i in range(1, c) if st[i, 4] > 260]); m = cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0; g = cv2.GaussianBlur(m.astype('f4'), (0, 0), 1.5)[..., None]
        for k in S: y = pull(S[k], m) * (1 + cv2.GaussianBlur(rng.normal(0, 1, m.shape).astype('f4'), (0, 0), 1.1)[..., None] * .035); L[k][y0:y1, x0:x1] = S[k] * (1 - g) + y * g
        print('path', int(m.sum()), end=' ')
    return L
def rails(L, z, n, box=None, season='spring'): # two side rails without posts hang in the air: grass grows there instead
    h, w = (n['h'], n['w']) if box else z.shape; _, e, d = rays(n, w, h)
    if box: d = d[box[2]:box[3], box[0]:box[1]]
    P = e + d * np.where(z > 1e6, 0, z)[..., None]; m = (np.abs(P[..., 0] + 3.25) < .075) & (P[..., 1] > 19.62) & (P[..., 1] < 52) & (z < 1e6) & (P[..., 2] < 2.2); m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; m &= P[..., 1] > 19.6; q = z.shape[1] / 2400 if not box else n['w'] / 2400; left = m.copy(); ker = lambda s: np.ones((s, s), np.uint8)
    if m.sum() < 4: return L
    if season == 'summer': # only what shines white through the ears
        lu = L['sky'].mean(-1); wo = (~m & (P[..., 1] > 19.7)).astype('f4'); me = cv2.GaussianBlur(lu * wo, (0, 0), 9) / np.maximum(cv2.GaussianBlur(wo, (0, 0), 9), 1e-3); m &= lu > 1.35 * me; left = m.copy(); free = ~(cv2.dilate(m.astype(np.uint8), ker(3)) > 0) & (P[..., 1] > 19.7) & (z < 1e6)
    else:
        core = cv2.morphologyEx(((P[..., 2] > .95) & (P[..., 1] > 21) & (z < 70) & (P[..., 0] < 2.) & ~m & (season == 'autumn')).astype(np.uint8), cv2.MORPH_OPEN, ker(5)); near = cv2.dilate(core, ker(45)) > 0; tall = near & (P[..., 2] > .28) & ~m; free = cv2.erode(((P[..., 1] > 19.72) & (P[..., 2] < .75) & (z < 1e6) & ~m).astype(np.uint8), ker(5)) > 0; free &= ~near; run = np.zeros(z.shape, int)
        for r in range(1, z.shape[0]): run[r] = np.where(m[r], run[r - 1] + 1, 0)
        ys, xs = np.where(m); src = np.clip(ys - 2 * run[ys, xs] + 1, 0, None); src2 = np.clip(src - 2, 0, None); ok = tall[src2, xs]; ys, xs, src2 = ys[ok], xs[ok], src2[ok] # a rail over a bale: the bale goes on
        for k in ('sun', 'eve', 'sky'): L[k][ys, xs] = L[k][src2, xs]
        left[ys, xs] = False
    for s in (31, -31, 47, -47, 64, -64, 90, -90, 120, -120, 160, -160, 210, -210, 270, -270):
        s = int(s * q) or 1; f = np.roll(free, s, 1); ok = left & f
        for k in L: L[k][ok] = np.roll(L[k], s, 1)[ok]
        left &= ~ok
        if not left.any(): break
    for k in ('sun', 'eve', 'sky'): patch(L[k], left, free)
    print('rails gone', int(m.sum()), 'left', int(left.sum())); return L
def s6(D, W=2400, pre='', only=None):
    r = json.load(open(W3 + 'meta.json')).get('s6', {}) if only else {}
    for k in only or ('spring', 'summer', 'autumn', 'winter'):
        z_ = dist(D + pre + k); n = json.load(open(D + pre + k + '.json')); L = mist(air6(rails(tidy(layers(D + pre + k), z_, n, k), z_, n, None, k), z_), z_, n, k); f = lambda x: near_soft(x, .74, 2.6 * L['a'].shape[1] / 2400); r[k] = dict(g=[light(f(L['sun']), f's6_{k}_s', 23, W), light(f(L['eve']), f's6_{k}_e', 24, W), light(f(L['sky']), f's6_{k}_k', 24, W)], gl=light(L['lamp'], f's6_{k}_l', 26, W // 2), gy=sky_(k, f's6_{k}_y')['g']); mask(L['a'], f's6_{k}_a', 24, W); r['plate'] = camn(n)
    r['saz'] = [-42, -42 + 84 * .8]; r['ev'] = {}
    for e in ('swing', 'ladder', 'chairs', 'scope', 'umbrella'):
        f = D + ('ev_' + e)
        if not (os.path.exists(f + '.exr') and os.path.exists(f + '.json')): continue
        L = layers(f)
        n = json.load(open(f + '.json')); w, h = n['w'], n['h']; b = n['box']; hh, ww = L['sun'].shape[:2]; x0, y0 = int(b[0] * w), int(b[2] * h)
        if 'eve' in L: z_ = dist(f); q_ = (x0, x0 + ww, h - y0 - hh, h - y0); L = mist(air6(rails(tidy(L, z_, n, 'spring', q_), z_, n, q_), z_), z_, n, 'spring', q_)
        bx = [x0 / w, (x0 + ww) / w, y0 / h, (y0 + hh) / h]; r['ev'][e] = dict(box=bx, g=[light(L['sun'], f's6_{e}_s', 22), light(L['eve'], f's6_{e}_e', 26), light(L['sky'], f's6_{e}_k', 23)]); mask(L['a'], f's6_{e}_a', 22)
    return r
def s7(D, S6, c=('c0', 'c1', 'c2'), b='bulb'):
    g = []
    for i, k in enumerate(c): L = layers(D + k); g.append([light(L['warm'], 's7_cw%d' % i, 20, None, 6.), light(L['sky'], 's7_ck%d' % i, 22, None, 6.)]); mask(L['a'], 's7_ca%d' % i, 20)
    B = layers(D + b); light(B['warm'], 's7_bw', 22); mask(B['a'], 's7_ba', 22); L = layers(S6); sk = L['sky']; gb = [light(cv2.GaussianBlur(sk, (0, 0), sk.shape[1] / 700), 's7_bg', 26, 900), light(np.maximum(cv2.GaussianBlur(L['lamp'], (0, 0), sk.shape[1] / 900), 0), 's7_bl', 24, 900, 6.)]; return dict(g=g, gb=gb, rect=[.05 / .40 + .018 / .40, (.027 + .045) / .48, .264 / .40, .325 / .48])
def s8(D, v='valley', w='wall', W=2400):
    from scipy.ndimage import distance_transform_edt as edt
    L = layers(D + v); z = dist(D + v); n = json.load(open(D + v + '.json')); g = [light(L['sky'], 's8_vk', 20, W), light(L['lamp'], 's8_vl', 18, W, 7.), light(L['street'], 's8_vs', 24, W // 2, 7.)]; mask(L['a'], 's8_va', 22, W); q = smooth(z, 300); packz(np.sqrt(q / q.max()), 's8_vq', 15); c = chans(D + v + '_z.exr'); i = [x for k, x in c.items() if k.startswith(('Object Index', 'IndexOB'))][0]; i = i.reshape(i.shape[0], i.shape[1], -1)[..., 0]; f = max(1, i.shape[1] // 1200); H_, W_ = i.shape[0] // f, i.shape[1] // f; i = i[:H_ * f, :W_ * f].reshape(H_, f, W_, f).max((1, 3)); d, ix = edt(i < 1.5, return_indices=True); r = i[ix[0], ix[1]]; r = np.where(d > 40, 128, r) / 255.; mask(r, 's8_vi', 6); P = dict(camn(n), g=g, q=float(q.max())); Dw = w if w[0] == '/' else D + w; L = layers(Dw); n = json.load(open(Dw + '.json')); lum = L['room'].max(-1); c = chans(Dw + '_z.exr'); i = [x for k, x in c.items() if k.startswith(('Object Index', 'IndexOB'))][0]; i = i.reshape(i.shape[0], i.shape[1], -1)[..., 0]; gl = np.abs(i - 5) < .5; ref = np.percentile(lum[gl], 70); m = np.clip((lum / ref - .80) / .14, 0, 1) * gl; m = cv2.GaussianBlur(m.astype('f4'), (0, 0), .8); mask(m, 's8_wm', 16); gw = [light(L['room'], 's8_wr', 20, W, 6.), light(L['sky'], 's8_wk', 20, W), light(L['porch'], 's8_wp', 22, W)]; mask(L['a'], 's8_wa', 20, W); C = camn(n); x, y, zz, ww, hh = n['win']; f_ = lambda a, b: (.5 + .5 * ((a - C['p'][0]) / (y - C['p'][1])) / C['tx'], .5 - .5 * ((b - C['p'][2]) / (y - C['p'][1])) / C['ty']); x0, y0 = f_(x - ww / 2, zz + hh / 2); x1, y1 = f_(x + ww / 2, zz - hh / 2); return dict(plate=P, wall=dict(g=gw, win=[x0, y0, x1 - x0, y1 - y0]))
if __name__ == '__main__':
    A = sys.argv[1:]; draft = 'draft' in A
    for k in A:
        if k == 'draft': continue
        r = dict(s3=lambda: s3('/tmp/', ['s3k0', 's3r1', 's3k1'], 800, 's3b', 's3f') if draft else s3(O + 's3/', ['r%d' % i for i in range(12) if os.path.exists(O + 's3/r%d.json' % i) and os.path.exists(O + 's3/r%d_z.exr' % i)]), s4=lambda: s4('/tmp/', 's4up', 's4cut', 's4wall', 640) if draft else s4(O + 's4/'), s5=lambda: s5('/tmp/', 's5', 700) if draft else s5(O + 's5/'), s6=lambda: s6('/tmp/', 900, 't6') if draft else s6(O + 's6b/'), s7=lambda: s7('/tmp/', '/tmp/t6spring', ('s7c0',), 's7b') if draft else s7(O + 's7/', O + 's6b/spring'), s8=lambda: s8('/tmp/', 's8', 's8b', 900) if draft else s8(O + 's8/'))[k](); meta(**{k: r}); print(k, 'ok', flush=True)
    report()
