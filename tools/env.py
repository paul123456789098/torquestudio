# room.npy (linear light, bottom row first) -> env.avif (log2 code) + sky.json (where the light comes from: 256 directions, 4 for the moving picture)
import numpy as np, sys, json, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; a = np.load(src).astype(np.float64)[::-1]; H, W, _ = a.shape
LUM = np.array([.2627, .678, .0593]); u = (np.arange(W)+.5)/W; v = (np.arange(H)+.5)/H; ph = (u-.5)*2*np.pi; el = np.pi/2-v*np.pi; dw = 2*np.pi/W*np.pi/H*np.cos(el)[:, None]*np.ones((1, W))
D = np.stack([np.cos(el)[:, None]*np.cos(ph)[None], np.sin(el)[:, None]*np.ones((1, W)), np.cos(el)[:, None]*np.sin(ph)[None]], -1)
def E(img, n): n = np.array(n, float); n /= np.linalg.norm(n); c = np.clip(D@n, 0, None); return (img*(c*dw)[..., None]).sum((0, 1))/np.pi
# the first version's painted room, for the same exposure
def old():
    K = np.array([.535, .59, .675]); lin = lambda h: np.array([((int(h[i:i+2], 16)/255+.055)/1.055)**2.4 for i in (1, 3, 5)]); B = [('#cfc8bc', .5, 0, 0, 4, 20, 12, 24, 1)]
    for z in (1.6, 4.6, 7.6): B += [('#fff1dc', 13, -9.8, 1.6, z, .1, 7, 2.5, 0), ('#6b6256', .5, -9.7, 1.6, z, .12, .22, 2.6, 0)]
    B += [('#dfeaff', 2.4, 1, 5.9, 6, 9, .1, 6, 0), ('#6a4d33', .42, 0, -5.9, 4, 20, .1, 24, 0), ('#16262c', .35, 9.8, -.5, 6, .1, 8, 9, 0), ('#2a2622', .3, 2, -1, 15.6, 9, 8, .2, 0), ('#fff6ea', 2.2, -4, 1.5, 15.7, 3, 6, .2, 0)]
    T = np.full((H, W), 1e9); C = np.zeros((H, W, 3)); d = np.where(np.abs(D) < 1e-6, 1e-6, D)
    for c, i, x, y, z, w, h, e, back in B:
        lo = (np.array([x, y, z])-np.array([w, h, e])/2)/d; hi = (np.array([x, y, z])+np.array([w, h, e])/2)/d; tn = np.minimum(lo, hi).max(-1); tf = np.maximum(lo, hi).min(-1); t = np.where(tf > np.maximum(tn, 0), tf if back else tn, 1e9); t = np.where(t > 0, t, 1e9); m = t < T; T = np.where(m, t, T); C[m] = lin(c)*i*K
    return C
N_ = {'front': (0, 0, 1), 'left-front': (-.7, .3, .65), 'left': (-1, 0, .1), 'right': (1, 0, .1), 'right-front': (.7, 0, .7), 'up': (0, 1, .1), 'down': (0, -1, .1)}
if 'cal' in sys.argv:
    o = old(); [print(f'{k:12s} old', E(o, n).round(3), 'new', E(a, n).round(3), 'ratio', (E(o, n)/E(a, n)).round(3)) for k, n in N_.items()]
G = float(os.environ.get('G', 1.22)); l0 = a@LUM; c1 = a*(l0[..., None]/.8)**(G-1); k = np.array([.474, .488, .511])/E(c1, N_['front']); a = c1*k  # a little more contrast, white balance and exposure of the first version
[print(f'{q:12s} final', E(a, n).round(3)) for q, n in N_.items()]; print('peak', a.max().round(1)); x = a; code = (np.log2(np.maximum(x, 0)+2**-9)+9)/14.5; Image.fromarray((np.clip(code, 0, 1)*255+.5).astype(np.uint8)).save(f'{out}/env.avif', quality=int(os.environ.get('Q', 92)), subsampling='4:4:4', speed=2); print('avif', os.path.getsize(f'{out}/env.avif')//1024, 'KB'); dc = 2.**(np.asarray(Image.open(f'{out}/env.avif').convert('RGB')).astype(float)/255*14.5-9)-2**-9; print('decoded front', E(dc, N_['front']).round(3), 'left-front', E(dc, N_['left-front']).round(3), 'right', E(dc, N_['right']).round(3)); GN = (E(a, N_['front'])/E(dc, N_['front'])).round(4).tolist(); print('gain', GN)
# importance of a direction: its light times a floor, so that dim corners are looked at as well
f = 4 if W > 1200 else 2; b = a.reshape(H//f, f, W//f, f, 3).mean((1, 3)); h, w = b.shape[:2]; dD = D.reshape(H//f, f, W//f, f, 3).mean((1, 3)); L = b@LUM; el2 = np.pi/2-(np.arange(h)+.5)/h*np.pi; z = dD[..., 2]; P = L*np.cos(el2)[:, None]*(z > .03)*(.35+z); P /= P.sum()
def halton(i, base): r, f_ = 0., 1./base; 
def hal(n, base):
    r = np.zeros(n); i = np.arange(1, n+1); f_ = 1./base
    while i.any(): r += f_*(i % base); i = i//base; f_ /= base
    return r
N = 256; row = P.sum(1).cumsum(); r1, r2 = hal(N, 2), hal(N, 3); iy = np.searchsorted(row, r1).clip(0, h-1); S = []
for y, q in zip(iy, r2): c = P[y].cumsum()/P[y].sum(); ix = np.searchsorted(c, q).clip(0, w-1); d = dD[y, ix]; S.append(d/np.linalg.norm(d))
S = np.array(S); wt = 1/(.35+S[:, 2]); wt /= wt.mean()  # every sample carries the same light once this is divided out
rng = np.random.default_rng(3); X = S; best = None
for t in range(30):
    c = X[rng.choice(N, 4, replace=False)]
    for _ in range(40):
        g = (X@c.T).argmax(1); c = np.stack([(X[g == j]*wt[g == j, None]).sum(0) if (g == j).any() else c[j] for j in range(4)]); c /= np.linalg.norm(c, axis=1)[:, None]
    s = (X*c[g]).sum(1).sum(); 
    if best is None or s > best[0]: best = (s, c.copy(), np.array([wt[g == j].sum() for j in range(4)])/wt.sum())
print('clusters', best[1].round(2).tolist(), best[2].round(2)); json.dump({'g': GN, 'd': [[*map(lambda v_: round(float(v_), 3), d), round(float(q), 2)] for d, q in zip(S, wt)], 'k': [[*map(lambda v_: round(float(v_), 3), d), round(float(q), 3)] for d, q in zip(best[1], best[2])]}, open(f'{out}/../src/sky.json', 'w'), separators=(',', ':'))
print('share of the wall light by z of the direction', [(round(lo, 1), round(float((wt*S[:, 2])[(S[:, 2] >= lo) & (S[:, 2] < lo+.2)].sum()/(wt*S[:, 2]).sum()), 2)) for lo in (0, .2, .4, .6, .8)])
