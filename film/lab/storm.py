# the underside of a storm: folds of cloud seen from below, lit from a gap along the horizon and a little through the thickness
import sys, numpy as np, cv2; sys.path.insert(0, '/home/claude/film/bl'); import tex
N = 2048
def pyr(a): o = [np.pad(a, 4, mode='wrap')]; [o.append(np.pad(cv2.resize(a, (N >> i, N >> i), interpolation=cv2.INTER_AREA), 4, mode='wrap')) for i in range(1, 9)]; return o
def samp(P, u, v, lod): # tileable noise, blurred where the sky is far away
    lod = np.clip(lod, 0, 7.99); i = lod.astype(int); f = lod - i; o = np.zeros_like(u)
    for l in range(9):
        w = np.where(i == l, 1 - f, 0) + np.where(i + 1 == l, f, 0)
        if w.max() <= 0: continue
        n = N >> l; o += w * cv2.remap(P[l], ((u % 1.) * n + 3.5).astype('f4'), ((v % 1.) * n + 3.5).astype('f4'), cv2.INTER_CUBIC)
    return o
def storm(az, el, W, H, seed=3, turn=0.):
    a = np.radians(np.linspace(*az, W) + turn); e = np.radians(np.linspace(el[1], el[0], H)); A, E = np.meshgrid(a, e); dx, dy, dz = np.sin(A) * np.cos(E), np.cos(A) * np.cos(E), np.maximum(np.sin(E), 0); k = 1 / (dz + .055); x, y = dx * k, dy * k; px = np.gradient(y, axis=0); fp = np.maximum(np.abs(px), 1e-4) # units a pixel covers
    A1, A2, A3 = [pyr(tex.spec(N, b, seed + i, lo=l).astype('f4')) for i, (b, l) in enumerate(((3.6, 3), (3.1, 3), (2.6, 4)))]; bias = .25 + 1.5 * np.exp(-np.maximum(np.degrees(E), 0) / 9.); L = lambda s: np.log2(np.maximum(fp * s * N, 1e-3)) + bias
    s1, s2, s3, s4 = 1 / 44., 1 / 17., 1 / 7., 1 / 2.6; wx, wy = samp(A2, x * s1 + .3, y * s1 + .1, L(s1)), samp(A2, x * s1 + .7, y * s1 + .6, L(s1)); X, Y = x + wx * 1.1, y + wy * 1.1
    def f(X, Y): r = samp(A1, X * s2 * .55, Y * s2 * 1.0, L(s2)); m = samp(A1, X * s3 * .7 + .4 + r * .020, Y * s3 + .2 + r * .03, L(s3)); d = samp(A3, X * s4 + m * .02, Y * s4 + .5 + m * .02, L(s4)); q = samp(A3, X * s4 * 3.1 + .2, Y * s4 * 3.1 + d * .01, L(s4 * 3.1)); return r * .66 + m * .30 + d * .060 + q * .016
    h = f(X, Y); hy = (f(X, Y + .5) - h) / .5; hx = (f(X + .5, Y) - h) / .5; gy = cv2.GaussianBlur(np.abs(hy), (0, 0), 60) + .06; hy, hx = np.tanh(hy / gy * .55), np.tanh(hx / gy * .55); thick = np.clip(.5 + .42 * h, 0, 1); lit = .5 + .40 * hy + .16 * hx; far = np.exp(-np.maximum(np.degrees(E), 0) / 7.); b = .115 * (1 - thick * .72) + .165 * lit * (.35 + .65 * (1 - thick)) * (.55 + .9 * far); b = b * (.62 + .38 * np.clip(np.degrees(E) / 26, 0, 1)) + far ** 1.3 * .13; col = np.stack([b * (.78 + .30 * far), b * (1.02 + .06 * far), b * (1.10 - .10 * far)], -1); hz = np.array([.215, .235, .225]); t = np.exp(-np.maximum(np.degrees(E) - .2, 0) / 2.4)[..., None]; return (col * (1 - t) + hz * t).astype('f4')
if __name__ == '__main__':
    import film; im = storm((-40, 40), (-3, 40), 1512, 813, int(sys.argv[1]) if len(sys.argv) > 1 else 11); print(im.min(), im.max(), im.mean()); o = film.develop(im * .85, seed=1, g=.008) if True else im; cv2.imwrite('/tmp/a.jpg', (o * 255 if o.max() <= 1.01 else o)[..., ::-1], [1, 92])
