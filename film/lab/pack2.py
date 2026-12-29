# the farm from above -> pictures for the page
from comp import *; from enc import *; from pack1 import holo
sys.path.insert(0, '/home/claude/film/bl'); import s2map as mp
def edges(sun, sky, hgt, K, OFF): # the render set crops down in squares. every row gets an end of its own, tufts break the hem of the meadow; not a pixel is stretched
    h, w = hgt.shape; M = cv2.imread('/home/claude/film/tex/s2map.png', 0); g = np.random.default_rng(4); y = np.arange(h, dtype='f4')
    H1 = h - int(round(OFF * K)); L = cv2.resize(M, (w, H1), interpolation=cv2.INTER_NEAREST); y0 = h - H1; P = .75 * K; dy = np.zeros((h, w), 'f4')
    for r in range(int(w / P) + 1):
        a, b = int(round(r * P)), min(w, int(round((r + 1) * P)))
        if a >= w: break
        c = L[:, min(w - 1, (a + b) // 2)]; t = np.flatnonzero((c[1:] == mp.ALF) != (c[:-1] == mp.ALF)) + 1
        for q in t:
            o = c[min(H1 - 1, q + 6)] if c[max(0, q - 6)] == mp.ALF else c[max(0, q - 6)]
            if o not in (mp.WILD, mp.TRACK) or q > 158 * K: continue # the stone wall stands past that
            Y = q + y0; inn = 1 if c[min(H1 - 1, q + 6)] == mp.ALF else -1; d = (y - Y) * inn / K; f = np.clip(1 - d / 1.9, 0, 1); f = np.where(d > 0, f * f * (3 - 2 * f), d > -g.uniform(.34, .60)); v = g.uniform(-.36, .36) * K
            i = np.flatnonzero(f > 0); tall = hgt[max(0, Y - 20):Y + 20, a:b].max()
            if tall < 1.3: dy[i[0]:i[-1] + 1, a:b] += (f[i[0]:i[-1] + 1] * v)[:, None]
    x = np.arange(w, dtype='f4'); o = [np.empty_like(q) for q in (sun, sky, hgt)]
    for i0 in range(0, h, 1024): i1 = min(h, i0 + 1024); mx = np.repeat(x[None], i1 - i0, 0); my = y[i0:i1, None] + dy[i0:i1]; [np.copyto(q[i0:i1], cv2.remap(p, mx, my, cv2.INTER_CUBIC if p.ndim == 3 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)) if h < 32000 else None for p, q in zip((sun, sky, hgt), o)]
    sun, sky, hgt = o; del dy
    e = ((L[1:] == mp.HAY) != (L[:-1] == mp.HAY)); by, bx = np.nonzero(e); band = np.zeros((H1, w), np.uint8); band[by, bx] = 1; band = cv2.dilate(band, np.ones((int(2.3 * K) | 1, 3), np.uint8)); ys = np.flatnonzero(band.any(1)); A, B = ys[0], ys[-1] + 1; hh = B - A
    def ns(f): q = g.normal(0, 1, (int(hh / K * f) + 4, int(w / K * f) + 4)).astype('f4'); q = cv2.resize(q, (w, hh), interpolation=cv2.INTER_CUBIC); return q / q.std()
    n1 = ns(1.3) * .75 + ns(3.2) * .5 + ns(8.) * .2; bd = band[A:B].astype('f4')
    for sg, sh in ((1, .58), (-1, -.52)):
        m = cv2.GaussianBlur(((sg * n1 > .22) * bd).astype('f4'), (0, 0), .8); k = int(round(sh * K)); a0 = A + y0
        for q in (sun, sky, hgt): c = q[a0 + k:a0 + k + hh]; mm = m[..., None] if q.ndim == 3 else m; q[a0:a0 + hh] = q[a0:a0 + hh] * (1 - mm) + c.copy() * mm
    # crowns: one calm height for a tree, none for the ground beside it
    t = (hgt > 1.0).astype('f4'); t = cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); t = cv2.morphologyEx(t, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))); s1 = .30 * K; hi = (hgt > .8) * t; w1 = cv2.GaussianBlur(hi, (0, 0), s1); v1 = cv2.GaussianBlur(hgt * hi, (0, 0), s1) / np.maximum(w1, 1e-3); t2 = np.clip((cv2.GaussianBlur(t, (0, 0), 1.2) - .35) / .3, 0, 1); corn = np.zeros((h, 1), 'f4'); corn[int((87 + OFF) * K):int((119 + OFF) * K)] = 1; hgt = hgt * (1 - t2) + v1 * t2; return sun, sky, hgt
def run(D, W, crf=20, HM=36.08):
    K = W / 66.; OFF = HM; TH = int(round((200 + OFF) * K)); PC = ['p-1', 'p0', 'p1', 'p2', 'p3', 'p4', 'p4.543']; sun = np.zeros((TH, W, 3), 'f4'); sky = np.zeros_like(sun); hgt = np.zeros((TH, W), 'f4'); wt = np.zeros((TH, 1, 1), 'f4')
    PC = [p for p in PC if os.path.exists(D + p + '.json')]; RAW = '/home/claude/film/cache/s2raw.npz'
    if W == 2400 and os.path.exists(RAW): z_ = np.load(RAW); sun, sky, hgt = [z_[q].astype('f4') for q in ('sun', 'sky', 'hgt')]
    else:
        for p in PC:
            L = layers(D + p); z = dist(D + p); i = float(p[1:]); y0 = int(round((i * HM + OFF) * K)); h = L['sun'].shape[0]; n = min(h, TH - y0); ed = np.minimum(np.arange(n) + 1, n - np.arange(n)); w = np.clip(ed / 6., .001, 1)[:, None, None].astype('f4'); sun[y0:y0 + n] += L['sun'][:n] * w; sky[y0:y0 + n] += L['sky'][:n] * w; hgt[y0:y0 + n] += (60. - np.minimum(z[:n], 61.)) * w[..., 0]; wt[y0:y0 + n] += w
        wt = np.maximum(wt, 1e-3); sun /= wt; sky /= wt; hgt /= wt[..., 0]
    sun, sky, hgt = edges(sun, sky, hgt, K, OFF); sh = lambda q: np.maximum(q + .45 * (q - cv2.GaussianBlur(q, (0, 0), 1.0)), q * .5); sun = sh(sun); d = dict(W=66., L=200. + OFF, off=OFF, px=K, rows=[]); gs = 4. / np.percentile(sun.max(-1), 99.9); gk = 4. / np.percentile(sky.max(-1), 99.9); n = 7; r = TH / n
    for i in range(n): a, b = int(round(i * r)), int(round((i + 1) * r)); SZ['s2_g%d' % i] = avif(u8(code(sun[a:b] * gs)), W3 + 's2_g%d.avif' % i, crf); d['rows'].append([a, b])
    k2 = size(sky, round(W * .66)); H2 = k2.shape[0]; d['rows2'] = []; d['W2'] = k2.shape[1]; d['H2'] = H2
    for i in range(3): a, b = round(H2 * i / 3), round(H2 * (i + 1) / 3); SZ['s2_k%d' % i] = avif(u8(code(k2[a:b] * gk)), W3 + 's2_k%d.avif' % i, crf + 2); d['rows2'].append([a, b])
    d['TH'], d['TW'] = TH, W; d['g'] = [1 / float(gs), 1 / float(gk)]; hq = size(hgt, 1200 if W > 1200 else W); d['hs'] = 14.5; q = np.sqrt(np.clip(hq + .25, 0, 14.5) / 14.5); d['rowsh'] = []; d['HW'], d['HH'] = q.shape[1], q.shape[0]
    for i in range(2): a, b = round(q.shape[0] * i / 2), round(q.shape[0] * (i + 1) / 2); SZ['s2_h%d' % i] = avif(u8(q[a:b]), W3 + 's2_h%d.avif' % i, 12); d['rowsh'].append([a, b])
    lo = cv2.resize(cv2.dilate(q, np.ones((3, 3))), (132, 472), interpolation=cv2.INTER_AREA); lo = np.maximum(lo, cv2.resize(cv2.dilate(q, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(15 * q.shape[1] / 66),) * 2)), (132, 472), interpolation=cv2.INTER_NEAREST)); packz(lo, 's2_hm'); ids = np.zeros((TH, W), 'f4')
    for p in PC:
        c = chans(D + p + '_z.exr'); k = [v for q_, v in c.items() if q_.startswith(('Object Index', 'IndexOB', 'Id'))]
        if k: a = k[0].reshape(k[0].shape[0], k[0].shape[1], -1)[..., 0]; y0 = int(round((float(p[1:]) * HM + OFF) * K)); n_ = min(a.shape[0], TH - y0); ids[y0:y0 + n_] = np.maximum(ids[y0:y0 + n_], (np.abs(a[:n_] - 3) < .5))
    a, b = int((114 + OFF) * K), int((154 + OFF) * K); mask(cv2.GaussianBlur(ids[a:b], (0, 0), .7), 's2_wa', 22); d['wa'] = [114., 154.]; print('water', ids.mean())
    st = layers(D + 'stub'); n = json.load(open(D + 'stub.json')); d['stub'] = [66. * n['w'] / 2400 if n['w'] > 1200 else 66 * n['w'] / 2400 * 1., n['hm']]; d['gst'] = [light(st['sun'], 's2_sg', 22), light(st['sky'], 's2_sk', 24)]; json.load(open('/home/claude/film/tex/s2sol.json')); d['sol'] = json.load(open('/home/claude/film/tex/s2sol.json')); n = json.load(open(D + 'p0.json')); d['sun'] = n['dir']; d['holo'] = {}
    for k in ('top', 'l', 'r', 'u', 'd'):
        E = D if os.path.exists(D + k + '.json') else '/home/claude/film/out/s2d/'
        if os.path.exists(E + k + '.json'): d['holo'][k] = holo(E + k, 's2_' + k, mixf=lambda L: L['sky'] * .8 + L['sun'] * 1.35 + L['lamp'] * .5, lamp=False, crf=19, sharp=.6)
    mm = json.load(open(D + 'matte.json')); mask(cv2.imread(D + 'matte.png', -1)[..., 3].astype('f4') / 255, 's2_mt', 14); d['matte'] = mm; return d
def hol(D):
    m = json.load(open(W3 + 'meta.json')); d = m['s2']; d['holo'] = {}
    for k in ('top', 'l', 'r', 'u', 'd'):
        E = D if os.path.exists(D + k + '.json') else '/home/claude/film/out/s2d/'; d['holo'][k] = holo(E + k, 's2_' + k, mixf=lambda L: L['sky'] * .8 + L['sun'] * 1.35 + L['lamp'] * .5, lamp=False, crf=19, sharp=.6)
    meta(s2=d); report()
if __name__ == '__main__' and sys.argv[1:] == ['holo']: hol('/home/claude/film/out/s2/')
elif __name__ == '__main__': T = sys.argv[1] if len(sys.argv) > 1 else 'draft'; d = run('/home/claude/film/out/s2d/', 600) if T == 'draft' else run('/home/claude/film/out/s2/', 2400, 29); meta(s2=d); report()
