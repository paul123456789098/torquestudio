# the other shots -> pictures and numbers for the page.  python3 pack3.py s4 s5 ... [draft]
from comp import *; from enc import *; from pack1 import camn, holo
import skies2
O = '/home/claude/film/out/'
def smooth(z, w=300, h=None, k=1.): # one over distance, holes filled, soft
    h = h or round(w * z.shape[0] / z.shape[1]); q = np.where(z > 1e6, 0, 1 / np.maximum(z, 1e-3)).astype('f4'); W = (q > 0).astype('f4'); q, W = [cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA) for x in (q, W)]; s = 3.; q, W = cv2.GaussianBlur(q, (0, 0), 1.6 * k), cv2.GaussianBlur(W, (0, 0), 1.6 * k)
    for _ in range(9): bq, bw = cv2.GaussianBlur(q, (0, 0), s), cv2.GaussianBlur(W, (0, 0), s); a = np.clip(1 - W, 0, 1); q = q + a * bq * (bw > 1e-5); W = W + a * bw; s *= 1.5
    return q / np.maximum(W, 1e-7)
def sky_(k, name, w=1500, h=820, crf=18): q = skies2.Q[k]; return dict(az=[q['az'][0], q['az'][0] + (q['az'][1] - q['az'][0]) * .8], el=list(q['el']), g=light(skies2.make(k, w, h), name, crf, None, 6.))
def near_soft(x, v0, s): # the ground right before the lens is out of focus
    h, w = x.shape[:2]; v = np.clip((np.arange(h) / h - v0) / (1 - v0), 0, 1); sig = s * v ** 1.3; L = [0, .8, 1.6, 3.2, 6.4]; B = [x] + [cv2.GaussianBlur(x, (0, 0), q) for q in L[1:]]; o = np.zeros_like(x)
    for i in range(len(L)):
        a = L[i - 1] if i else -1; b = L[i + 1] if i + 1 < len(L) else 99; t = np.where(sig <= L[i], np.clip((sig - a) / (L[i] - a), 0, 1), np.clip((b - sig) / (b - L[i]), 0, 1)).astype('f4'); o += B[i] * t.reshape(-1, *([1] * (x.ndim - 1)))
    return o
def row_fix(L, z, n, path): # the bare earth goes (the field behind shows instead), the name on the bare metal box is painted in cream
    from kit import rotz, roty
    c = chans(path + '_z.exr'); i = [v for q, v in c.items() if q.startswith(('Object Index', 'IndexOB', 'Id'))][0]; i = i.reshape(i.shape[0], i.shape[1], -1)[..., 0]; h, w = z.shape; own = np.abs(i - 2) < .5; tx = n['tx']; ty = tx * h / w; v = (2 * (np.arange(h) + .5) / h - 1)[:, None] * ty; soil = (np.abs(1.36 - v * z) < .02) & ~own & (z < 1e6); soil = cv2.GaussianBlur(cv2.morphologyEx(soil.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype('f4'), (0, 0), .6); k = 1 - soil
    for q in L: L[q] = L[q] * (k if L[q].ndim == 2 else k[..., None])
    gg = np.random.default_rng(9); W_, STEP = .082, .74
    for b in range(16):
        yaw, tilt = gg.normal(0, .035), gg.normal(0, .022); gg.normal(0, .01); gg.normal(0, .08); gg.normal(0, .02)
        if b != 5: continue
        R = rotz(yaw) @ roty(tilt); o = np.array([n['x0'] + b * STEP, 0, n['zs'][b]]); lw, lh, cx, cz = .312, .104, -.008, .070; P = np.array([(cx - lw / 2, -W_ * 1.013, cz + lh / 2), (cx + lw / 2, -W_ * 1.013, cz + lh / 2), (cx + lw / 2, -W_ * 1.013, cz - lh / 2), (cx - lw / 2, -W_ * 1.013, cz - lh / 2)]) @ R.T + o; X = P - np.array([n['k'], -2.62, 1.36]); u = (.5 + .5 * X[:, 0] / X[:, 1] / tx) * w; r = (.5 - .5 * X[:, 2] / X[:, 1] / ty) * h
        if u.max() < 0 or u.min() > w: continue
        A = cv2.imread('/home/claude/film/tex/labels/%02d.png' % b, -1); A = (A[..., 3] if A.ndim == 3 and A.shape[2] == 4 else A if A.ndim == 2 else A[..., 0]).astype('f4') / 255; H = cv2.getPerspectiveTransform(np.float32([[0, 0], [A.shape[1], 0], [A.shape[1], A.shape[0]], [0, A.shape[0]]]), np.stack([u, r], 1).astype(np.float32)); m = cv2.warpPerspective(cv2.GaussianBlur(A, (0, 0), A.shape[1] / (u.max() - u.min()) * .45), H, (w, h), flags=cv2.INTER_LINEAR) * own
        q = cv2.erode(((np.abs(i - 2) < .5) & (z > 2.45) & (z < 2.66)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; lum = L['sky'].mean(-1) + L['sun'].mean(-1); t = lum > np.percentile(lum[q], 80)
        for l in ('sky', 'sun'): col = np.median(L[l][q & t], 0) * 1.05; L[l][:] = L[l] * (1 - m[..., None]) + col * m[..., None]
def s3(D, keys, W=2400, back='back', flag='flag'):
    n = None; ks = []
    for i, f in enumerate(keys):
        n = json.load(open(D + f + '.json')); n['obj'] = n['cam']; n['kind'] = 'PERSP'; json.dump(n, open('/tmp/_k.json', 'w')); [os.path.lexists('/tmp/_k' + e) and os.remove('/tmp/_k' + e) for e in ('.exr', '_z.exr')]; os.symlink(D + f + '.exr', '/tmp/_k.exr'); os.symlink(D + f + '_z.exr', '/tmp/_k_z.exr'); d = holo('/tmp/_k', 's3_r%d' % i, mixf=lambda L: L['sky'] * np.float32([.92, 1., 1.05]) * 1.15 + L['sun'] * 1.7, lamp=False, crf=22, zf=2, keep=2, pane=(2.9, .56), fix=row_fix); d['k'] = n['k']; ks.append(d)
    B = layers(D + back); z = dist(D + back); nb = json.load(open(D + back + '.json')); g = [light(B['sun'], 's3_bs', 22), light(B['sky'], 's3_bk', 24)]; mask(B['a'], 's3_ba', 24); q = smooth(z, 300, k=2.); packz(np.sqrt(q / q.max()), 's3_bq', 15); F = layers(D + flag); fg = [light(F['sun'], 's3_fs', 18), light(F['sky'], 's3_fk', 20)]; mask(F['a'], 's3_fa', 18); m1 = json.load(open(W3 + 'meta.json'))['s1']
    return dict(keys=ks, plate=dict(camn(nb), g=g, q=float(q.max())), fg=fg, near=m1['near'], hinge=n['hinge'], x0=n['x0'], step=n['step'], sky=sky_('s4', 's3_sky'))
def s4(D, up='up', cut='cut', wall='wall', W=2400):
    U, C, Q = layers(D + up), layers(D + cut), layers(D + wall); n = json.load(open(D + up + '.json')); g = [light(U['sun'], 's4_us', 20, W), light(U['sky'], 's4_uk', 22, round(W * .75)), light(C['sun'], 's4_cs', 20, W), light(C['sky'], 's4_ck', 22, round(W * .75))]; mask(U['a'], 's4_ua', 22, W); mask(C['a'], 's4_ca', 22, W); gw = [light(Q['sun'], 's4_ws', 22), light(Q['sky'], 's4_wk', 24)]; return dict(plate=camn(n), g=g, gw=gw, sun=n['sun'], sky=sky_('s4', 's4_sky'))
def s5(D, f='ridge', W=2400):
    L = layers(D + f); z = dist(D + f); n = json.load(open(D + f + '.json')); g = [light(near_soft(L['sun'], .33, 3.4), 's5_s', 24, W), light(near_soft(L['sky'], .33, 3.4), 's5_k', 25, W)]; mask(L['a'], 's5_a', 22, W); lm = np.stack([L['l%d' % i].mean(-1) for i in range(3)], -1); gl = light(lm, 's5_l', 22, round(W * .75)); q = smooth(z, 400); packz(q / q.max(), 's5_q', 15); return dict(g=g, gl=gl, q=float(q.max()), tan=n['tan'], xs=n['xs'], d=n['d'], sun=n['sun'], sky=sky_('s5', 's5_sky', 2000, 900))
def s6(D, W=2400, pre=''):
    r = {}
    for k in ('spring', 'summer', 'autumn', 'winter'): L = layers(D + pre + k); n = json.load(open(D + pre + k + '.json')); r[k] = dict(g=[light(L['sun'], f's6_{k}_s', 20, W), light(L['sky'], f's6_{k}_k', 22, W)], gl=light(L['lamp'], f's6_{k}_l', 26, W // 2), gy=sky_(k, f's6_{k}_y')['g']); mask(L['a'], f's6_{k}_a', 22, W); r['plate'] = camn(n)
    r['saz'] = [-42, -42 + 84 * .8]
    r['ev'] = {}
    for e in ('swing', 'ladder', 'chairs', 'scope', 'umbrella'):
        f = D + ('ev_' + e)
        if os.path.exists(f + '.exr') and os.path.exists(f + '.json'): L = layers(f); n = json.load(open(f + '.json')); w, h = n['w'], n['h']; b = n['box']; hh, ww = L['sun'].shape[:2]; x0, y0 = int(b[0] * w), int(b[2] * h); bx = [x0 / w, (x0 + ww) / w, y0 / h, (y0 + hh) / h]; a = L['a'][..., None]; r['ev'][e] = dict(box=bx, g=[light(L['sun'], f's6_{e}_s', 20), light(L['sky'], f's6_{e}_k', 22)])
    return r
def s7(D, S6, c='c0', b='bulb'):
    L = layers(D + c); g = [light(L['warm'], 's7_cw0', 18, None, 6.), light(L['sky'], 's7_ck0', 20, None, 6.)]; mask(L['a'], 's7_ca0', 18); B = layers(D + b); light(B['warm'], 's7_bw', 22); mask(B['a'], 's7_ba', 22); L = layers(S6); sk = L['sky'] + (1 - L['a'])[..., None] * 0; gb = [light(cv2.GaussianBlur(sk, (0, 0), sk.shape[1] / 700), 's7_bg', 26, 900), light(np.maximum(cv2.GaussianBlur(L['lamp'], (0, 0), sk.shape[1] / 900), 0), 's7_bl', 24, 900, 6.)]; return dict(g=g, gb=gb, rect=[.05 / .40 + .018 / .40, (.027 + .045) / .48, .264 / .40, .325 / .48])
def s8(D, v='valley', w='wall', W=2400):
    from scipy.ndimage import distance_transform_edt as edt
    L = layers(D + v); z = dist(D + v); n = json.load(open(D + v + '.json')); g = [light(L['sky'], 's8_vk', 20, W), light(L['lamp'], 's8_vl', 18, W, 7.), light(L['street'], 's8_vs', 24, W // 2, 7.)]; mask(L['a'], 's8_va', 22, W); q = smooth(z, 300); packz(np.sqrt(q / q.max()), 's8_vq', 15); c = chans(D + v + '_z.exr'); i = [x for k, x in c.items() if k.startswith(('Object Index', 'IndexOB'))][0]; i = i.reshape(i.shape[0], i.shape[1], -1)[..., 0]; f = max(1, i.shape[1] // 1200); H_, W_ = i.shape[0] // f, i.shape[1] // f; i = i[:H_ * f, :W_ * f].reshape(H_, f, W_, f).max((1, 3)); d, ix = edt(i < 1.5, return_indices=True); r = i[ix[0], ix[1]]; r = np.where(d > 40, 128, r) / 255.; mask(r, 's8_vi', 6); P = dict(camn(n), g=g, q=float(q.max())); L = layers(D + w); n = json.load(open(D + w + '.json')); lum = L['room'].max(-1); c = chans(D + w + '_z.exr'); i = [x for k, x in c.items() if k.startswith(('Object Index', 'IndexOB'))][0]; i = i.reshape(i.shape[0], i.shape[1], -1)[..., 0]; gl = np.abs(i - 5) < .5; ref = np.percentile(lum[gl], 70); m = np.clip((lum / ref - .80) / .14, 0, 1) * gl; m = cv2.GaussianBlur(m.astype('f4'), (0, 0), .8); mask(m, 's8_wm', 16); gw = [light(L['room'], 's8_wr', 20, W, 6.), light(L['sky'], 's8_wk', 20, W), light(L['porch'], 's8_wp', 22, W)]; mask(L['a'], 's8_wa', 20, W); C = camn(n); x, y, zz, ww, hh = n['win']; f_ = lambda a, b: (.5 + .5 * ((a - C['p'][0]) / (y - C['p'][1])) / C['tx'], .5 - .5 * ((b - C['p'][2]) / (y - C['p'][1])) / C['ty']); x0, y0 = f_(x - ww / 2, zz + hh / 2); x1, y1 = f_(x + ww / 2, zz - hh / 2); return dict(plate=P, wall=dict(g=gw, win=[x0, y0, x1 - x0, y1 - y0]))
if __name__ == '__main__':
    A = sys.argv[1:]; draft = 'draft' in A
    for k in A:
        if k == 'draft': continue
        r = dict(s3=lambda: s3('/tmp/', ['s3k0', 's3r1', 's3k1'], 800, 's3b', 's3f') if draft else s3(O + 's3/', ['r%d' % i for i in range(12) if os.path.exists(O + 's3/r%d.json' % i) and os.path.exists(O + 's3/r%d_z.exr' % i)]), s4=lambda: s4('/tmp/', 's4up', 's4cut', 's4wall', 640) if draft else s4(O + 's4/'), s5=lambda: s5('/tmp/', 's5', 700) if draft else s5(O + 's5/'), s6=lambda: s6('/tmp/', 640, 's6') if draft else s6(O + 's6/'), s7=lambda: s7('/tmp/', '/tmp/s6spring', 's7c0', 's7b') if draft else s7(O + 's7/', O + 's6/spring'), s8=lambda: s8('/tmp/', 's8', 's8b', 900) if draft else s8(O + 's8/'))[k](); meta(**{k: r}); print(k, 'ok', flush=True)
    report()
