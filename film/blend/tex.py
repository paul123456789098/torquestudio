# tileable skins, made from filtered noise: every one repeats without a seam
import numpy as np, cv2, sys
D = '/home/claude/film/tex/'
def spec(n, beta, seed, ax=1., ay=1., lo=0., hi=1e9): # noise with a 1/f^beta spectrum; ax, ay stretch it
    r = np.random.default_rng(seed); w = np.fft.rfft2(r.normal(size=(n, n))); fy = np.fft.fftfreq(n)[:, None] * n; fx = np.fft.rfftfreq(n)[None] * n; f = np.sqrt((fx * ax) ** 2 + (fy * ay) ** 2); f[0, 0] = 1; w = w * f ** (-beta / 2) * (f >= lo) * (f <= hi); w[0, 0] = 0; a = np.fft.irfft2(w, s=(n, n)); return (a - a.mean()) / a.std()
def u8(*c): return np.stack([np.clip(x * 255 + .5, 0, 255).astype(np.uint8) for x in c], -1)
def rank(a): i = np.argsort(np.argsort(a.ravel(), kind='stable'), kind='stable'); return (i / a.size).reshape(a.shape).astype(np.float32) # flat histogram
def save(p, im): cv2.imwrite(D + p, im[..., ::-1] if im.ndim == 3 else im)
def warp(a, dx, dy): h, w = a.shape; y, x = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(a.astype(np.float32), ((x + dx) % w).astype(np.float32), ((y + dy) % h).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
n = 2048
def noise(): save('noise.png', u8(rank(spec(n, 3.0, 1)), rank(spec(n, 2.1, 2)), rank(spec(n, 1.0, 3, lo=60)))) # blotches, clouds, grit
def wood(): # u runs along the grain. height, tone, cracks
    big = spec(n, 3.2, 11, ax=6., ay=1.); y = np.arange(n)[:, None] / n; rings = np.sin(2 * np.pi * (y * 26 + big * 1.1)); f = spec(n, 1.6, 12, ax=26., ay=1.); fine = spec(n, 1.0, 13, ax=60., ay=1., lo=40); pores = rank(spec(n, 1.2, 14, ax=34., ay=1., lo=30)); cr = rank(spec(n, 2.0, 15, ax=40., ay=1., lo=12)); cr = np.clip((cr - .975) / .02, 0, 1); h = .5 + .13 * rings + .10 * f + .07 * fine - .30 * np.clip((pores - .90) / .10, 0, 1); t = .5 + .16 * rings + .10 * f + .10 * big * .5; save('wood.png', u8(h - .35 * cr, t, cr))
def chips(): # where paint has let go: long flakes along the grain. rank so that a threshold is an area
    a = spec(n, 2.6, 21, ax=3.2, ay=1.) + .55 * spec(n, 1.5, 22, ax=5., ay=1., lo=24) + .16 * spec(n, .8, 23, lo=120); b = spec(n, 2.2, 24, ax=9., ay=1., lo=8); dr = rank(spec(n, 2.6, 25, ax=1., ay=7.)); save('chips.png', u8(rank(a), rank(b), dr)) # flakes, brush marks, runs down the wall
def grit(): # mineral granules on a shingle, moss, lichen
    r = np.random.default_rng(31); g = rank(cv2.GaussianBlur(np.pad(r.normal(size=(n, n)).astype(np.float32), 8, mode='wrap'), (0, 0), 1.3)[8:-8, 8:-8]); m = spec(n, 2.4, 32) + .5 * spec(n, 1.2, 33, lo=60); save('grit.png', u8(g, rank(spec(n, 2.0, 34, ax=1., ay=4.)), rank(m)))
def weave(): # plain linen: threads over and under, uneven yarn. height, tone, slubs
    k = 128; y, x = np.mgrid[0:n, 0:n] / n; dx = spec(n, 3., 41, ax=1., ay=8.) * .06; dy = spec(n, 3., 42, ax=8., ay=1.) * .06; X = (x * k + dx * 3) ; Y = (y * k + dy * 3); wx = np.abs(np.sin(np.pi * X)); wy = np.abs(np.sin(np.pi * Y)); ov = ((np.floor(X) + np.floor(Y)) % 2); h = np.where(ov > 0, wx ** .7 * (.65 + .35 * wy), wy ** .7 * (.65 + .35 * wx)); sx = spec(n, 1.4, 43, ax=1., ay=60., lo=10); sy = spec(n, 1.4, 44, ax=60., ay=1., lo=10); t = .5 + .12 * np.where(ov > 0, sx, sy) + .05 * spec(n, 1., 45, lo=200); save('weave.png', u8(np.clip(h, 0, 1), t, rank(np.where(ov > 0, sx, sy))))
if __name__ == '__main__':
    for f in (sys.argv[1:] or ['noise', 'wood', 'chips', 'grit', 'weave']): globals()[f](); print(f)
