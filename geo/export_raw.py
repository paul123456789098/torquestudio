# frames -> raw buffers for the packer
import sys, os, json, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atlas
from frames import ALL
from rest import settle
import tray as T
out = sys.argv[1]; os.makedirs(out, exist_ok=True); man = {}
SZ = dict(nulla=4096)
def solids(parts, glass=('lens','lensdark','lensbrown','mirror')):
    """make every body watertight and turned outwards (x-ray needs true thickness). parts sharing a name stem form one body"""
    import re
    from geo import Part
    G = {}
    for p in parts:
        st = re.sub(r'_(f|b|w\d+)(?=(_m)?$)', '', p.name) if re.search(r'_(f|b|w\d+)(_m)?$', p.name) else p.name
        if p.grp == 'tray': st = 'tray'
        G.setdefault((p.grp, st), []).append(p)
    extra = []; bad = []
    for (grp, st), ps in G.items():
        V = np.vstack([p.v for p in ps]); off = np.cumsum([0]+[len(p.v) for p in ps]); F = np.vstack([p.f+o for p, o in zip(ps, off)]); own = np.concatenate([np.full(len(p.f), i) for i, p in enumerate(ps)])
        _, first, inv = np.unique(np.round(V*200).astype(np.int64), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); g = inv[F]; ok = (g[:, 0] != g[:, 1]) & (g[:, 1] != g[:, 2]) & (g[:, 0] != g[:, 2]); P = V[first]
        def border(g):
            e = np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]); s = np.sign(e[:, 1]-e[:, 0]); a = np.sort(e, 1); key = a[:, 0].astype(np.int64)*10**7+a[:, 1]; u, ix = np.unique(key, return_inverse=True); b = np.bincount(ix.reshape(-1), weights=s); return u, b
        # turn single strips so that shared borders run in opposite directions
        for _ in range(3):
            for i in range(len(ps)):
                if len(ps) == 1: break
                gi = g[ok & (own == i)]; go = g[ok & (own != i)]; u, b = border(gi); q = dict(zip(u[b != 0], b[b != 0])); u2, b2 = border(go); r = dict(zip(u2[b2 != 0], b2[b2 != 0])); s = sum(v*r.get(k, 0) for k, v in q.items())
                if s > 0: m = own == i; F[m] = F[m][:, ::-1]; g = inv[F]; ps[i].f = ps[i].f[:, ::-1]
        u, b = border(g[ok])
        if (np.abs(b) == 2).any():      # closed, but some strips run the other way: walk over the faces and turn them
            gi = np.where(ok)[0]; ge = g[gi]; ed = {}
            for q, t in enumerate(ge):
                for x, y in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): ed.setdefault((min(x, y), max(x, y)), []).append((q, x < y))
            nb = [[] for _ in ge]
            for l in ed.values():
                if len(l) == 2: (p0, d0), (p1, d1) = l; nb[p0].append((p1, d0 == d1)); nb[p1].append((p0, d0 == d1))
            st_ = np.full(len(ge), -1)
            for r in range(len(ge)):
                if st_[r] >= 0: continue
                st_[r] = 0; sk = [r]
                while sk:
                    c = sk.pop()
                    for q, same in nb[c]:
                        if st_[q] < 0: st_[q] = st_[c] ^ (1 if same else 0); sk.append(q)
            fl = np.zeros(len(F), bool); fl[gi[st_ == 1]] = True; F[fl] = F[fl][:, ::-1]; g = inv[F]
            for i, p in enumerate(ps): p.f = F[own == i]-off[i]
            u, b = border(g[ok])
        u, b = border(g[ok]); h = [(int(k//10**7), int(k % 10**7), v) for k, v in zip(u, b) if v != 0]
        if h:            # close what is still open: walk the border, fan it
            nx = {}
            for a, c, v in h:
                if v > 0: nx.setdefault(c, []).append(a)     # the cap runs the other way
                else: nx.setdefault(a, []).append(c)
            loops = []
            while nx:
                a = next(iter(nx)); L = [a]
                while L[-1] in nx:
                    t = nx[L[-1]]; c = t.pop(); 
                    if not t: del nx[L[-1]]
                    if c == L[0]: break
                    L.append(c)
                if len(L) > 2: loops.append(L)
            for L in loops:
                pt = P[L]; c = pt.mean(0); n = np.cross(pt-c, np.roll(pt, -1, 0)-c).sum(0); n /= np.linalg.norm(n)+1e-12; k = len(L); extra.append(Part('cap_'+st, ps[0].mat, np.vstack([pt, c]), np.array([[j, (j+1) % k, k] for j in range(k)]), np.zeros((k+1, 2)), np.repeat([n], k+1, 0), grp)); extra[-1].body = (grp, st)
        A, B, C = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; vol = np.einsum('ij,ij->i', A, np.cross(B, C)).sum()/6
        for x in extra:
            if getattr(x, 'body', None) == (grp, st): a, b_, c_ = x.v[x.f[:, 0]], x.v[x.f[:, 1]], x.v[x.f[:, 2]]; vol += np.einsum('ij,ij->i', a, np.cross(b_, c_)).sum()/6
        if vol < 0:
            for p in ps+[x for x in extra if getattr(x, 'body', None) == (grp, st)]: p.f = p.f[:, ::-1]
        if abs(vol) < 1: bad.append((st, round(vol, 2)))
    for p in parts+extra:         # shading normals on the same side as the winding
        a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; fn = np.cross(b-a, c-a)
        sg = (fn*p.n[p.f].sum(1)).sum(1); vs = np.zeros(len(p.v)); np.add.at(vs, p.f.ravel(), np.repeat(sg, 3)); p.n = np.where(vs[:, None] < 0, -p.n, p.n)
    print('bodies', len(G), 'caps', len(extra), 'thin', bad); return parts+extra
def dump(name, items, extra):
    recs = []; buf = b''
    for it in items:
        v = it['v'].astype('<f4'); r = dict(name=it['name'], mat=it['mat'], grp=it['grp'], nv=len(v), nt=len(it['f']), at=len(buf))
        for a in (v, it['n'].astype('<f4'), it['uv'].astype('<f4'), it['mm'].astype('<f4')): buf += a.tobytes()
        buf += it['f'].astype('<u4').tobytes(); recs.append(r)
    open(f'{out}/{name}.raw', 'wb').write(buf); man[name] = dict(items=recs, **extra)
for k in ALL:
    d = ALL[k](); d['parts'] = solids(d['parts']); it, m = atlas.build(d['parts'], SZ.get(k, 2048)); 
    for i in it:                     # arms relative to their hinge
        if i['grp'] in ('tl', 'tr'): i['v'] = i['v']-np.array(d['pivot'])*[1 if i['grp'] == 'tl' else -1, 1, 1]
    R, lo, a = settle(d); W = np.vstack([p.v for p in d['parts']])
    dump(k, it, dict(pivot=[float(x) for x in d['pivot']], fold=list(d['fold']), rest=np.asarray(R).tolist(), lo=lo, ppmm=m, atlas=SZ.get(k, 2048)))
    np.savez_compressed(f'{out}/{k}_atlas.npz', names=np.array([i['name'] for i in it]), mats=np.array([i['mat'] for i in it]), grps=np.array([i['grp'] for i in it]), pivot=d['pivot'], fold=np.array(d['fold']), ppmm=m, **{f'{a}{j}': i[b].astype('f4') for j, i in enumerate(it) for a, b in (('v', 'v'), ('n', 'n'), ('uv', 'uv'), ('mm', 'mm'))}, **{f'f{j}': i['f'].astype('i4') for j, i in enumerate(it)})
ps = solids(T.tray()); it, m = atlas.build(ps, 2048, skip=(), nosplit=True)
for i in it: i['uv'] = np.stack([(i['v'][:, 0]+121.)/242., (i['v'][:, 2]+93.)/186.], 1)   # drawn from above
dump('tray', it, dict(ppmm=m, atlas=2048)); np.savez_compressed(f'{out}/tray_atlas.npz', names=np.array([i['name'] for i in it]), mats=np.array([i['mat'] for i in it]), grps=np.array([i['grp'] for i in it]), pivot=np.zeros(3), fold=np.zeros(2), ppmm=m, **{f'{a}{j}': i[b].astype('f4') for j, i in enumerate(it) for a, b in (('v', 'v'), ('n', 'n'), ('uv', 'uv'), ('mm', 'mm'))}, **{f'f{j}': i['f'].astype('i4') for j, i in enumerate(it)})
q = T.tray_lod(); dump('lod', [dict(name='lod', mat='pp', grp='tray', v=q.v, n=q.n, uv=q.uv*0, mm=q.uv, f=q.f)], {})
dump('low', [dict(name=p.name, mat='pp', grp='tray', v=p.v, n=p.n, uv=p.uv*0, mm=p.uv, f=p.f) for p in T.tray_low()], {})
import geo as Gm
def post():
    """barrier post: tube, black head with a slot for the tape, steel cap"""
    pr = lambda pts, r=1.2, k=5: Gm.bevel_prof([(1e-3, pts[0][1])]+pts+[(1e-3, pts[-1][1])], r, k)
    out = [Gm.revolve(pr([(31, -420), (31, -66)], .8), 'tube', 'steelp', 96, 'tray'), Gm.revolve(pr([(38, -66), (38, -58), (38, 58), (38, 66)], 2.2), 'head', 'blackened', 112, 'tray'), Gm.revolve(pr([(33, 66), (33, 73)], 2.6, 7), 'cap', 'steelp', 96, 'tray'), Gm.revolve(pr([(39.4, -52), (39.4, -47)], .8), 'ring1', 'steelp', 112, 'tray'), Gm.revolve(pr([(39.4, 47), (39.4, 52)], .8), 'ring2', 'steelp', 112, 'tray')]
    for p in out:
        p.v = np.stack([p.v[:, 0], p.v[:, 2], -p.v[:, 1]], 1); p.n = np.stack([p.n[:, 0], p.n[:, 2], -p.n[:, 1]], 1); a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; fn = np.cross(b-a, c-a); o = ((a+b+c)/3)*[1, 0, 1]
        if (fn*o).sum() < 0: p.f = p.f[:, ::-1]
        a, b, c = p.v[p.f[:, 0]], p.v[p.f[:, 1]], p.v[p.f[:, 2]]; fn = np.cross(b-a, c-a)
        if (fn*p.n[p.f].sum(1)).sum() < 0: p.n = -p.n
    return out
import bag as BG
bp, bh = BG.bag(); bp = solids(bp)
for p in solids(bh): p.f = p.f[:, ::-1]; bp.append(p)      # the inside of hollow things runs the other way
mm = {}
for p in bp: mm.setdefault(p.mat, []).append(p)
dump('bag', [dict(name=k, mat=k, grp='front', v=np.vstack([p.v for p in l]), n=np.vstack([p.n for p in l]), uv=np.zeros((sum(len(p.v) for p in l), 2)), mm=np.zeros((sum(len(p.v) for p in l), 2)), f=np.vstack([p.f+o for p, o in zip(l, np.cumsum([0]+[len(p.v) for p in l]))])) for k, l in mm.items()], dict(pivot=[0, 0, 0], fold=[0, 0], rest=[[1, 0, 0], [0, 1, 0], [0, 0, 1]], lo=0))
dump('post', [dict(name=p.name, mat=p.mat, grp='front', v=p.v, n=p.n, uv=p.uv*0, mm=p.uv, f=p.f) for p in post()], dict(pivot=[0, 0, 0], fold=[0, 0], rest=[[1, 0, 0], [0, 1, 0], [0, 0, 1]], lo=0))
json.dump(man, open(f'{out}/man.json', 'w')); print({k: (sum(i['nv'] for i in v['items']), round(v.get('ppmm', 0), 1)) for k, v in man.items()})
