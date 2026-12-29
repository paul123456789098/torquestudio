# the house as shapes plus photographs of it from the way it flies. every face also knows its own colour for places no picture saw
from comp import *; from enc import *
import pickle, zlib, struct
from scipy.spatial import cKDTree
REC = pickle.load(open('/home/claude/film/out/house.pkl', 'rb')); SKIP = ('curtain', 'inner', 'mortar')
def boxes_(k): v = [q for q in REC[k] if q[0] == 'box']; return [np.concatenate([q[i] for q in v]) for i in (1, 2, 3)] if v else [np.zeros((0, 3)), np.zeros((0, 3)), np.zeros((0, 3, 3))]
def shape():
    C, S, Q, V, F = [], [], [], [], []; nv = 0
    for k in REC:
        if k in SKIP: continue
        c, s, q = boxes_(k)
        if k == 'shingles': # courses laid flat: two slopes and the porch
            ax = np.argmin(s, 1); n = q[np.arange(len(q)), :, ax]; n *= np.sign(n[:, 2:3] + 1e-9); cap = s[:, 1] < .3; c0, s0, q0 = c[cap], s[cap], q[cap]
            for sel in ((n[:, 1] < -.5) & ~cap, (n[:, 1] > .5) & ~cap, (np.abs(n[:, 1]) < .5) & ~cap):
                m = n[sel].mean(0); m /= np.linalg.norm(m); e1 = np.array([1., 0, 0]); e2 = np.cross(m, e1); cs = np.array([[a, b, d] for a in (-.5, .5) for b in (-.5, .5) for d in (-.5, .5)]); P = (np.einsum('nij,kj->nki', q[sel], cs) * 1. if False else np.einsum('nij,nkj->nki', q[sel], cs[None] * s[sel][:, None])) + c[sel][:, None]; P = P.reshape(-1, 3); a, b, d = P @ e1, P @ e2, P @ m; a0, a1 = np.percentile(a, .6), np.percentile(a, 99.4); b0, b1 = b.min() + .01, b.max() - .01; d1 = np.percentile(d, 82); th = .035
                if abs(m[1]) > .5: th = .10; top = b.max() if (e2 * 1.)[2] > 0 else b.min(); ext = .16; b0, b1 = (b0, b1 + ext) if e2[2] > 0 else (b0 - ext, b1) # the slopes meet under the ridge
                c0 = np.r_[c0, [e1 * (a0 + a1) / 2 + e2 * (b0 + b1) / 2 + m * (d1 - th / 2)]]; s0 = np.r_[s0, [[a1 - a0, b1 - b0, th]]]; q0 = np.r_[q0, [np.stack([e1, e2, m], 1)]]
            c, s, q = c0, s0, q0
        if k == 'shutter': # slats behind one another make a panel
            sl = (s[:, 1] < .01); c1, s1, q1 = c[sl], s[sl], q[sl]; key = np.round(c1[:, :2], 1); out = []
            for u in np.unique(key, axis=0):
                i = np.where((key == u).all(1))[0]; i = i[np.argsort(c1[i, 2])]; z = c1[i, 2]; cut = np.r_[0, np.where(np.diff(z) > .09)[0] + 1, len(i)]
                for a, b in zip(cut[:-1], cut[1:]): j = i[a:b]; R0 = q1[j[0]]; ex = R0[:, 0]; ey = np.cross([0, 0, 1.], ex); out.append((np.r_[c1[j].mean(0)[:2], (z[a] + z[b - 1]) / 2], (s1[j[0], 0], .018, z[b - 1] - z[a] + .04), np.stack([ex, ey, [0, 0, 1.]], 1)))
            c, s, q = np.r_[c[~sl], [o[0] for o in out]], np.r_[s[~sl], [o[1] for o in out]], np.r_[q[~sl], [o[2] for o in out]]
        C.append(c); S.append(s); Q.append(q)
        for r in REC[k]:
            if r[0] == 'raw': V.append(r[1]); F += [[a + nv for a in f] for f in r[2]]; nv += len(r[1])
    return np.concatenate(C), np.concatenate(S), np.concatenate(Q), np.concatenate(V), F
C, S, Q, V, F = shape(); RT, RI = np.unique(Q.reshape(-1, 9).round(4), axis=0, return_inverse=True); RI = RI.ravel(); print('boxes', len(C), 'turned', len(RT), 'points', len(V), 'faces', len(F))
# normals of the bent pieces
T3 = np.array([[f[0], f[i], f[i + 1]] for f in F for i in range(1, len(f) - 1) if len({f[0], f[i], f[i + 1]}) == 3]); fn = np.cross(V[T3[:, 1]] - V[T3[:, 0]], V[T3[:, 2]] - V[T3[:, 0]]); VN = np.zeros_like(V); [np.add.at(VN, T3[:, i], fn) for i in range(3)]; VN /= np.maximum(np.linalg.norm(VN, axis=1), 1e-9)[:, None]
AX = [(a, sg) for a in range(3) for sg in (-1, 1)] # order of the six faces on the page as well
def ridge(X, z, O, ort, tx, ty): # daylight that leaks between the caps of the ridge is stopped
    h, w = z.shape; xx, yy = np.meshgrid(((np.arange(w) + .5) / w * 2 - 1) * tx, (1 - (np.arange(h) + .5) / h * 2) * ty); d = np.where(z > 1e6, 0, z); P = (np.stack([xx * (1 if ort else d), yy * (1 if ort else d), -d], -1) @ O[:3, :3].T + O[:3, 3]).astype('f4'); m = (z < 1e6) & (np.abs(P[..., 1]) < .42) & (P[..., 2] > 8.42) & (P[..., 2] < 9.03) & (np.abs(P[..., 0]) < 5.5)
    if m.sum() < 50: return X
    q = max(5, int(.16 / (2 * tx * (1 if ort else float(np.median(z[m]))) / w)) | 1); l = X.mean(-1); r = cv2.erode(cv2.GaussianBlur(l, (0, 0), .7), np.ones((q, q), np.uint8)); r = cv2.GaussianBlur(cv2.dilate(r, np.ones((q, q), np.uint8)), (0, 0), 1.5); k = np.where(m & (l > r * 1.25 + 1e-4), r * 1.1 / np.maximum(l, 1e-5), 1.).astype('f4'); return X * cv2.GaussianBlur(k, (0, 0), .6)[..., None]
def views(paths, mixf): # what a picture is made of, before it is packed
    for p in paths: L = layers(p); z = dist(p); n = json.load(open(p + '.json')); O = np.array(n['obj']); h, w = z.shape; ort = n['kind'] == 'ORTHO'; tx = n['ortho'] / 2 if ort else n['sensor'] / 2 / n['lens']; yield p, L, ridge(mixf(L).astype('f4'), z, O, ort, tx, tx * h / w), z, O[:3, :3], O[:3, 3], ort, tx, tx * h / w
def colours(paths, mixf): # the average look of every face and point
    n = len(C); P, N = [], []
    for a, sg in AX:
        u, v = (a + 1) % 3, (a + 2) % 3
        for su, sv in ((0, 0), (-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3)): l = np.zeros((n, 3)); l[:, a] = sg * (S[:, a] / 2 + .002); l[:, u] = su * S[:, u]; l[:, v] = sv * S[:, v]; P.append(np.einsum('nij,nj->ni', Q, l) + C); N.append(Q[:, :, a] * sg)
    P = np.concatenate(P + [V + VN * .003]); N = np.concatenate(N + [VN]); A = np.zeros((len(P), 3)); W = np.zeros(len(P))
    for p, L, X, z, R, e, ort, tx, ty in views(paths, mixf):
        c = (P - e) @ R; w = -c[:, 2]; d = np.where(ort, 1, w); x, y = c[:, 0] / d / tx, c[:, 1] / d / ty; H, K = z.shape; i, j = ((.5 + .5 * x) * K).astype(int), ((.5 - .5 * y) * H).astype(int); ok = (np.abs(x) < .995) & (np.abs(y) < .995); i, j = np.clip(i, 0, K - 1), np.clip(j, 0, H - 1); dr = (np.broadcast_to(R[:, 2], P.shape) if ort else (e - P) / np.linalg.norm(e - P, axis=1)[:, None]); f = np.abs((N * dr).sum(1)); ok &= (f > .05) & (np.abs(z[j, i] - w) < .035); q = np.where(ok, np.maximum(f, 0) ** 1.5, 0); A += X[j, i] * q[:, None]; W += q
    k = len(C); a, w = A[:6 * 5 * k].reshape(6, 5, k, 3).sum(1), W[:6 * 5 * k].reshape(6, 5, k).sum(1); av, wv = A[6 * 5 * k:], W[6 * 5 * k:]; seen = w > .02; col = a / np.maximum(w, 1e-6)[..., None]; cv = av / np.maximum(wv, 1e-6)[:, None]; print('faces seen', round(float(seen.mean()), 3), 'points seen', round(float((wv > .02).mean()), 3))
    for g in range(6): # a face nobody saw looks like its nearest neighbour turned the same way, a little darker
        nn = Q[:, :, AX[g][0]] * AX[g][1]; ok = seen[g]
        if ok.sum() > 10: t = cKDTree(np.c_[C[ok], nn[ok] * 6]); _, i = t.query(np.c_[C[~ok], nn[~ok] * 6]); col[g][~ok] = col[g][ok][i] * .7
    ok = wv > .02; t = cKDTree(np.c_[V[ok], VN[ok] * 2]); _, i = t.query(np.c_[V[~ok], VN[~ok] * 2]); cv[~ok] = cv[ok][i] * .75; return np.concatenate([col.transpose(1, 0, 2).reshape(-1, 3), cv]) # box by box six faces, then points
def geometry(name): # little endian: counts, turns, centres, sizes, which turn, points, faces
    q = lambda x: np.round((np.asarray(x) + 8) / 24 * 65535).astype(np.uint16); f4 = [f for f in F if len(f) == 4]; f3 = [f for f in F if len(f) == 3]; d4, d3 = np.array(f4), np.array(f3) if f3 else np.zeros((0, 3), int); delta = lambda a: np.diff(np.r_[0, a.ravel()]).astype(np.int16)
    b = struct.pack('<6I', len(C), len(RT), len(V), len(d4), len(d3), 0) + np.round(RT * 32767).astype(np.int16).tobytes() + b''.join(q(C)[:, i].tobytes() for i in range(3)) + b''.join(np.round(S[:, i] / 12 * 65535).astype(np.uint16).tobytes() for i in range(3)) + RI.astype(np.uint16).tobytes() + b''.join(q(V)[:, i].tobytes() for i in range(3)) + delta(d4).tobytes() + delta(d3).tobytes(); co = zlib.compressobj(9, zlib.DEFLATED, -15); o = co.compress(b) + co.flush(); open(W3 + name + '.z', 'wb').write(struct.pack('<4H', 0, 0, 0, 0)[:0] + o); SZ[name] = len(o)
def tints(col, name): # one byte a channel, on the same curve as the pictures
    g = 4. / max(float(np.percentile(col, 99.9)), 1e-5); b = u8(code(col * g)); co = zlib.compressobj(9, zlib.DEFLATED, -15); o = co.compress(b''.join(b[:, i].tobytes() for i in range(3))) + co.flush(); open(W3 + name + '.z', 'wb').write(o); SZ[name] = len(o); return round(1 / g, 7)
def fill(X, a): # what lies past the edge goes on in the colour of the edge
    h, w = a.shape; E = cv2.erode((a > .985).astype(np.uint8), np.ones((3, 3), np.uint8)).astype('f4'); XE = X * E[..., None]; f, g = XE.copy(), E.copy()
    for s in (1.2, 2.5, 5, 10, 20, 40, 80, 160):
        q = max(1, int(s / 3)); r = (lambda x: cv2.resize(cv2.GaussianBlur(cv2.resize(x, (w // q, h // q), interpolation=cv2.INTER_AREA), (0, 0), s / q), (w, h), interpolation=cv2.INTER_LINEAR)) if q > 1 else (lambda x: cv2.GaussianBlur(x, (0, 0), s)); bf, bg = r(XE), r(E); k = np.clip(1 - g, 0, 1) * (bg > 2e-4); f += (bf / np.maximum(bg, 1e-5)[..., None]) * k[..., None]; g += k
    return f
def pictures(paths, names, mixf, crf, lamp, sharp=.6):
    o = {}
    for (p, L, X, z, R, e, ort, tx, ty), nm in zip(views(paths, mixf), names):
        X = np.maximum(X + sharp * (X - cv2.GaussianBlur(X, (0, 0), 1.1)), X * .4); k = os.path.basename(p); d = dict(R=[[float(q) for q in r] for r in R], p=[float(q) for q in e], kind=int(ort), tx=float(tx), ty=float(ty), g=light(fill(X, L['a']), nm, crf(k) if callable(crf) else crf))
        if lamp: d['gl'] = light(fill(L['lamp'], L['a']), nm + '_l', 24, round(z.shape[1] * .6))
        o[k] = d
    return o
if __name__ == '__main__':
    TEALK = np.float32([.80, .97, 1.12]); import re; src = open('/home/claude/film/lab/pack1.py').read(); m = re.search(r'TEALK = (np\.[^\n;]+)', src); TEALK = eval(m.group(1)) if m else TEALK; print('teal', TEALK); A = sys.argv[1:] or ['s1', 's2']; geometry('house'); d = json.load(open(W3 + 'meta.json')); only = 'tint' in A
    if 's1' in A: D = '/home/claude/film/out/s1n/'; ks = ['h0', 'h30', 'h50', 'h66', 'h80', 'h90', 'hu']; f = lambda L: L['sky'] * 1.1 * TEALK + L['sun'] * 2. + L['fill'] * .35; d['s1']['holo'] = d['s1']['holo'] if only else pictures([D + k for k in ks], ['s1_' + k for k in ks], f, lambda k: dict(h0=13, h30=15).get(k, 19), True, .7); d['s1']['tint'] = tints(colours([D + k for k in ks], f), 's1_tint')
    if 's2' in A: ks = ['top', 'l', 'r', 'u', 'd']; E = [next(q for q in ('/home/claude/film/out/s2/', '/home/claude/film/out/s2h/', '/home/claude/film/out/s2d/') if os.path.exists(q + k + '.json')) + k for k in ks]; print(E); f = lambda L: L['sky'] * .8 + L['sun'] * 1.35 + L['lamp'] * .5; d['s2']['holo'] = d['s2']['holo'] if only else pictures(E, ['s2_' + k for k in ks], f, 19, False, .6); d['s2']['tint'] = tints(colours(E, f), 's2_tint')
    json.dump(d, open(W3 + 'meta.json', 'w')); report()
