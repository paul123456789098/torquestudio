# puts the layers of a shot together the way the page does
import numpy as np, cv2, os, sys, json, math, OpenEXR, pyoidn
sys.path.insert(0, '/home/claude/film/bl'); sys.path.insert(0, '/home/claude/film/lab'); import film, sky as S
def chans(p):
    f = OpenEXR.File(p); o = {}
    for q in f.parts:
        for n, c in q.channels.items(): o[n[:-2] if n.endswith('.V') else n.split('.', 1)[1] if '.' in n else n] = np.ascontiguousarray(c.pixels.astype(np.float32))
    return o
def den(x, al=None, nr=None, **k): # in strips, so that a big picture fits beside a running render
    h = x.shape[0]; N = 1100; P = 72
    if h <= N + 2 * P: return pyoidn.denoise(np.ascontiguousarray(x), *[np.ascontiguousarray(q) for q in (al, nr) if q is not None], **k)
    o = np.zeros_like(x); W = np.zeros((h, 1, 1), 'f4'); y = 0
    while y < h:
        a, b = max(0, y - P), min(h, y + N + P); r = pyoidn.denoise(np.ascontiguousarray(x[a:b]), *[np.ascontiguousarray(q[a:b]) for q in (al, nr) if q is not None], **k); t = np.ones((b - a, 1, 1), 'f4')
        if a > 0: t[:2 * P, 0, 0] = np.linspace(0, 1, 2 * P)
        if b < h: t[-2 * P:, 0, 0] = np.linspace(1, 0, 2 * P)
        o[a:b] += r * t; W[a:b] += t; y += N; del r
    return o / W
def layers(p, dn=True): # clean layers, kept so that packing again takes seconds
    p = os.path.realpath(p + '.exr')[:-4]; k_ = '/home/claude/film/cache/' + p.replace('/', '_') + '_%d.npz' % os.path.getmtime(p + '.exr')
    if dn and os.path.exists(k_): z = np.load(k_); return {q: z[q].astype('f4') for q in z.files}
    f = OpenEXR.File(p + '.exr'); C = {}; o = {}
    for q in f.parts:
        for n, c in q.channels.items(): C[n[:-2] if n.endswith('.V') else n.split('.', 1)[1] if '.' in n else n] = c
    g = lambda k: np.ascontiguousarray(C[k].pixels.astype(np.float32)); many = any(q.startswith('Combined_') for q in C)
    if dn:
        al = den(np.clip(g('Denoising Albedo')[..., :3], 0, 1)); nr = g('Denoising Normal')[..., :3] if 'Denoising Normal' in C else np.stack([g('Denoising Normal.' + a) for a in 'XYZ'], -1); nr = den(nr)
    for k in list(C):
        if k == 'Combined': v = g(k); o['a'] = np.clip(v[..., 3], 0, 1).copy() if v.shape[-1] == 4 else np.ones(v.shape[:2], 'f4'); del v
        if k.startswith('Combined_') or (k == 'Combined' and not many): x = g(k)[..., :3]; o[k.replace('Combined_', '')] = np.maximum(den(x, al, nr, hdr=True, clean_aux=True), 0).astype('f4') if dn else x.copy()
    if dn: os.makedirs('/home/claude/film/cache', exist_ok=True); np.savez(k_, **{q: v.astype(np.float16) if q != 'a' else v for q, v in o.items()})
    return o
def dist(p):
    f = OpenEXR.File(p + '_z.exr')
    for q in f.parts:
        for n, c in q.channels.items():
            if 'Depth' in n: v = c.pixels; return v.reshape(v.shape[0], v.shape[1], -1)[..., 0].astype('f4')
def rays(n, w, h): # directions of all pixels, camera position
    M = np.array(n['cam']); t = n['sensor'] / 2 / n['lens']; x = ((np.arange(w) + .5) / w * 2 - 1) * t + 2 * t * n['shift'][0]; y = (1 - (np.arange(h) + .5) / h * 2) * t * h / w + 2 * t * n['shift'][1]; X, Y = np.meshgrid(x, y); d = np.stack([X, Y, -np.ones_like(X)], -1) @ M[:3, :3].T; return (d / np.linalg.norm(d, axis=-1, keepdims=True)).astype('f4'), M[:3, 3], (np.stack([X, Y, -np.ones_like(X)], -1) @ M[:3, :3].T).astype('f4')
def look(sk, az, el, d): # sample a sky map
    a, e = np.degrees(np.arctan2(d[..., 0], d[..., 1])), np.degrees(np.arcsin(np.clip(d[..., 2], -1, 1))); x = (a - az[0]) / (az[-1] - az[0]) * (len(az) - 1); y = (e - el[0]) / (el[-1] - el[0]) * (len(el) - 1); return cv2.remap(sk, x.astype('f4'), y.astype('f4'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def fogt(p, d, t, rho, H, z0): # optical depth from p along d over t in air that thins with height
    dz = d[..., 2]; k = np.where(np.abs(dz) < 1e-4, 1e-4, dz); return rho * np.exp(-(p[2] - z0) / H) * H / k * (1 - np.exp(-np.minimum(t, 2e4) * k / H))
