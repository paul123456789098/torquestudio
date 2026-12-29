# first shot -> pictures and numbers for the page
from comp import *; from enc import *
import enc
TEALK = np.float32([.86, 1.0, 1.10])
def camn(n): M = np.array(n['cam']); t = n['sensor'] / 2 / n['lens']; return dict(R=[[float(q) for q in r] for r in M[:3, :3]], p=[float(q) for q in M[:3, 3]], tx=t, ty=t * n['h'] / n['w'])
def holo(path, name, w=None, mixf=None, lamp=True, crf=24, zf=2, lampw=.5, keep=None, sharp=0., pane=None, fix=None): # the house alone
    L = layers(path); z = dist(path); n = json.load(open(path + '.json')); fix and fix(L, z, n, path); O = np.array(n['obj']); h, W = z.shape; f = mixf or (lambda L: L['sky'] * 1.1 * TEALK + L['sun'] * 2. + L['fill'] * .35); d = dict(R=[[float(q) for q in r] for r in O[:3, :3]], p=[float(q) for q in O[:3, 3]], kind=1 if n['kind'] == 'ORTHO' else 0)
    if d['kind']: d['tx'] = n['ortho'] / 2; d['ty'] = d['tx'] * h / W
    else: t = n['sensor'] / 2 / n['lens']; d['tx'], d['ty'] = t, t * h / W
    if not d['kind']: # laths that stuck out past the porch posts
        xx, yy = np.meshgrid(((np.arange(W) + .5) / W * 2 - 1) * d['tx'], (1 - (np.arange(h) + .5) / h * 2) * d['ty']); P = np.stack([xx * z, yy * z, -z], -1) @ O[:3, :3].T + O[:3, 3]; bad = (np.abs(P[..., 0]) > 5.004) & (np.abs(P[..., 1] + 5.94) < .10) & (P[..., 2] < -.05) & (P[..., 2] > -1.1) & (z < 1e6); bad = cv2.dilate(bad.astype(np.uint8), np.ones((3, 3))) > 0; bad &= ~(cv2.erode(((~bad) & (L['a'] > .98)).astype(np.uint8), np.ones((3, 3))) > 0); z = np.where(bad, 1e10, z).astype('f4'); L['a'] = np.where(bad, 0, L['a']).astype('f4')
        for k_ in L: L[k_] = L[k_] if k_ == 'a' else np.where(bad[..., None], 0, L[k_]).astype('f4')
    bg = z > 1e6; q = np.where(bg, -1e9, -z if d['kind'] else 1 / np.maximum(z, 1e-3)); a = L['a']; lo, hi = float(q[~bg].min()), float(q[~bg].max()); lo -= (hi - lo) * .02; N = np.where(bg, 0, (q - lo) / (hi - lo) * .98 + .02).astype('f4')
    H2, W2 = h // zf * zf, W // zf * zf; S = N[:H2, :W2].reshape(H2 // zf, zf, W2 // zf, zf).max((1, 3)); A = a[:H2, :W2].reshape(H2 // zf, zf, W2 // zf, zf).max((1, 3)); g = cv2.dilate(S, np.ones((5, 5), np.uint8)); S = np.where((S < .01) & (A > .004), g, S); S = np.where(S < .01, 0, S)
    if keep is not None: # grass has no use for sharp distances: every blade would break off on its own, so all of it hangs on one pane
        c_ = chans(path + '_z.exr'); i_ = [v for q_, v in c_.items() if q_.startswith(('Object Index', 'IndexOB', 'Id'))][0]; i_ = i_.reshape(i_.shape[0], i_.shape[1], -1)[..., 0][:H2, :W2].reshape(H2 // zf, zf, W2 // zf, zf).max((1, 3)); own = np.abs(i_ - keep) < .5; own = cv2.dilate(cv2.morphologyEx(own.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((3, 3), np.uint8)) > 0; S = np.where(own, S, 0); g = cv2.dilate(S, np.ones((3, 3), np.uint8)); S = np.where(own & (S < .01), g, S); pl = (1 / pane[0] - lo) / (hi - lo) * .98 + .02; pl = round(pl * 4095) / 4095; low_ = np.arange(S.shape[0])[:, None] / S.shape[0] > pane[1]; S = np.where((S < .01) & low_, pl, S); d['pl'] = float(pl)
    packz(S, name + '_z'); d['q'] = [lo, hi]; X = f(L); X = np.maximum(X + sharp * (X - cv2.GaussianBlur(X, (0, 0), 1.1)), X * .4) if sharp else X; d['g'] = light(X, name, crf, w); mask(a, name + '_a', 24, w)
    if lamp and 'lamp' in L: d['gl'] = light(L['lamp'], name + '_l', crf + 4, round((w or W) * lampw))
    d['w'], d['h'] = W, h; return d
def smooth(z, a): # one over distance, filled where there is nothing, soft
    q = np.where(z > 1e6, 0, 1 / np.maximum(z, 1e-3)).astype('f4'); w = (q > 0).astype('f4'); q, w = [cv2.resize(x, (300, 164), interpolation=cv2.INTER_AREA) for x in (q, w)]; q, w = cv2.GaussianBlur(q, (0, 0), 1.6), cv2.GaussianBlur(w, (0, 0), 1.6); s = 3.
    for _ in range(8): bq, bw = cv2.GaussianBlur(q, (0, 0), s), cv2.GaussianBlur(w, (0, 0), s); k = np.clip(1 - w, 0, 1); q = q + k * bq * .999 * (bw > 1e-4) ; w = w + k * bw; s *= 1.5
    return q / np.maximum(w, 1e-6)
def plates(D='/home/claude/film/out/s1/', fr='front', bk='back', nr='near', mt='matte', W=2400, crf=22):
    F, B, N = layers(D + fr), layers(D + bk), layers(D + nr); zf, zb = dist(D + fr), dist(D + bk); n = json.load(open(D + fr + '.json')); c = camn(n); m = {}; sh = lambda x: np.maximum(x + .5 * (x - cv2.GaussianBlur(x, (0, 0), 1.0)), x * .4); c['g'] = [light(sh(F['sun']), 's1_fs', 13, W), light(sh(F['sky']), 's1_fk', 16, round(W * .75)), light(sh(B['sun']), 's1_bs', 14, W), light(sh(B['sky']), 's1_bk', 17, round(W * .75))]
    qf, qb = smooth(zf, 0), smooth(zb, 0); c['q'] = [float(qf.max()), float(qb.max())]; packz(qf / qf.max(), 's1_fq', 15); packz(np.sqrt(qb / qb.max()), 's1_bq', 15); mask(F['a'], 's1_fa', 24, W); mask(B['a'], 's1_ba', 24, W); nn = json.load(open(D + nr + '.json')); c2 = camn(nn); c2['g'] = [light(N['sun'], 's1_ns', 26, 1200), light(N['sky'], 's1_nk', 28, 800)]; mask(N['a'], 's1_na', 26, 1200); mm = json.load(open(D + mt + '.json')); t = cv2.imread(D + mt + '.png', -1)[..., 3].astype('f4') / 255; mask(t, 's1_mt', 14); return c, c2, dict(U=mm['U'], V=mm['V'], c=mm['c'], size=mm['size']), dict(sun=n['sun'], house=n['house'])
def skymap(name, sun, layers_, az, el, W, H, gain=.20, crf=20, sunC=(34., 15., 5.6), dome=None, **k):
    a = np.linspace(*az, W); e = np.linspace(el[1], el[0], H); im, _ = S.render(name, a, e, sun, layers_, sunC=sunC, steps=150, **k); im = np.maximum(pyoidn.denoise(np.ascontiguousarray(im), hdr=True), 0)
    if dome: t = np.clip((e - dome[0]) / (dome[1] - dome[0]), 0, 1); t = (t * t * (3 - 2 * t))[:, None, None]; q = cv2.GaussianBlur(im, (0, 0), 90) ; im = (im * (1 - t) + q * t).astype('f4')
    return dict(az=list(az), el=list(el), g=light(im * gain, name, crf, None, 6.))
if __name__ == '__main__':
    T = sys.argv[1] if len(sys.argv) > 1 else 'test'
    if T == 'test': c, c2, m, w = plates('/tmp/', 's1f', 's1b', 's1n', 's1m', 1600)
    else: c, c2, m, w = plates()
    D = '/home/claude/film/out/s1/'; D = D[:-1] + 'n/' if os.path.exists(D[:-1] + 'n/hu.json') else D; hs = {k: holo(D + k, 's1_' + k, crf=dict(h0=13, h30=15).get(k, 19), sharp=.7) for k in ('h0', 'h30', 'h50', 'h66', 'h80', 'h90', 'hu') if os.path.exists(D + k + '_z.exr') and os.path.exists(D + k + '.json')}
    sk = skymap('s1_sky', w['sun'], [S.L(8800, 9500, .42, .00030, 80e3, 14e3, 3.2e3, .6, .20, 12e3, 0, 0.)], (-52, 66), (-4, 84), 2000, 1500, dome=(44., 66.)); meta(s1=dict(plate=c, near=c2, matte=m, sky=sk, holo=hs, **w)); report()
