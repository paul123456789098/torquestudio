# the farm from above -> pictures for the page
from comp import *; from enc import *; from pack1 import holo
sys.path.insert(0, '/home/claude/film/bl'); import s2map as mp
def run(D, W, crf=20, HM=36.08):
    K = W / 66.; OFF = HM; TH = int(round((200 + OFF) * K)); PC = ['p-1', 'p0', 'p1', 'p2', 'p3', 'p4', 'p4.543']; sun = np.zeros((TH, W, 3), 'f4'); sky = np.zeros_like(sun); hgt = np.zeros((TH, W), 'f4'); wt = np.zeros((TH, 1, 1), 'f4')
    for p in PC:
        L = layers(D + p); z = dist(D + p); i = float(p[1:]); y0 = int(round((i * HM + OFF) * K)); h = L['sun'].shape[0]; n = min(h, TH - y0); ed = np.minimum(np.arange(n) + 1, n - np.arange(n)); w = np.clip(ed / 6., .001, 1)[:, None, None].astype('f4'); sun[y0:y0 + n] += L['sun'][:n] * w; sky[y0:y0 + n] += L['sky'][:n] * w; hgt[y0:y0 + n] += (60. - np.minimum(z[:n], 61.)) * w[..., 0]; wt[y0:y0 + n] += w
    wt = np.maximum(wt, 1e-3); sun /= wt; sky /= wt; hgt /= wt[..., 0]; d = dict(W=66., L=200. + OFF, off=OFF, px=K, rows=[]); gs = 4. / np.percentile(sun.max(-1), 99.9); gk = 4. / np.percentile(sky.max(-1), 99.9); n = 7; r = TH / n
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
        if os.path.exists(D + k + '.json'): d['holo'][k] = holo(D + k, 's2_' + k, mixf=lambda L: L['sky'] * .8 + L['sun'] * 1.35 + L['lamp'] * .5, lamp=False)
    mm = json.load(open(D + 'matte.json')); mask(cv2.imread(D + 'matte.png', -1)[..., 3].astype('f4') / 255, 's2_mt', 14); d['matte'] = mm; return d
if __name__ == '__main__': T = sys.argv[1] if len(sys.argv) > 1 else 'draft'; d = run('/home/claude/film/out/s2d/', 600) if T == 'draft' else run('/home/claude/film/out/s2/', 2400); meta(s2=d); report()
