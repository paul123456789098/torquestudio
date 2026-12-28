# cut long strips, lay every part flat in one square, keep the scale in texels per mm the same everywhere
import numpy as np
def chunks(p, L=118.):
    """split a part along u where it is longer than L mm. yields (verts idx, faces, uv in mm)"""
    uv = p.uv; f = p.f; u = uv[f][:, :, 0]; span = uv[:, 0].max()-uv[:, 0].min()
    if span <= L*1.05: yield np.arange(len(p.v)), f, uv; return
    n = int(np.ceil(span/L)); u0 = uv[:, 0].min(); c = np.clip(((u.mean(1)-u0)/span*n).astype(int), 0, n-1)
    for k in range(n):
        g = f[c == k]
        if len(g) == 0: continue
        ids, inv = np.unique(g, return_inverse=True); yield ids, inv.reshape(-1, 3), uv[ids]
def pack(rects, W, pad):
    """shelf packing, tallest first. rects: (w,h) in px. returns positions, flags for turned ones, used height"""
    R = []
    for i, (w, h) in enumerate(rects): R.append((i, w, h, False) if w >= h else (i, h, w, True))
    R.sort(key=lambda r: -r[2]); x = y = pad; sh = 0; pos = {}
    shelves = []
    for i, w, h, t in R:
        best = None
        for s in shelves:
            if s[2]+w+pad <= W and h <= s[1]: best = s if best is None or s[1] < best[1] else best
        if best is None: best = [y, h, pad]; shelves.append(best); y += h+pad
        pos[i] = (best[2], best[0], t); best[2] += w+pad
    return pos, y
def build(parts, size=4096, pad=6, lo=2., hi=60., skip=('lens', 'lensdark', 'lensbrown', 'mirror'), nosplit=False):
    """returns list of dict(name, mat, grp, v, n, mm, uv, f) and texels per mm"""
    items = []
    for p in parts:
        if p.mat in skip: items.append((p, np.arange(len(p.v)), p.f, None)); continue
        for ids, f, uv in (chunks(p) if not nosplit else [(np.arange(len(p.v)), p.f, p.uv)]): items.append((p, ids, f, uv))
    A = [(k, uv.min(0), uv.max(0)-uv.min(0)) for k, (p, ids, f, uv) in enumerate(items) if uv is not None]
    for _ in range(26):
        m = (lo+hi)/2; pos, H = pack([(max(d[0]*m, 2), max(d[1]*m, 2)) for _, _, d in A], size, pad)
        if H <= size and max(max(d)*m for _, _, d in A)+2*pad <= size: lo = m; best = (m, pos)
        else: hi = m
    m, pos = best; out = []
    for j, (k, mn, d) in enumerate(A):
        x, y, t = pos[j]; p, ids, f, uv = items[k]; q = (uv-mn)*m
        if t: q = np.stack([q[:, 1], (d[0]*m)-q[:, 0]], 1)
        items[k] = (p, ids, f, uv, (q+[x, y])/size)
    for it in items:
        p, ids, f = it[:3]; out.append(dict(name=p.name, mat=p.mat, grp=p.grp, v=p.v[ids], n=p.n[ids], mm=p.uv[ids], uv=it[4] if len(it) > 4 else p.uv[ids]*0, f=f))
    return out, m
