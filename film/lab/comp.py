# puts the layers of a shot together the way the page does
import numpy as np, cv2, os, sys, json, math, OpenEXR, pyoidn
sys.path.insert(0, '/home/claude/film/bl'); sys.path.insert(0, '/home/claude/film/lab'); import film, sky as S
def chans(p):
    f = OpenEXR.File(p); o = {}
    for q in f.parts:
        for n, c in q.channels.items(): o[n[:-2] if n.endswith('.V') else n.split('.', 1)[1] if '.' in n else n] = np.ascontiguousarray(c.pixels.astype(np.float32))
    return o
def layers(p, dn=True):
    c = chans(p + '.exr'); o = {}
    if dn: al = pyoidn.denoise(np.ascontiguousarray(np.clip(c['Denoising Albedo'][..., :3], 0, 1))); nr = c['Denoising Normal'] if 'Denoising Normal' in c else np.stack([c['Denoising Normal.' + a] for a in 'XYZ'], -1); nr = pyoidn.denoise(np.ascontiguousarray(nr[..., :3]))
    for k, v in c.items():
        if k == 'Combined': o['a'] = np.clip(v[..., 3], 0, 1) if v.shape[-1] == 4 else np.ones(v.shape[:2], 'f4')
        if k.startswith('Combined_') or (k == 'Combined' and not any(q.startswith('Combined_') for q in c)): x = np.ascontiguousarray(v[..., :3]); o[k.replace('Combined_', '')] = np.maximum(pyoidn.denoise(x, al, nr, hdr=True, clean_aux=True), 0) if dn else x
    return o
def dist(p): c = chans(p + '_z.exr'); return [v for k, v in c.items() if k.startswith('Depth')][0].reshape(next(iter(c.values())).shape[:2] + (-1,))[..., 0]
def rays(n, w, h): # directions of all pixels, camera position
    M = np.array(n['cam']); t = n['sensor'] / 2 / n['lens']; x = ((np.arange(w) + .5) / w * 2 - 1) * t + 2 * t * n['shift'][0]; y = (1 - (np.arange(h) + .5) / h * 2) * t * h / w + 2 * t * n['shift'][1]; X, Y = np.meshgrid(x, y); d = np.stack([X, Y, -np.ones_like(X)], -1) @ M[:3, :3].T; return (d / np.linalg.norm(d, axis=-1, keepdims=True)).astype('f4'), M[:3, 3], (np.stack([X, Y, -np.ones_like(X)], -1) @ M[:3, :3].T).astype('f4')
def look(sk, az, el, d): # sample a sky map
    a, e = np.degrees(np.arctan2(d[..., 0], d[..., 1])), np.degrees(np.arcsin(np.clip(d[..., 2], -1, 1))); x = (a - az[0]) / (az[-1] - az[0]) * (len(az) - 1); y = (e - el[0]) / (el[-1] - el[0]) * (len(el) - 1); return cv2.remap(sk, x.astype('f4'), y.astype('f4'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def fogt(p, d, t, rho, H, z0): # optical depth from p along d over t in air that thins with height
    dz = d[..., 2]; k = np.where(np.abs(dz) < 1e-4, 1e-4, dz); return rho * np.exp(-(p[2] - z0) / H) * H / k * (1 - np.exp(-np.minimum(t, 2e4) * k / H))
