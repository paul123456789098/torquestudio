# the plan of the farm for the flight: 66 m wide, 200 m long, 10 cm a pixel. x to the right, s down the page
import numpy as np, cv2, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import tex
W, L, K = 66., 200., 10; w, l = int(W * K), int(L * K)
MEADOW, WHEAT, TRACK, WILD, CORN, CPATH, WATER, CRA, CRB, CRC, ROAD, STUB, ALF, CRD, HAY = range(15)
def build():
    n = tex.spec(2048, 3.2, 77); n2 = tex.spec(2048, 3.2, 78); f = tex.spec(2048, 2.0, 79)
    M = np.full((l, w), ALF, np.uint8); P = lambda x, s: (int(round((x + W / 2) * K)), int(round(s * K)))
    def poly(pts, v): cv2.fillPoly(M, [np.array([P(*q) for q in pts], np.int32)], v)
    def line(pts, v, wd): # smooth path
        p = np.array(pts, float); t = np.linspace(0, len(p) - 1, 240); i = np.clip(t.astype(int), 0, len(p) - 2); u = t - i; g = lambda j: p[np.clip(j, 0, len(p) - 1)]; q = .5 * ((2 * g(i)) + (g(i + 1) - g(i - 1)) * u[:, None] + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * u[:, None] ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * u[:, None] ** 3); cv2.polylines(M, [np.array([P(*a) for a in q], np.int32)], False, v, int(wd * K), cv2.LINE_8); return q
    tr = [(-40, 40), (-24, 37.5), (-6, 35.2), (12, 36.4), (24, 33.4), (40, 28)]
    poly([(-34, -2), (34, -2), (34, 28.2), (24, 32.0), (12, 34.9), (-6, 33.8), (-24, 36), (-34, 38)], HAY); poly([(-34, -2), (34, -2), (34, 2.4), (8, 3.6), (-14, 2.6), (-34, 3.9)], WHEAT)
    poly([(-34, 59), (0.5, 59), (0.5, 82.5), (-34, 82.5)], MEADOW)
    line([(-40, 85), (-10, 84), (15, 85.4), (40, 83.6)], WILD, 4.2); maze(M, P)
    c, a = P(-13, 134); cv2.ellipse(M, (c, a), (int(19.5 * K), int(13.2 * K)), -8, 0, 360, WILD, -1); cv2.ellipse(M, (c, a), (int(17 * K), int(10.6 * K)), -8, 0, 360, WATER, -1); cv2.ellipse(M, P(-24, 128.5), (int(6.4 * K), int(5 * K)), 20, 0, 360, WATER, -1)
    cv2.circle(M, P(15.5, 156), int(9.8 * K), MEADOW, -1); line([(-40, 168.4), (-8, 169.4), (14, 168.2), (40, 169.6)], WILD, 2.6)
    for i, v in enumerate((CRA, CRB, CRC, CRD)): x0 = -34 + 0 if i == 0 else -3.5 + (i - 1) * 9.2; x1 = -3.5 + i * 9.2 if i < 3 else 34; poly([(x0 + 1.6, 170.6), (x1 + 1.6, 170.6), (x1 - 1.6, 185.2), (x0 - 1.6, 185.2)], v)
    cv2.circle(M, P(12.5, 49.5), int(6.9 * K), STUB, -1); e = cv2.morphologyEx(np.where((M == CPATH) | (M == CORN), 77, M).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0; e = cv2.dilate(e.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (8, 8))) > 0; M[e & (M != WATER) & (M != CPATH)] = WILD; line(tr, WILD, 4.6); line(tr, TRACK, 3.3); poly([(-34, 185.2), (34, 185.2), (34, 197), (-34, 197)], WILD); poly([(-34, 189.2), (34, 189.2), (34, 195.4), (-34, 195.4)], ROAD)
    # soft edges: nudge every pixel along noise
    y, x = np.mgrid[0:l, 0:w].astype('f4'); s = np.where((M == ROAD) | (M == CPATH) | (M == CORN), .0, 1.); s = cv2.erode(s.astype('f4'), np.ones((31, 31))); s = cv2.GaussianBlur(s, (0, 0), 5); dx, dy = n[:l, :w] * 7 + f[:l, :w] * 1.6, n2[:l, :w] * 7 + f[30:30 + l, 300:300 + w] * 1.6; M = cv2.remap(M, (x + dx * s).astype('f4'), (y + dy * s).astype('f4'), cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); return M
MZ = (1.5, 34., 88.5, 117.5) # maze box
def maze(M, P, seed=8):
    r = np.random.default_rng(seed); x0, x1, s0, s1 = MZ; c = 3.2; nx, ns = int((x1 - x0) / c), int((s1 - s0) / c); vis = np.zeros((ns, nx), bool); st = [(0, 0)]; vis[0, 0] = True; E = []
    while st:
        a, b = st[-1]; o = [(a + u, b + v) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= a + u < ns and 0 <= b + v < nx and not vis[a + u, b + v]]
        if not o: st.pop(); continue
        q = o[r.integers(len(o))]; vis[q] = True; E.append(((a, b), q)); st.append(q)
    cv2.rectangle(M, P(x0, s0), P(x1, s1), CORN, -1); pt = lambda q: P(x0 + (q[1] + .5) * c, s0 + (q[0] + .5) * c)
    for a, b in E: cv2.line(M, pt(a), pt(b), CPATH, int(1.55 * K), cv2.LINE_8)
    cv2.line(M, pt((0, 0)), P(x0 - .5, s0 + c / 2), CPATH, int(1.55 * K)); cv2.line(M, pt((ns - 1, nx - 1)), P(x0 + (nx - .5) * c, s1 + 1), CPATH, int(1.55 * K)); adj = {}
    for a, b in E: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    pr = {(0, 0): None}; qu = [(0, 0)]
    for q in qu:
        for z in adj[q]:
            if z not in pr: pr[z] = q; qu.append(z)
    q = (ns - 1, nx - 1); path = []
    while q: path.append((x0 + (q[1] + .5) * c, s0 + (q[0] + .5) * c)); q = pr[q]
    global SOL; SOL = path[::-1]; return path
SOL = []
if __name__ == '__main__':
    M = build(); D = '/home/claude/film/tex/'; cv2.imwrite(D + 's2map.png', M); import json; json.dump(SOL, open(D + 's2sol.json', 'w')); C = np.array([[90, 140, 80], [215, 170, 80], [150, 120, 90], [70, 110, 60], [40, 90, 40], [190, 160, 110], [20, 60, 70], [40, 110, 50], [110, 140, 50], [180, 160, 60], [90, 90, 95], [230, 200, 130], [15, 70, 60], [230, 180, 70], [20, 85, 50]], np.uint8); im = C[M]; [cv2.circle(im, (int((x + 33) * K), int(s * K)), 6, (255, 90, 0), -1) for x, s in SOL]; cv2.imwrite('/tmp/a.png', np.hstack([im[:1000], im[1000:]])[..., ::-1])
