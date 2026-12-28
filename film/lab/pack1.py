# first shot -> pictures and numbers for the page
from comp import *; from enc import *
import enc
TEALK = np.float32([.86, 1.0, 1.10])
def camn(n): M = np.array(n['cam']); t = n['sensor'] / 2 / n['lens']; return dict(R=[[float(q) for q in r] for r in M[:3, :3]], p=[float(q) for q in M[:3, 3]], tx=t, ty=t * n['h'] / n['w'])
def holo(path, name, w=None, mixf=None, lamp=True, crf=24, zf=2, lampw=.5): # the house alone
    L = layers(path); z = dist(path); n = json.load(open(path + '.json')); O = np.array(n['obj']); h, W = z.shape; f = mixf or (lambda L: L['sky'] * 1.1 * TEALK + L['sun'] * 2. + L['fill'] * .35); d = dict(R=[[float(q) for q in r] for r in O[:3, :3]], p=[float(q) for q in O[:3, 3]], kind=1 if n['kind'] == 'ORTHO' else 0)
    if d['kind']: d['tx'] = n['ortho'] / 2; d['ty'] = d['tx'] * h / W
    else: t = n['sensor'] / 2 / n['lens']; d['tx'], d['ty'] = t, t * h / W
    bg = z > 1e6; q = np.where(bg, -1e9, -z if d['kind'] else 1 / np.maximum(z, 1e-3)); a = L['a']; lo, hi = float(q[~bg].min()), float(q[~bg].max()); lo -= (hi - lo) * .02; N = np.where(bg, 0, (q - lo) / (hi - lo) * .98 + .02).astype('f4')
    H2, W2 = h // zf * zf, W // zf * zf; S = N[:H2, :W2].reshape(H2 // zf, zf, W2 // zf, zf).max((1, 3)); A = a[:H2, :W2].reshape(H2 // zf, zf, W2 // zf, zf).max((1, 3)); g = cv2.dilate(S, np.ones((5, 5), np.uint8)); S = np.where((S < .01) & (A > .004), g, S); S = np.where(S < .01, 0, S); packz(S, name + '_z'); d['q'] = [lo, hi]; d['g'] = light(f(L), name, crf, w); mask(a, name + '_a', 24, w)
    if lamp and 'lamp' in L: d['gl'] = light(L['lamp'], name + '_l', crf + 4, round((w or W) * lampw))
    d['w'], d['h'] = W, h; return d
def plates(D='/home/claude/film/out/s1/', fr='front', bk='back', nr='near', mt='matte', W=2400, crf=22):
    F, B, N = layers(D + fr), layers(D + bk), layers(D + nr); zf, zb = dist(D + fr), dist(D + bk); n = json.load(open(D + fr + '.json')); c = camn(n); m = {}; c['g'] = [light(F['sun'], 's1_fs', crf, W), light(F['sky'], 's1_fk', crf + 2, round(W * .75)), light(B['sun'], 's1_bs', crf, W, spd=5), light(B['sky'], 's1_bk', crf + 2, round(W * .75))]
    def smooth(z, a): # one over distance, filled where there is nothing, soft
        q = np.where(z > 1e6, 0, 1 / np.maximum(z, 1e-3)).astype('f4'); w = (q > 0).astype('f4'); q, w = [cv2.resize(x, (300, 164), interpolation=cv2.INTER_AREA) for x in (q, w)]; s = 3.
        for _ in range(8): bq, bw = cv2.GaussianBlur(q, (0, 0), s), cv2.GaussianBlur(w, (0, 0), s); k = np.clip(1 - w, 0, 1); q = q + k * bq * .999 * (bw > 1e-4) ; w = w + k * bw; s *= 1.5
        return q / np.maximum(w, 1e-6)
    qf, qb = smooth(zf, 0), smooth(zb, 0); c['q'] = [float(qf.max()), float(qb.max())]; packz(qf / qf.max(), 's1_fq'); packz(np.sqrt(qb / qb.max()), 's1_bq'); mask(F['a'], 's1_fa', 24, W); mask(B['a'], 's1_ba', 24, W); nn = json.load(open(D + nr + '.json')); c2 = camn(nn); c2['g'] = [light(N['sun'], 's1_ns', 26, 1200), light(N['sky'], 's1_nk', 28, 800)]; mask(N['a'], 's1_na', 26, 1200); mm = json.load(open(D + mt + '.json')); t = cv2.imread(D + mt + '.png', -1)[..., 3].astype('f4') / 255; mask(t, 's1_mt', 14); return c, c2, dict(U=mm['U'], V=mm['V'], c=mm['c'], size=mm['size']), dict(sun=n['sun'], house=n['house'])
def skymap(name, sun, layers_, az, el, W, H, gain=.20, crf=20, sunC=(34., 15., 5.6), **k): a = np.linspace(*az, W); e = np.linspace(el[1], el[0], H); im, _ = S.render(name, a, e, sun, layers_, sunC=sunC, **k); return dict(az=list(az), el=list(el), g=light(im * gain, name, crf, None, 6.))
if __name__ == '__main__':
    T = sys.argv[1] if len(sys.argv) > 1 else 'test'
    if T == 'test': c, c2, m, w = plates('/tmp/', 's1f', 's1b', 's1n', 's1m', 1600)
    else: c, c2, m, w = plates()
    D = '/home/claude/film/out/s1/'; hs = {k: holo(D + k, 's1_' + k) for k in ('h0', 'h30', 'h50', 'h66', 'h80', 'hu') if os.path.exists(D + k + '_z.exr') and os.path.exists(D + k + '.json')}
    sk = skymap('s1_sky', w['sun'], [S.L(8800, 9500, .42, .00030, 80e3, 14e3, 3.2e3, .6, .20, 12e3, 0, 0.)], (-52, 66), (-4, 84), 2000, 1500); meta(s1=dict(plate=c, near=c2, matte=m, sky=sk, holo=hs, **w)); report()
