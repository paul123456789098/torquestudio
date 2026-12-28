# Geometry kit for the Obskura frames. Units: millimetres. x: right as seen from the front, y: up, z: towards the viewer.
import numpy as np
from math import pi

def nrm(a, axis=-1):
    l = np.linalg.norm(a, axis=axis, keepdims=True); l[l < 1e-12] = 1; return a / l

# ---------- curves ----------
def spline_closed(P, n, sharp=None):
    """closed curve through points: centripetal Catmull-Rom sampled to n points, uniform in arc length"""
    P = np.asarray(P, float); m = len(P); out = []
    for i in range(m):
        p0, p1, p2, p3 = P[(i-1) % m], P[i], P[(i+1) % m], P[(i+2) % m]
        out.append(_cr(p0, p1, p2, p3, 40))
    C = np.concatenate(out); return resample(C, n, True)

def _cr(p0, p1, p2, p3, k, a=.5):
    t0 = 0.; t1 = t0 + max(np.linalg.norm(p1-p0), 1e-6)**a; t2 = t1 + max(np.linalg.norm(p2-p1), 1e-6)**a; t3 = t2 + max(np.linalg.norm(p3-p2), 1e-6)**a
    t = np.linspace(t1, t2, k, endpoint=False)[:, None]
    A1 = (t1-t)/(t1-t0)*p0 + (t-t0)/(t1-t0)*p1; A2 = (t2-t)/(t2-t1)*p1 + (t-t1)/(t2-t1)*p2; A3 = (t3-t)/(t3-t2)*p2 + (t-t2)/(t3-t2)*p3
    B1 = (t2-t)/(t2-t0)*A1 + (t-t0)/(t2-t0)*A2; B2 = (t3-t)/(t3-t1)*A2 + (t-t1)/(t3-t1)*A3
    return (t2-t)/(t2-t1)*B1 + (t-t1)/(t2-t1)*B2

def spline_open(P, n):
    P = np.asarray(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    for i in range(1, len(Q)-2): out.append(_cr(Q[i-1], Q[i], Q[i+1], Q[i+2], 40))
    C = np.vstack([np.concatenate(out), P[-1:]]); return resample(C, n, False)

def resample(C, n, closed):
    D = np.vstack([C, C[:1]]) if closed else C
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]
    t = np.linspace(0, s[-1], n, endpoint=not closed)
    return np.stack([np.interp(t, s, D[:, k]) for k in range(D.shape[1])], 1)

def smooth_closed(C, it=6):
    for _ in range(it): C = .25*np.roll(C, 1, 0) + .5*C + .25*np.roll(C, -1, 0)
    return C

def arclen(C, closed=False):
    D = np.vstack([C, C[:1]]) if closed else C
    return np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]

def paired(Pa, Pb, n):
    """two closed curves through matched stations, sampled together so sample i of one faces sample i of the other"""
    Pa = np.asarray(Pa, float); Pb = np.asarray(Pb, float); m = len(Pa); a = []; b = []
    for i in range(m):
        I = [(i-1) % m, i, (i+1) % m, (i+2) % m]
        a.append(_cr(*Pa[I], 40)); b.append(_cr(*Pb[I], 40))
    a = np.concatenate(a); b = np.concatenate(b); mid = (a+b)/2
    s = arclen(mid, True); t = np.linspace(0, s[-1], n, endpoint=False)
    A = np.vstack([a, a[:1]]); B = np.vstack([b, b[:1]])
    f = lambda D: np.stack([np.interp(t, s, D[:, k]) for k in range(2)], 1)
    return f(A), f(B)

# ---------- mesh container ----------
class Part:
    def __init__(s, name, mat, v, f, uv=None, n=None, grp='front'):
        s.name = name; s.mat = mat; s.v = np.asarray(v, float); s.f = np.asarray(f, int); s.grp = grp
        s.uv = np.zeros((len(s.v), 2)) if uv is None else np.asarray(uv, float)
        s.n = vnormals(s.v, s.f) if n is None else np.asarray(n, float)
    def map(s, fn):
        s.v = fn(s.v); s.n = vnormals(s.v, s.f); return s
    def rigid(s, R=None, t=None):
        if R is not None: s.v = s.v @ np.asarray(R).T; s.n = s.n @ np.asarray(R).T
        if t is not None: s.v = s.v + np.asarray(t, float)
        return s
    def mirror(s, name=None, grp=None):
        v = s.v * [-1, 1, 1]; n = s.n * [-1, 1, 1]
        return Part(name or s.name + '_m', s.mat, v, s.f[:, ::-1], s.uv.copy(), n, grp or s.grp)
    def copy(s): return Part(s.name, s.mat, s.v.copy(), s.f.copy(), s.uv.copy(), s.n.copy(), s.grp)

def vnormals(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; fn = np.cross(b-a, c-a); n = np.zeros_like(v)
    for k in range(3): np.add.at(n, f[:, k], fn)
    return nrm(n)

def grid(P, cu, cv, uv, name, mat, grp='front', flip=False):
    """P: (U,V,3). cu / cv: closed in that direction. A closed direction gets its seam vertices doubled so the uv stays clean"""
    if cu: P = np.concatenate([P, P[:1]], 0)
    if cv: P = np.concatenate([P, P[:, :1]], 1)
    U, V = P.shape[:2]; idx = np.arange(U*V).reshape(U, V)
    a, b, c, d = idx[:-1, :-1].ravel(), idx[1:, :-1].ravel(), idx[1:, 1:].ravel(), idx[:-1, 1:].ravel()
    f = np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)])
    if flip: f = f[:, ::-1]
    v = P.reshape(-1, 3); n = vnormals(v, f)
    N = n.reshape(U, V, 3)
    if cu: m = nrm(N[0]+N[-1]); N[0] = m; N[-1] = m
    if cv: m = nrm(N[:, 0]+N[:, -1]); N[:, 0] = m; N[:, -1] = m
    ar = np.linalg.norm(np.cross(v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]]), axis=1); f = f[ar > 1e-10]
    return Part(name, mat, v, f, uv.reshape(-1, 2), N.reshape(-1, 3), grp)

def rrect(hw, hh, r, k=6, side=(3, 3)):
    """rounded rectangle outline, counter-clockwise, as (x,y) and perimeter position; same count for any size"""
    r = min(r, hw*.999, hh*.999); pts = []
    cs = [(hw-r, hh-r, 0), (-hw+r, hh-r, 90), (-hw+r, -hh+r, 180), (hw-r, -hh+r, 270)]
    for q, (cx, cy, a0) in enumerate(cs):
        a = np.radians(np.linspace(a0, a0+90, k+1)); arc = np.stack([cx+r*np.cos(a), cy+r*np.sin(a)], 1); pts.append(arc)
        nx = cs[(q+1) % 4]; b = np.radians(nx[2]); nxt = np.array([nx[0]+r*np.cos(b), nx[1]+r*np.sin(b)]); m = side[q % 2]
        t = np.linspace(0, 1, m+2)[1:-1, None]; pts.append(arc[-1]*(1-t)+nxt*t)
    return np.concatenate(pts)

def loft(C, H, T, h, t, r, name, mat, grp='front', closed=False, cap=(0, 0), k=6, side=(4, 4), crown=0., flip=False):
    """sweep a rounded rectangle along C. H: height axis, T: thickness axis (unit vectors per sample); h,t: half sizes; cap: rounded end lengths"""
    n = len(C); h = np.broadcast_to(np.asarray(h, float), n).copy(); t = np.broadcast_to(np.asarray(t, float), n).copy(); r = np.broadcast_to(np.asarray(r, float), n).copy()
    if not closed and (cap[0] or cap[1]):
        # extra rows that close the end like the edge of a coin
        q = 12; rows = []
        def end(i, ln, sgn):
            tan = nrm((C[1]-C[0] if i == 0 else C[-1]-C[-2])[None])[0]*sgn; out = []
            if ln < t[i]*1.6:                      # a short edge: every side rounds by the same amount
                for a in np.linspace(0, pi/2, 7)[1:]:
                    dr = ln*(1-np.cos(a)); out.append((C[i]+tan*ln*np.sin(a), H[i], T[i], max(h[i]-dr, 1e-3), max(t[i]-dr, 1e-3), max(r[i]-dr*.6, 1e-3)))
                return out
            for a in np.linspace(0, pi/2*.985, q+1)[1:]:      # a paddle end: the outline is half an ellipse, the thickness only softens
                k1 = np.cos(a); e = 1-np.sin(a); tt_ = t[i]*(1-.42*(1-k1)**3)
                out.append((C[i]+tan*ln*np.sin(a), H[i], T[i], max(h[i]*k1, 2e-2), tt_, min(r[i], max(h[i]*k1, 2e-2)*.95, tt_*.95)))
            return out
        a = end(0, cap[0], -1)[::-1] if cap[0] else []; b = end(-1, cap[1], 1) if cap[1] else []
        mid = [(C[i], H[i], T[i], h[i], t[i], r[i]) for i in range(n)]; al = a+mid+b
        C, H, T = (np.array([x[j] for x in al]) for j in range(3)); h, t, r = (np.array([x[j] for x in al]) for j in (3, 4, 5)); n = len(C)
    P = []; per = []
    for i in range(n):
        o = rrect(t[i], h[i], r[i], k, side)
        if crown: o[:, 0] += np.sign(o[:, 0])*crown*(1-(o[:, 1]/h[i])**2)*(np.abs(o[:, 0]) > t[i]*.98)
        P.append(C[i]+o[:, :1]*T[i]+o[:, 1:]*H[i])
        if i == n//2: per = np.r_[arclen(o, True)]
    P = np.array(P); s = arclen(C, closed); U = n+1 if closed else n
    uv = np.stack(np.meshgrid(s[:U], per, indexing='ij'), -1)
    p = grid(P, closed, True, uv, name, mat, grp, flip)
    if not closed:  # flat lids
        V = P.shape[1]
        for e, row in ((0, P[0]), (1, P[-1])):
            base = len(p.v); c = row.mean(0); ring = np.arange(V)
            nn = nrm(np.cross(row[1]-row[0], row[V//3]-row[0])[None])[0]; tan = (C[0]-C[1]) if e == 0 else (C[-1]-C[-2]); nn = nn*np.sign(nn@tan)
            f = np.stack([np.full(V, base+V), base+ring, base+(ring+1) % V], 1)
            q = np.cross(row[0]-c, row[1]-c)@nn
            if q < 0: f = f[:, ::-1]
            p.v = np.vstack([p.v, row, c[None]]); p.n = np.vstack([p.n, np.repeat(nn[None], V+1, 0)]); p.f = np.vstack([p.f, f])
            p.uv = np.vstack([p.uv, np.stack([(row-c)@H[e*-1], (row-c)@T[e*-1]], 1), [[0, 0]]])
    return p

def revolve(prof, name, mat, seg=48, grp='front', slot=None):
    """profile [(r, z)...] around z. uv: angle*r, length"""
    prof = np.asarray(prof, float); a = np.linspace(0, 2*pi, seg, endpoint=False)
    P = np.stack([np.stack([r*np.cos(a), r*np.sin(a), np.full(seg, z)], 1) for r, z in prof], 1)
    s = arclen(prof); uv = np.stack(np.meshgrid(np.linspace(0, 2*pi*prof[:, 0].max(), seg+1), s, indexing='ij'), -1)
    return grid(P, True, False, uv, name, mat, grp)

def bevel_prof(pts, r, k=4):
    """round every inner corner of a profile polyline"""
    pts = [np.asarray(p, float) for p in pts]; out = [pts[0]]
    for i in range(1, len(pts)-1):
        a, b, c = pts[i-1], pts[i], pts[i+1]; u = nrm((a-b)[None])[0]; w = nrm((c-b)[None])[0]
        d = min(r, np.linalg.norm(a-b)*.49, np.linalg.norm(c-b)*.49); p, q = b+u*d, b+w*d
        for t in np.linspace(0, 1, k+1): out.append((1-t)**2*p+2*(1-t)*t*b+t*t*q)
    out.append(pts[-1]); return np.array(out)

def frame_to(z, x=None):
    """rotation whose third column is z"""
    z = nrm(np.asarray(z, float)[None])[0]; x = np.array([1., 0, 0]) if x is None else np.asarray(x, float)
    if abs(x@z) > .95: x = np.array([0, 1., 0])
    y = nrm(np.cross(z, x)[None])[0]; x = np.cross(y, z); return np.stack([x, y, z], 1)

def screw(r, depth, kind, at, axis, name, mat='steel', grp='front', rot=0.):
    """a turned head with a slot, a hexalobe or a hex socket cut into it"""
    h = .42*r; b = .16*r
    R = frame_to(axis)
    c, s = np.cos(rot), np.sin(rot); R = R @ np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    seg = 96; a = np.linspace(0, 2*pi, seg, endpoint=False)
    if kind == 'torx': rs = r*(.50+.075*np.cos(6*a)); dz = .55*r
    elif kind == 'hex':
        k = (a+pi/6) % (pi/3)-pi/6; rs = r*.46/np.cos(k); dz = .55*r
    else: rs = None
    parts = []
    if rs is not None:
        rows = [(np.full(seg, r), -depth), (np.full(seg, r), h-b)]
        for t in np.linspace(0, pi/2, 5)[1:]: rows.append((np.full(seg, r-b+b*np.cos(t)), h-b+b*np.sin(t)))
        rows += [(rs*1.06, h), (rs, h-.05*r), (rs*.985, h-dz)]; rows.append((rs*.0+1e-4, h-dz-.08*r))
        P = np.stack([np.stack([q*np.cos(a), q*np.sin(a), np.full(seg, z)], 1) for q, z in rows], 1)
        # double the rows where the edge must stay crisp
        uv = np.stack(np.meshgrid(np.linspace(0, 2*pi*r, seg+1), np.linspace(0, 2*r, P.shape[1]), indexing='ij'), -1)
        p = grid(P, True, False, uv, name, mat, grp); parts.append(p)
    else:
        # slotted: head as a height field on a polar grid
        nr = 26; rr = np.r_[np.linspace(0, r-b, nr), r-b+b*np.sin(np.linspace(0, pi/2, 6))[1:]]; w = .13*r
        rows = []
        for q in rr:
            z = np.full(seg, h if q <= r-b else h-b+np.sqrt(max(b*b-(q-r+b)**2, 0)))
            x = q*np.cos(a); y = q*np.sin(a); d = np.clip((w-np.abs(y))/(.05*r), 0, 1); z = z-d*.5*r*(np.abs(x) < r*1.2)
            rows.append(np.stack([x, y, z], 1))
        rows.append(np.stack([r*np.cos(a), r*np.sin(a), np.full(seg, -depth)], 1))
        P = np.stack(rows, 1); uv = np.stack(np.meshgrid(np.linspace(0, 2*pi*r, seg+1), np.linspace(0, 2*r, P.shape[1]), indexing='ij'), -1)
        p = grid(P, True, False, uv, name, mat, grp, flip=True); parts.append(p)
    p = parts[0]; p.v = p.v @ R.T + np.asarray(at, float); p.n = p.n @ R.T
    return p

def cyl(r, h, at, axis, name, mat, bev=.15, seg=56, grp='front'):
    pr = bevel_prof([(1e-3, h/2), (r, h/2), (r, -h/2), (1e-3, -h/2)], bev, 3); p = revolve(pr[::-1], name, mat, seg, grp); R = frame_to(axis)
    p.v = p.v @ R.T + np.asarray(at, float); p.n = vnormals(p.v, p.f)
    # flat faces stay flat
    return p

def box(size, r, at, R, name, mat, grp='front', k=4):
    """rounded box as a loft along its longest side"""
    sx, sy, sz = [s/2 for s in size]; n = 6
    C = np.stack([np.zeros(n), np.zeros(n), np.linspace(-sz+r, sz-r, n)], 1); H = np.repeat([[0, 1., 0]], n, 0); T = np.repeat([[1., 0, 0]], n, 0)
    p = loft(C, H, T, sy, sx, r, name, mat, grp, cap=(r*.98, r*.98), k=k, side=(3, 3)); R = np.eye(3) if R is None else R
    R = np.asarray(R, float)
    if np.linalg.det(R) < 0: R = R*[1, 1, -1]
    p.v = p.v @ R.T + np.asarray(at, float); p.n = p.n @ R.T
    return p

# ---------- plates: an outline with holes, bent over a surface, all edges rounded ----------
def inside(poly, q):
    x, y = q[:, 0], q[:, 1]; c = np.zeros(len(q), bool); px, py = poly[:, 0], poly[:, 1]; j = len(poly)-1
    for i in range(len(poly)):
        k = ((py[i] > y) != (py[j] > y)); 
        with np.errstate(divide='ignore', invalid='ignore'): c ^= k & (x < (px[j]-px[i])*(y-py[i])/(py[j]-py[i]+1e-30)+px[i])
        j = i
    return c

def offset_curve(C, d, inward=True):
    """closed curve moved along its normal; positive d moves into the material side given by orientation (ccw: left)"""
    t = nrm(np.roll(C, -1, 0)-np.roll(C, 1, 0)); n = np.stack([-t[:, 1], t[:, 0]], 1); return C+n*d, n

def area2(C): x, y = C[:, 0], C[:, 1]; return .5*np.sum(x*np.roll(y, -1)-np.roll(x, -1)*y)

def cdt(pts, edges):
    import bpy
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    r = delaunay_2d_cdt([Vector(p) for p in pts.tolist()], [tuple(e) for e in edges.tolist()], [], 0, 1e-7)
    return np.array([tuple(v) for v in r[0]]), np.array(r[2], int), r[3]

def region_mesh(loops, rings, step):
    """triangulate outer loop minus holes, with vertex rows at the given distances from every edge.
       returns points, triangles, distance (rounded rows only, inf inside), outward edge normal"""
    from scipy.spatial import cKDTree
    P = []; E = []; D = []; N = []; base = 0; bd = []
    for li, L in enumerate(loops):
        L = L if (area2(L) > 0) == (li == 0) else L[::-1]          # outer ccw, holes cw: the material is always on the left
        loops[li] = L
        for d in rings:
            Q, n = offset_curve(L, d); m = len(Q); P.append(Q); D.append(np.full(m, d)); N.append(-n)
            i = np.arange(m); E.append(np.stack([i, (i+1) % m], 1)+base); base += m
        bd.append(L)
    allb = np.concatenate(bd); tree = cKDTree(allb)
    lo, hi = loops[0].min(0), loops[0].max(0); gx = np.arange(lo[0], hi[0], step); gy = np.arange(lo[1], hi[1], step*.866)
    X, Y = np.meshgrid(gx, gy); X = X+(np.arange(len(gy)) % 2)[:, None]*step/2; q = np.stack([X.ravel(), Y.ravel()], 1)
    ok = inside(loops[0], q)
    for h in loops[1:]: ok &= ~inside(h, q)
    q = q[ok]; d, _ = tree.query(q); q = q[d > rings[-1]+step*.55]
    P.append(q); D.append(np.full(len(q), np.inf)); N.append(np.zeros((len(q), 2)))
    P = np.concatenate(P); D = np.concatenate(D); N = np.concatenate(N); E = np.concatenate(E)
    V, F, _ = cdt(P, E)
    tr = cKDTree(P); dd, ii = tr.query(V); D = D[ii]; N = N[ii]
    c = V[F].mean(1); ok = inside(loops[0], c)
    for h in loops[1:]: ok &= ~inside(h, c)
    F = F[ok]; a = V[F]; e1 = a[:, 1]-a[:, 0]; e2 = a[:, 2]-a[:, 0]; s = e1[:, 0]*e2[:, 1]-e1[:, 1]*e2[:, 0]; F[s < 0] = F[s < 0][:, ::-1]
    return V, F, D, N, loops

def rings_for(r, k=5): return r*(1-np.cos(np.linspace(0, pi/2, k+1)))

def plate(loops, T, rf, rb, surf, name, mat, step=1.4, grp='front', k=5, off=0., thick=None):
    """surf(xy) -> point, unit normal. T: thickness. rf, rb: edge radius front and back"""
    out = []; hw = {}
    for side, r in ((1, rf), (-1, rb)):
        rg = np.r_[rings_for(r, k), r*1.35, r*1.9]
        V, F, D, N, loops = region_mesh([l.copy() for l in loops], rg, step)
        dd = np.minimum(D, r); th = np.arccos(np.clip(1-dd/r, -1, 1))       # 0 at the wall, 90 on the face
        S, Nn = surf(V); t = (T if thick is None else thick(V))/2
        z = t-r+r*np.sin(th); P = S+Nn*(off+side*z)[:, None]
        # outward direction in 3d for the edge normal
        e = 1e-3; Sx, _ = surf(V+N*e); B = nrm(Sx-S); m = np.isfinite(D)
        nn = Nn*side*np.sin(th)[:, None]+B*np.cos(th)[:, None]*m[:, None]; nn = nrm(nn)
        if side < 0: F = F[:, ::-1]
        out.append(Part(name+('_f' if side > 0 else '_b'), mat, P, F, V.copy(), nn, grp)); hw[side] = (r, t)
    # walls
    for li, L in enumerate(loops):
        S, Nn = surf(L); tt = (np.full(len(L), T) if thick is None else thick(L))/2
        z0 = tt-rf; z1 = -(tt-rb); W = []
        for q in np.linspace(0, 1, 4): W.append(S+Nn*(off+z0*(1-q)+z1*q)[:, None])
        W = np.stack(W, 1); s = arclen(L, True); uv = np.stack(np.meshgrid(s, np.linspace(0, T, 4), indexing='ij'), -1)
        out.append(grid(W, True, False, uv, f'{name}_w{li}', mat, grp, flip=True))
    return out

def lens(loop, surf, off, T, name, mat='lens', step=1.6, grp='front', r=.12):
    ps = plate([loop], T, r, r, surf, name, mat, step, grp, k=3, off=off); return ps

def merge(ps, name, mat=None, grp=None):
    v = []; f = []; uv = []; n = []; b = 0
    for p in ps: v.append(p.v); f.append(p.f+b); uv.append(p.uv); n.append(p.n); b += len(p.v)
    return Part(name, mat or ps[0].mat, np.vstack(v), np.vstack(f), np.vstack(uv), np.vstack(n), grp or ps[0].grp)
