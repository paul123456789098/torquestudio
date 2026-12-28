# security tray, belt patch. y is up here, x along the belt, z towards the viewer. mm
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
A, Bh, R = 121., 93., 27.
def rr_loop(d, y, per=72, a=A, b=Bh, r=R):
    """rounded rectangle at inset d, equal number of samples per side and corner"""
    hw, hh, q = a-d, b-d, max(r-d, 3.); o = rrect(hw, hh, q, 14, (40, 28)); return np.stack([o[:, 0], np.full(len(o), y), -o[:, 1]], 1)
def strip(prof, name, mat, grp='tray', loop=rr_loop):
    P = np.stack([loop(d, y) for d, y in prof], 1); s = arclen(P[:, 0], True); w = arclen(np.asarray(prof, float)); uv = np.stack(np.meshgrid(s, w, indexing='ij'), -1); return grid(P, True, False, uv, name, mat, grp)
def fl(prof, r, k=6): return bevel_prof(prof, r, k)
def tray():
    ps = []
    inner = np.vstack([fl([(7., 52.), (11.2, 52.), (17.6, 2.4), (27., 2.4)], 6.5, 8)]);
    ps.append(strip(inner, 'inner', 'pp'))
    rim = fl([(0., 43.), (0., 52.), (7., 52.)], 2.3, 7); ps.append(strip(rim, 'rim', 'pp'))
    under = fl([(0., 43.), (2.4, 43.), (2.4, 49.5), (13.4, 49.5), (19.8, 0.), (29., 0.)], 2.0, 4); ps.append(strip(under, 'under', 'pp'))
    # floor and bottom
    L = rr_loop(27., 2.4); q = L[:, [0, 2]]*[1, -1]; V, F, D, N, _ = region_mesh([q], np.array([0., .5]), 9.)
    ps.append(Part('floor', 'pp', np.stack([V[:, 0], np.full(len(V), 2.4), -V[:, 1]], 1), F, V.copy(), np.repeat([[0, 1., 0]], len(V), 0), 'tray'))
    L = rr_loop(29., 0.); q = L[:, [0, 2]]*[1, -1]; V, F, D, N, _ = region_mesh([q], np.array([0., .5]), 14.)
    ps.append(Part('bottom', 'pp', np.stack([V[:, 0], np.full(len(V), 0.), -V[:, 1]], 1), F[:, ::-1], V.copy(), np.repeat([[0, -1., 0]], len(V), 0), 'tray'))
    # make every strip face outwards
    for p in ps[:3]:
        a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; n = np.cross(b-a, c-a); m = (a+b+c)/3
        want = np.stack([m[:, 0]*0, np.ones(len(m)), m[:, 2]*0], 1) if p.name != 'under' else -np.stack([m[:, 0]*0, np.ones(len(m)), m[:, 2]*0], 1)
        if (n*want).sum() < 0: p.f = p.f[:, ::-1]; p.n = -p.n
    return ps
def tray_lod(per=6, mid=(5, 4)):
    """rim and upper wall only, for the stacks"""
    def loop(d, y): hw, hh, q = A-d, Bh-d, max(R-d, 3.); o = rrect(hw, hh, q, per, mid); return np.stack([o[:, 0], np.full(len(o), y), -o[:, 1]], 1)
    prof = np.vstack([fl([(4., 38.), (2.4, 43.), (0., 43.), (0., 52.), (11.2, 52.), (15., 26.)], 2.2, 2)]); p = strip(prof, 'lod', 'pp', loop=loop)
    a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; n = np.cross(b-a, c-a); m = (a+b+c)/3
    top = np.abs(m[:, 1]-52) < .2
    if (n[top][:, 1]).sum() < 0: p.f = p.f[:, ::-1]; p.n = -p.n
    return p
def tray_low(per=5, mid=(3, 2)):
    """a whole tray for the ones in the air"""
    def loop(d, y): hw, hh, q = A-d, Bh-d, max(R-d, 3.); o = rrect(hw, hh, q, per, mid); return np.stack([o[:, 0], np.full(len(o), y), -o[:, 1]], 1)
    ps = []
    for nm, prof, sg in (('in', fl([(27., 2.4), (17.6, 2.4), (11.2, 52.), (0., 52.), (0., 43.), (2.6, 43.)], 2.2, 2), 1), ('out', fl([(2.6, 43.), (12.6, 43.), (19.8, 0.), (29., 0.)], 1.6, 2), -1)):
        p = strip(np.asarray(prof), nm, 'pp', loop=loop); a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; n = np.cross(b-a, c-a)
        if n[:, 1].sum()*sg < 0: p.f = p.f[:, ::-1]
        a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; n = np.cross(b-a, c-a)
        if (n*p.n[p.f].sum(1)).sum() < 0: p.n = -p.n
        ps.append(p)
    for nm, d, y, sg in (('fl', 27., 2.4, 1), ('bt', 29., 0., -1)):
        L = loop(d, y); k = len(L); V = np.vstack([L, L.mean(0)]); F = np.array([[j, (j+1) % k, k] for j in range(k)]); n = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]])[:, 1].sum()
        if n*sg < 0: F = F[:, ::-1]
        ps.append(Part(nm, 'pp', V, F, V[:, [0, 2]].copy(), np.repeat([[0, float(sg), 0]], k+1, 0), 'tray'))
    return ps
if __name__ == '__main__':
    ps = tray(); o = {'pivot': np.zeros(3), 'fold': np.zeros(2), 'names': np.array([p.name for p in ps]), 'mats': np.array([p.mat for p in ps]), 'grps': np.array([p.grp for p in ps])}
    for i, p in enumerate(ps): o[f'v{i}'] = p.v.astype('f4'); o[f'n{i}'] = p.n.astype('f4'); o[f'uv{i}'] = p.uv.astype('f4'); o[f'f{i}'] = p.f.astype('i4'); print(p.name, len(p.v), len(p.f), p.v.min(0), p.v.max(0))
    np.savez_compressed(sys.argv[1], **o); q = tray_lod(); print('lod', len(q.v), len(q.f))
