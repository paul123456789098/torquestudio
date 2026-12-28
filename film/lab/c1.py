from comp import *
A = dict(a.split('=') for a in sys.argv[1:] if '=' in a); F = lambda k, v: float(A.get(k, v)); pl, ph, pm = A.get('l', '/tmp/s1l'), A.get('h', '/tmp/s1h'), A.get('m', '/tmp/s1m'); L, H = layers(pl), layers(ph); z, zh = dist(pl), dist(ph); n, nh = json.load(open(pl + '.json')), json.load(open(ph + '.json')); m = json.load(open(pm + '.json')); mt = cv2.imread(pm + '.png', -1)[..., 3].astype('f4') / 255; h, w = z.shape; d, o, dv = rays(n, w, h); f = -np.array(n['cam'])[:3, 2].astype('f4'); t = np.where(z > 1e6, 1e9, z / (d @ f)); th = np.where(zh > 1e6, 1e9, zh / (d @ f)); sa, se = n['sun']; q = lambda a, e: np.array([math.sin(math.radians(a)) * math.cos(math.radians(e)), math.cos(math.radians(a)) * math.cos(math.radians(e)), math.sin(math.radians(e))], 'f4'); sd = q(sa, se); mu = d @ sd
hf = math.degrees(math.atan(18 / n['lens'])); az = np.linspace(-hf - 8, hf + 8, int(1100)); el = np.linspace(42, -2, 860); SC = .20
LY = [S.L(8800, 9500, .42, .00030, 80e3, 14e3, 3.2e3, .6, .20, 12e3, 0, 0.)]
key = '/home/claude/film/sky/s1_%s.npy' % abs(hash(str(LY) + str((sa, se, hf)))) if False else '/home/claude/film/sky/s1.npy'
if A.get('sky') or not os.path.exists(key): sk, ca = S.render('s1', az, el, (sa, se), LY, sunC=(34., 15., 5.6)); np.save(key, sk.astype('f2'))
sk = np.load(key).astype('f4') * SC; sky = look(sk, az, el, d)
hg = lambda c, k: (1 - k * k) / (4 * np.pi * (1 + k * k - 2 * k * c) ** 1.5); HO = np.array(nh['house'][:3], 'f4'); lift = np.array([F('lx', 0), F('ly', 0), F('lift', 0)], 'f4'); U, V = np.array(m['U'], 'f4'), np.array(m['V'], 'f4'); c0 = np.array(m['c'], 'f4'); mips = [mt] + [cv2.GaussianBlur(mt, (0, 0), s) for s in (3, 9)]
def vis(P):
    r = P - HO - lift - c0; u = (r @ U) / m['size'] * 512 + 256; v = 256 - (r @ V) / m['size'] * 512; b = -(r @ sd); k = np.clip(b * .0052 / 20 * 512, 0, 9); g = [cv2.remap(q, u.astype('f4').reshape(h, w), v.astype('f4').reshape(h, w), cv2.INTER_LINEAR, borderValue=0).reshape(u.shape) for q in mips]; a = np.where(k < 3, g[0] + (g[1] - g[0]) * k / 3, g[1] + (g[2] - g[1]) * np.clip((k - 3) / 6, 0, 1)); return 1 - a * (b > 0)
P = o + d * np.minimum(t, 3e3)[..., None]; vs = vis(P.reshape(-1, 3)).reshape(h, w)[..., None]; aH = H['a'][..., None]
# ---- air: thins with height, sunlit only where the house does not stand in the way
rho, Hf = F('rho', .0042), F('hf', 9.); N = 40; T = np.ones((h, w), 'f4'); inS = np.zeros((h, w), 'f4'); inA = np.zeros((h, w), 'f4'); rg = np.random.default_rng(1).random((h, w)).astype('f4'); tm = np.where(H['a'] > .5, th, t); tm = np.minimum(tm, 1500.); e0 = 0.
edges = (np.linspace(0, 1, N + 1) ** 2.2).astype('f4')
for i in range(N):
    a, b = edges[i] * tm, edges[i + 1] * tm; s = a + (b - a) * rg; Q = o + d * s[..., None]; den = rho * np.exp(-np.maximum(Q[..., 2] - .3, 0) / Hf); tr = np.exp(-den * (b - a)); v = vis(Q.reshape(-1, 3)).reshape(h, w); inS += T * (1 - tr) * v; inA += T * (1 - tr); T *= tr
inS = cv2.GaussianBlur(inS, (0, 0), w / 700); hor = look(sk, az, el, np.stack([d[..., 0], d[..., 1], np.full_like(mu, .06)], -1)); ph_ = (hg(mu, .88) * .55 + hg(mu, .45) * .45)[..., None]; sunC = np.float32([5.2, 2.9, 1.4])
nd = F('nd', .42); skyv = sky * nd; amb = np.float32([.23, .30, .36]) * F('amb', 1.) + hor * .10; air = inA[..., None] * amb * .8 + inS[..., None] * ph_ * sunC * F('sh', 1.6)
disc = np.clip((mu - math.cos(math.radians(.34))) / (math.cos(math.radians(.24)) - math.cos(math.radians(.34))), 0, 1)[..., None] * np.float32([300., 170., 80.]); halo = (hg(mu, .985) * .010 + hg(mu, .90) * .05)[..., None] * np.float32([5.2, 2.7, 1.2]); skyv = skyv + disc + halo
land = L['sky'] * F('ls', 1.25) + L['sun'] * vs * F('lk', 1.); hs = H['sky'] * F('hk', 1.2) + H['sun'] + H['lamp'] * F('lm', 1.) + H['fill'] * F('fl', .5); aL = L['a'][..., None]
far = np.exp(-np.minimum(t, 1e5) / 2600.)[..., None]; TT = T[..., None]; airL = inA[..., None] * amb * .8 + inS[..., None] * ph_ * sunC * F('sh', 1.6)
skyv = skyv * np.maximum(TT, .55)
if A.get('type', '1') == '1': # the headline stands in the sky, behind everything that grows
    from PIL import Image, ImageDraw, ImageFont
    k = w / 1512; im = Image.new('L', (w, h), 0); dr = ImageDraw.Draw(im); ft = ImageFont.truetype('/home/claude/re-domain/blend/fonts/ivy300.ttf', int(F('fs', 124) * k)); y = F('ty', 172) * k
    for q in ('Your whole', 'financial life,', 'handled.'): dr.text((F('tx', 72) * k, y), q, 255, ft, anchor='ls'); y += F('lh', 116) * k
    tm_ = np.asarray(im).astype('f4')[..., None] / 255; skyv = skyv * (1 - tm_) + np.float32([1.0, .93, .82]) * F('tl', 1.9) * tm_
landv = (land * far + aL * hor * .30 * (1 - far)) * TT; housev = hs * np.exp(-F('rho', .0042) * 30)
lf = ((t < th) & (L['a'] > .02))[..., None].astype('f4') * aL; lf = np.where(aL > .02, np.where((t < th)[..., None], aL, 0), 0)
x = landv + (1 - aL) * skyv # land over sky
x = np.where((t < th)[..., None] & (aL > .5), x, housev + (1 - aH) * x); x = x + air
if os.path.exists(A.get('n', '/tmp/s1n') + '.exr'):
    N_ = layers(A.get('n', '/tmp/s1n')); aN = N_['a'][..., None]; vn = vis((o + d * 1.6).reshape(h, w, 3))[..., None]; x = N_['sky'] * F('ls', 1.25) * 1.2 + N_['sun'] * F('lk', 1.) * vn * 1.1 + x * (1 - aN)
np.save('/tmp/c1.npy', x.astype('f4')); film.save(A.get('o', '/tmp/c1.jpg'), film.develop(x, F('ev', .2), g=F('g', .012), b=F('b', .16), h=.06)); print('land', land.mean((0, 1)), 'sky', sky.mean((0, 1)))
