# skies: a clear dome plus clouds marched through noise, lit by a low sun. pictures are maps azimuth x height
import numpy as np, numba as nb, math, time, os, sys, cv2
P = '/home/claude/film/sky/'
def fftnoise3(n, beta, seed, lo=1.): r = np.random.default_rng(seed); w = np.fft.rfftn(r.normal(size=(n, n, n))); f = np.fft.fftfreq(n) * n; fz = np.fft.rfftfreq(n) * n; k = np.sqrt(f[:, None, None] ** 2 + f[None, :, None] ** 2 + fz[None, None] ** 2); k[0, 0, 0] = 1; w *= k ** (-beta / 2) * (k >= lo); w[0, 0, 0] = 0; a = np.fft.irfftn(w, s=(n, n, n)); return (a / a.std()).astype(np.float32)
@nb.njit(parallel=True, fastmath=True)
def worley(n, cells, pts):
    o = np.empty((n, n, n), np.float32); c = cells
    for i in nb.prange(n):
        for j in range(n):
            for k in range(n):
                x, y, z = (i + .5) / n * c, (j + .5) / n * c, (k + .5) / n * c; a, b, d = int(x), int(y), int(z); m = 9.
                for u in range(-1, 2):
                    for v in range(-1, 2):
                        for w in range(-1, 2):
                            q = pts[(a + u) % c, (b + v) % c, (d + w) % c]; r = (a + u + q[0] - x) ** 2 + (b + v + q[1] - y) ** 2 + (d + w + q[2] - z) ** 2
                            if r < m: m = r
                o[i, j, k] = 1 - min(1., math.sqrt(m))
    return o
def rk(a): s = np.sort(a.ravel()); return (np.searchsorted(s, a.ravel()) / a.size).reshape(a.shape).astype(np.float32)
def volumes():
    f = P + 'vol.npz'
    if os.path.exists(f): z = np.load(f); return z['base'], z['det'], z['map']
    n = 128; W = lambda c, s: worley(n, c, np.random.default_rng(s).random((c, c, c, 3))); per = fftnoise3(n, 3.6, 1, 3.); per = np.clip(per * .22 + .5, 0, 1); w1 = W(6, 2) * .625 + W(12, 3) * .25 + W(24, 4) * .125; base = np.clip((per - (w1 * -1 + 1) * .55) / (1 - .55 * (1 - w1)) * .9 + w1 * .28, 0, 1); base = rk(base); det = W(8, 5) * .5 + W(16, 6) * .3 + W(32, 7) * .2; det = rk(det); r = np.random.default_rng(9); m = 1024; w = np.fft.rfft2(r.normal(size=(m, m))); fy = np.fft.fftfreq(m)[:, None] * m; fx = np.fft.rfftfreq(m)[None] * m; k = np.hypot(fx, fy); k[0, 0] = 1; w *= k ** -1.5 * (k >= 2) * np.exp(-(k / 34.) ** 2); w[0, 0] = 0; mp = rk(np.fft.irfft2(w, s=(m, m))); np.savez(f, base=base, det=det, map=mp); return base, det, mp
@nb.njit(fastmath=True, inline='always')
def tri(v, x, y, z):
    n = v.shape[0]; x = (x % 1.) * n; y = (y % 1.) * n; z = (z % 1.) * n; i, j, k = int(x), int(y), int(z); fx, fy, fz = x - i, y - j, z - k; i %= n; j %= n; k %= n; a, b, c = (i + 1) % n, (j + 1) % n, (k + 1) % n
    return ((v[i, j, k] * (1 - fz) + v[i, j, c] * fz) * (1 - fy) + (v[i, b, k] * (1 - fz) + v[i, b, c] * fz) * fy) * (1 - fx) + ((v[a, j, k] * (1 - fz) + v[a, j, c] * fz) * (1 - fy) + (v[a, b, k] * (1 - fz) + v[a, b, c] * fz) * fy) * fx
@nb.njit(fastmath=True, inline='always')
def bil(v, x, y): n = v.shape[0]; x = (x % 1.) * n; y = (y % 1.) * n; i, j = int(x), int(y); fx, fy = x - i, y - j; i %= n; j %= n; a, b = (i + 1) % n, (j + 1) % n; return (v[i, j] * (1 - fy) + v[i, b] * fy) * (1 - fx) + (v[a, j] * (1 - fy) + v[a, b] * fy) * fx
@nb.njit(fastmath=True, inline='always')
def dens(x, y, z, L, B, D, M): # metres. L: base, top, cover, density, map scale, base scale, detail scale, erosion, stretch, ox, oy, shape, sharp
    h = (z - L[0]) / (L[1] - L[0])
    if h <= 0 or h >= 1: return 0.
    c = bil(M, (x + L[9]) / L[4], (y + L[10]) / (L[4] * L[8])) * .72 + .28 * bil(M, (x + L[9]) / L[4] * 3.7 + .3, (y + L[10]) / (L[4] * L[8]) * 3.7 + .6); c = (c - (1 - L[2])) / max(1e-3, L[2]) * L[12]
    if c <= 0: return 0.
    if c > 1: c = 1.
    pr = min(1., h / .08) * (1 - h ** L[11]) if L[11] > 0 else math.exp(-((h - .5) / .22) ** 2); q = c * pr; b = tri(B, x / L[5], y / (L[5] * L[8]), z / L[5]); d = b - (1 - q)
    if d <= 0: return 0.
    d /= max(q, .30); e = tri(D, x / L[6] + .13 * b, y / (L[6] * L[8]), z / L[6]); k = L[7] * (1 - d) ; d = d - e * k
    return 0. if d <= 0 else min(1., d * 2.2) * L[3] * (.35 + .65 * min(1., h * 2.5))
@nb.njit(fastmath=True, inline='always')
def hg(c, g): return (1 - g * g) / (4 * math.pi * (1 + g * g - 2 * g * c) ** 1.5)
@nb.njit(parallel=True, fastmath=True)
def march(az, el, sun, Ls, B, D, M, sunC, ambT, ambB, steps, haze):
    H, W = len(el), len(az); out = np.zeros((H, W, 5), np.float32); R = 6371e3
    for i in nb.prange(H):
        for j in range(W):
            e, a = el[i], az[j]; dx, dy, dz = math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e); mu = dx * sun[0] + dy * sun[1] + dz * sun[2]; T = 1.; r0 = r1 = r2 = 0.; dep = 0.; wd = 0.
            for l in range(Ls.shape[0]):
                L = Ls[l]; b = R * dz; t0 = -b + math.sqrt(b * b + 2 * R * L[0] + L[0] ** 2); t1 = -b + math.sqrt(b * b + 2 * R * L[1] + L[1] ** 2)
                if dz < -.002: continue
                t1 = min(t1, t0 + (L[1] - L[0]) * 14); n = steps; ds = (t1 - t0) / n; sd = math.sin(i * 12.9898 + j * 78.233) * 43758.5453; sd -= math.floor(sd); t = t0 + ds * sd
                for s in range(n):
                    if T < .01: break
                    x, y = dx * t, dy * t; z = dz * t + (x * x + y * y) / (2 * R); q = dens(x, y, z, L, B, D, M)
                    if q > 0:
                        od = 0.; st = (L[1] - L[0]) * .045; tt = st * .5
                        for m in range(7): od += dens(x + sun[0] * tt, y + sun[1] * tt, z + sun[2] * tt, L, B, D, M) * st; tt += st * .5; st *= 1.75; tt += st * .5
                        li = 0.; aa = 1.; bb = 1.; cc = 1.
                        for o in range(5): li += aa * math.exp(-od * bb) * (.72 * hg(mu, .82 * cc) + .28 * hg(mu, -.22 * cc)); aa *= .62; bb *= .42; cc *= .55
                        pw = 1 - math.exp(-(od + q * 60) * 2.2); li *= .35 + .65 * pw * 1.35; h = (z - L[0]) / (L[1] - L[0]); tr = math.exp(-q * ds); w = T * (1 - tr); f = math.exp(-t / haze); k = min(1., .25 + h)
                        r0 += w * (li * sunC[0] + ambT[0] * k + ambB[0] * (1 - k)) * f; r1 += w * (li * sunC[1] + ambT[1] * k + ambB[1] * (1 - k)) * f; r2 += w * (li * sunC[2] + ambT[2] * k + ambB[2] * (1 - k)) * f; dep += w * (1 - f); T *= tr
                    t += ds
            out[i, j] = (r0, r1, r2, T, dep)
    return out
def dome(elev, az=0., w=1536, h=512, **k): # the clear sky from cycles, a map of -180..180 x 0..90 degrees
    f = P + 'dome_%g_%s.npy' % (elev, '_'.join('%s%g' % q for q in sorted(k.items())))
    if os.path.exists(f): return np.load(f)
    import bpy, stage, OpenEXR; s = stage.reset(False); stage.sky(elev, 0, 1., 0., disc=False, **k); c = bpy.data.cameras.new('p'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.latitude_min, c.latitude_max = 0, math.pi / 2; o = bpy.data.objects.new('p', c); o.rotation_euler = (math.pi / 2, 0, 0); s.collection.objects.link(o); s.camera = o; stage.settings(w, h, 4, denoise=False); stage.shoot('/tmp/dome.exr'); a = OpenEXR.File('/tmp/dome.exr').channels(); a = a.get('RGBA', a.get('RGB')).pixels[..., :3].astype(np.float32); np.save(f, a); return a
def smooth_dome(a, az, el, sun_az): # look the dome up at our angles, heights from the bottom up
    h, w = a.shape[:2]; x = (((az - sun_az + math.pi) % (2 * math.pi)) / (2 * math.pi) * w - .5); y = (1 - np.clip(el, 0, math.pi / 2) / (math.pi / 2)) * h - .5; X, Y = np.meshgrid(x.astype(np.float32), y.astype(np.float32)); return cv2.remap(a, X, np.clip(Y, 0, h - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def L(base, top, cover, density, mapk=60e3, bk=9e3, dk=1.9e3, ero=.45, stretch=1., ox=0., oy=0., shape=2., sharp=2.2): return [base, top, cover, density, mapk, bk, dk, ero, stretch, ox, oy, shape, sharp]
def render(name, az, el, sun, layers, domek={}, sunC=(9., 4.6, 2.1), k=1., ambT=None, ambB=None, steps=72, haze=70e3): # az, el arrays in degrees; sun (azimuth, height)
    B, D, M = volumes(); a, e = np.radians(az), np.radians(el); sa, se = math.radians(sun[0]), math.radians(sun[1]); sd = np.array([math.sin(sa) * math.cos(se), math.cos(sa) * math.cos(se), math.sin(se)]); base = smooth_dome(dome(sun[1], **domek), a, e, sa); up = base[np.argmin(np.abs(e - math.radians(55)))].mean(0); lo = base[np.argmin(np.abs(e - math.radians(4)))].mean(0); t = time.time(); ambT = up * 2.4 if ambT is None else np.array(ambT); ambB = lo * .55 + up * .5 if ambB is None else np.array(ambB); c = march(a, e, sd, np.array(layers, float), B, D, M, np.array(sunC, float) * k, ambT, ambB, steps, haze); hz = smooth_dome(dome(sun[1], **domek), a, np.full(1, math.radians(2.5)), sa)[0][None]; A = 1 - c[..., 3:4]; img = base * c[..., 3:4] + c[..., :3] + hz * c[..., 4:5]; print(name, 'sky', round(time.time() - t, 1), 's', flush=True); return img.astype(np.float32), A
def tone(x, ev=0.): x = np.maximum(x, 0) * 2 ** ev; x = x / (x + .155) * 1.019; return np.clip(x, 0, 1) ** 1.05
if __name__ == '__main__':
    sys.path.insert(0, '/home/claude/film/lab'); import film; W, H = 900, 520; az = np.linspace(-34, 46, W); el = np.linspace(52, -1, H)
    im, A = render('t', az, el, (10., 5.), [L(9000, 9800, .50, .0008, 80e3, 20e3, 5e3, .35, .30, 0, 0, 0.), L(3300, 3750, .36, .010, 40e3, 4.5e3, 1.1e3, .55, .6, 9e3, 3e3, 1.5), L(1500, 2300, .34, .030, 36e3, 6e3, 1.3e3, .5, .7, 21e3, 14e3, 2.)], sunC=(26., 11., 3.6)); s = np.percentile(im, 50); print('mid', s); film.save('/tmp/sky.jpg', film.develop(im / s * .30))
