from comp import *
A = dict(a.split('=') for a in sys.argv[1:] if '=' in a); F = lambda k, v: float(A.get(k, v)); D = A.get('d', '/tmp/')
import pickle
def get(n): # cleaned layers, kept
    f = D + n + '.pkl'
    if os.path.exists(f) and os.path.getmtime(f) > os.path.getmtime(D + n + '.exr'): return pickle.load(open(f, 'rb'))
    r = (layers(D + n), dist(D + n), json.load(open(D + n + '.json'))); pickle.dump(r, open(f, 'wb')); return r
(Lf, zf, n), (Lb, zb, _), (H, zh, nh), (N_, _, _) = get('s1f'), get('s1b'), get('s1h'), get('s1n'); m = json.load(open(D + 's1m.json')); mt = cv2.imread(D + 's1m.png', -1)[..., 3].astype('f4') / 255; h, w = zf.shape; d, o, dv = rays(n, w, h); f = -np.array(n['cam'])[:3, 2].astype('f4'); cz = d @ f; td = lambda z: np.where(z > 1e6, 1e9, z / cz); tf, tb, th = td(zf), td(zb), td(zh); sa, se = n['sun']; q = lambda a, e: np.array([math.sin(math.radians(a)) * math.cos(math.radians(e)), math.cos(math.radians(a)) * math.cos(math.radians(e)), math.sin(math.radians(e))], 'f4'); sd = q(sa, se); mu = d @ sd
hf = math.degrees(math.atan(18 / n['lens'])); az = np.linspace(-hf - 8, hf + 8, 1100); el = np.linspace(42, -2, 860); sk = np.load('/home/claude/film/sky/s1.npy').astype('f4') * .20; sky = look(sk, az, el, d)
hg = lambda c, k: (1 - k * k) / (4 * np.pi * (1 + k * k - 2 * k * c) ** 1.5); HO = np.array(nh['house'][:3], 'f4'); lift = np.array([F('lx', 0), F('ly', 0), F('lift', 0)], 'f4'); U, V = np.array(m['U'], 'f4'), np.array(m['V'], 'f4'); c0 = np.array(m['c'], 'f4'); mips = [mt] + [cv2.GaussianBlur(mt, (0, 0), s) for s in (3, 9)]
def vis(P):
    r = P - HO - lift - c0; u = (r @ U) / m['size'] * 512 + 256; v = 256 - (r @ V) / m['size'] * 512; b = -(r @ sd); k = np.clip(b * .0052 / 20 * 512, 0, 9); g = [cv2.remap(q, u.astype('f4'), v.astype('f4'), cv2.INTER_LINEAR, borderValue=0) for q in mips]; a = np.where(k < 3, g[0] + (g[1] - g[0]) * k / 3, g[1] + (g[2] - g[1]) * np.clip((k - 3) / 6, 0, 1)); return 1 - a * (b > 0)
sun_at = lambda t: vis(o + d * np.minimum(t, 3e3)[..., None])[..., None]
rho, Hf = F('rho', .0026), F('hf', 7.); N = 48; T = np.ones((h, w), 'f4'); S1 = np.zeros((h, w), 'f4'); S2 = np.zeros((h, w), 'f4'); R = np.random.default_rng(1).random((h, w)).astype('f4'); far_ = 900.; thouse = 41.; ed = (np.linspace(0, 1, N + 1) ** 2.4 * far_).astype('f4')
for i in range(N):
    a, b = ed[i], ed[i + 1]; s = a + (b - a) * R; Q = o + d * s[..., None]; den = rho * np.exp(-np.maximum(Q[..., 2] - .3, 0) / Hf); tr = np.exp(-den * (b - a)); v = vis(Q); c = T * (1 - tr) * v; S2 += c; S1 += c * (s < thouse); T *= tr
bl = lambda x: cv2.GaussianBlur(x, (0, 0), w / 600); S1, S2 = bl(S1)[..., None], bl(S2)[..., None]; tau = lambda t: np.exp(-fogt(o, d, np.minimum(t, far_), rho, Hf, .3))[..., None]; Tf, Tb, Th, Ti = tau(tf), tau(tb), tau(np.full_like(tf, thouse)), tau(np.full_like(tf, far_))
hor = look(sk, az, el, np.stack([d[..., 0], d[..., 1], np.full_like(mu, .06)], -1)); ph = (hg(mu, .90) * .60 + hg(mu, .5) * .40)[..., None]; sunC = np.float32([5.2, 2.75, 1.25]); amb = np.float32([.20, .30, .38]) * F('amb', .5) + hor * F('ah', .05); shaft = ph * sunC * F('sh', 1.6); AH = S1 * shaft + (1 - Th) * amb; AI = S2 * shaft + (1 - Ti) * amb; air = lambda Tt: AH * np.clip((1 - Tt) / (1 - Th), 0, 1) # air in front of things nearer than the house
disc = np.clip((mu - math.cos(math.radians(.36))) / (math.cos(math.radians(.24)) - math.cos(math.radians(.36))), 0, 1)[..., None] * np.float32([420., 220., 90.]); halo = (hg(mu, .985) * .012 + hg(mu, .92) * .05)[..., None] * np.float32([5.2, 2.5, 1.0]) * F('halo', 1.)
x = sky * F('nd', .42) + disc + halo
if A.get('type', '1') == '1':
    from PIL import Image, ImageDraw, ImageFont
    k = w / 1512; im = Image.new('L', (w, h), 0); dr = ImageDraw.Draw(im); ft = ImageFont.truetype('/home/claude/re-domain/blend/fonts/ivy300.ttf', int(F('fs', 124) * k)); y = F('ty', 176) * k
    for qq in ('Your whole', 'financial life,', 'handled.'): dr.text((F('tx', 72) * k, y), qq, 255, ft, anchor='ls'); y += F('lh', 116) * k
    tm_ = np.asarray(im).astype('f4')[..., None] / 255; x = x * (1 - tm_) + np.float32([1.0, .93, .82]) * F('tl', 2.6) * tm_
over = lambda c, a, x: c + x * (1 - a); aB, aH, aF, aN = [q['a'][..., None] for q in (Lb, H, Lf, N_)]; ls, lk = F('ls', .7), F('lk', 5.); far = np.exp(-np.minimum(tb, 1e5) / 2400.)[..., None]; teal = np.float32([.86, 1.0, 1.10])
back = (Lb['sky'] * ls * teal + Lb['sun'] * sun_at(tb) * lk) * far + aB * hor * F('nd', .42) * .55 * (1 - far); x = over(back * Tb, aB, x * Ti if False else x) + (AI - 0) ; hs = H['sky'] * F('hk', 1.1) * teal + H['sun'] * F('hs', 2.) + H['lamp'] * F('lm', 3.) + H['fill'] * F('fl', .35)
x = hs * Th + aH * AH + x * (1 - aH); fr = Lf['sky'] * ls * teal + Lf['sun'] * sun_at(tf) * lk; x = fr * Tf + aF * air(Tf) + x * (1 - aF); vn = vis(o + d * 1.6)[..., None]; x = N_['sky'] * ls * 1.1 + N_['sun'] * lk * vn * 1.2 + x * (1 - aN)
np.save('/tmp/c2.npy', x.astype('f4')); LK = dict(slope=(1.06, 1.02, .98), offset=(-.018, -.008, .004), power=(F('pw', 1.32),) * 3, sat=F('sat', 1.42)); film.save(A.get('o', '/tmp/c2.jpg'), film.develop(x, F('ev', .0), look=LK, g=F('g', .008), b=F('b', .12), h=F('hal', .06)))
