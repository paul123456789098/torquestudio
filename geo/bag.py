# what the scanner sees in a bag. only thickness and matter count here
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
rng = np.random.default_rng(11)
def Rz(a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def Rx(a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def Ry(a): a = np.radians(a); c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def cube(size, at, mat, R=None, name='c'):
    s = np.asarray(size, float)/2; v = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)*s; f = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]])
    V = v[f].reshape(-1, 3); n = np.cross(V[1::3]-V[0::3], V[2::3]-V[0::3]); n /= np.linalg.norm(n, axis=1)[:, None]; F = np.arange(36).reshape(-1, 3); c = (V[0::3]+V[1::3]+V[2::3])/3; bad = (n*c).sum(1) < 0; F[bad] = F[bad][:, ::-1]; n[bad] *= -1; N = np.repeat(n, 3, 0)
    if R is not None: V = V@R.T; N = N@R.T
    return Part(name, mat, V+np.asarray(at, float), F, np.zeros((36, 2)), N, 'front')
def tube(C, r, mat, seg=14, closed=False, name='t'):
    C = np.asarray(C, float); T = np.roll(C, -1, 0)-np.roll(C, 1, 0) if closed else np.gradient(C, axis=0); T = nrm(T); u = np.cross(T[0], [0, 0, 1.]); u = u if np.linalg.norm(u) > .1 else np.cross(T[0], [0, 1., 0]); u /= np.linalg.norm(u); P = []; a = np.linspace(0, 2*np.pi, seg, endpoint=False); r = np.broadcast_to(r, len(C))
    for i in range(len(C)): u = u-T[i]*(u@T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u); P.append(C[i]+r[i]*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*w))
    P = np.array(P); return grid(P, closed, True, np.zeros((len(C)+(1 if closed else 0), seg+1, 2)), name, mat, 'front')
def ring(R, r, at, mat, Q=None, seg=48, name='ring'): a = np.linspace(0, 2*np.pi, seg, endpoint=False); C = np.stack([R*np.cos(a), R*np.sin(a), a*0], 1); C = C if Q is None else C@Q.T; return tube(C+at, r, mat, 12, True, name)
def shell(prof, at, mat, Q=None, seg=72, name='shell'):
    prof = np.asarray(prof, float); a = np.linspace(0, 2*np.pi, seg, endpoint=False); P = np.stack([np.stack([r*np.cos(a), np.full(seg, y), r*np.sin(a)], 1) for r, y in prof], 1); P = P if Q is None else P@Q.T; return grid(P+np.asarray(at, float), True, True, np.zeros((seg+1, len(prof)+1, 2)), name, mat, 'front')
def disc(r, h, at, mat, Q=None, name='disc', seg=40): p = cyl(r, h, [0, 0, 0], [0, 0, 1.], name, mat, bev=min(.3, h*.2), seg=seg, grp='front'); p.v = (p.v if Q is None else p.v@Q.T)+np.asarray(at, float); return p
def put(ps, R, at): 
    for p in ps: p.v = p.v@R.T+np.asarray(at, float); p.n = p.n@R.T
    return ps
def bag():
    P = []; hollow = []
    def hbox(size, r, at, wall, mat, R=None, name='h'): P.append(box(size, r, at, R, name+'o', mat, 'front', 6)); hollow.append(box([s-2*wall for s in size], max(r-wall, .4), at, R, name+'i', mat, 'front', 6))
    hbox((452, 262, 168), 38, (0, -10, 0), 2.6, 'leather', name='bag'); hbox((250, 118, 10), 4.6, (28, -64, 86), 1.2, 'leather', name='pocket')
    for z in (-38, 38):                                 # two handles with their rivets
        t = np.linspace(0, 1, 60); C = np.stack([-92+184*t, 104+116*np.sin(np.pi*t)**.62, np.full(60, float(z))+np.sin(np.pi*t)*z*.25], 1); P.append(tube(C, 5.2, 'leather', 16, name=f'han{z}')); P.append(tube(C, 1.5, 'plastic', 10, name=f'core{z}'))
        for x in (-92, 92):
            P.append(cube((26, 46, 3), (x, 88, z*2.2), 'leather', name=f'tab{x}{z}'))
            for y in (76, 98): P.append(disc(4.4, 7, (x, y, z*2.2), 'steel', name=f'riv{x}{y}{z}'))
        P.append(ring(13, 2, (-228, 76, z), 'steel', Ry(90), name=f'dr{z}'))
    k = 0
    for x in np.arange(-204, 204, 2.15): P.append(cube((1.5, 2., 4.4), (x, 121+1.2*np.sin(x*.05), 1.9 if k % 2 else -1.9), 'steel', name=f'zt{k}')); k += 1
    P += [cube((13, 4, 9), (-150, 123, 0), 'steel', name='zs'), cube((26, 2, 7), (-168, 124, 3), 'steel', Rz(8), 'zp')]
    for x in (-186, 186):
        for z in (-54, 54): P.append(disc(7, 7, (x, -143, z), 'steel', Rx(90), name=f'foot{x}{z}'))
    # computer
    L = []; H = []; L.append(box((304, 212, 15), 6, (0, 0, 0), None, 'lapo', 'aluminium', 'front', 5)); H.append(box((301.6, 209.6, 12.6), 5, (0, 0, 0), None, 'lapi', 'aluminium', 'front', 5))
    for i, x in enumerate((-116, -58, 58, 116)): L.append(box((54, 78, 5), 2, (x, -54, 1), None, f'cell{i}', 'cell', 'front', 3))
    L.append(box((50, 92, 5.4), 2, (0, -46, 1), None, 'cellm', 'cell', 'front', 3)); L += [cube((236, 62, 1.1), (0, 48, 1), 'board', name='mb'), cube((92, 34, 1.1), (-98, 6, 1), 'board', name='mb2'), cube((92, 34, 1.1), (98, 6, 1), 'board', name='mb3')]
    for i in range(74): w, h = rng.uniform(2, 11, 2); L.append(cube((w, h, rng.uniform(.8, 1.9)), (rng.uniform(-112, 112), rng.uniform(21, 76), 2.4), ('copper', 'plastic', 'steel')[rng.integers(0, 3)], name=f'ch{i}'))
    L += [cube((27, 27, 2.2), (-6, 50, 2.6), 'copper', name='cpu'), cube((17, 23, 1.8), (36, 52, 2.6), 'copper', name='ram1'), cube((17, 23, 1.8), (-48, 52, 2.6), 'copper', name='ram2')]
    for s in (-1, 1): L += [ring(25, 1.5, (s*118, 56, 1), 'plastic', name=f'fan{s}'), disc(8, 5, (s*118, 56, 1), 'copper', name=f'fm{s}')]; L += [cube((1.1, 15, 4), (s*118+16*np.cos(a), 56+16*np.sin(a), 1), 'plastic', Rz(np.degrees(a)+62), f'bl{s}{j}') for j, a in enumerate(np.linspace(0, 2*np.pi, 17)[:-1])]; L.append(disc(4.2, 96, (s*78, 103, 0), 'steel', Ry(90), f'hg{s}')); L.append(tube(spline_open(np.array([[s*6, 50, 3], [s*40, 66, 3], [s*78, 70, 3], [s*104, 62, 3]], float), 40), 2.2, 'copper', name=f'hp{s}'))
    for r in range(5):
        for c in range(13): L.append(cube((16.5, 14.5, 1.1), (-120+c*20, 10+r*18-(0 if r else 1), -4), 'plastic', name=f'key{r}_{c}'))
    L.append(cube((116, 70, 1.), (0, -62, -5), 'glassy', name='pad')); R = Rz(-7)@Rx(4); put(L, R, (-26, -28, -34)); put(H, R, (-26, -28, -34)); P += L; hollow += H
    # telephone
    T = []; T.append(box((72, 148, 8), 3.6, (0, 0, 0), None, 'pho', 'aluminium', 'front', 6)); H = [box((69.4, 145.4, 5.6), 2.5, (0, 0, 0), None, 'phi', 'aluminium', 'front', 6)]; T += [cube((68, 144, .8), (0, 0, 3), 'glassy', name='scr'), box((36, 92, 4.4), 1.5, (12, -16, 0), None, 'pbat', 'cell', 'front', 3), cube((22, 118, 1.2), (-21, 4, 0), 'board', name='pb'), ring(23, 1.1, (0, -6, -2.6), 'copper', name='coil'), ring(20, 1.1, (0, -6, -2.6), 'copper', name='coil2')]
    for x, y in ((-20, 56), (-20, 36), (-2, 46)): T += [disc(7.2, 5.6, (x, y, -1.5), 'copper', name=f'cam{x}{y}'), ring(8.2, .8, (x, y, -3), 'steel', name=f'cr{x}{y}')]
    for i in range(18): T.append(cube((rng.uniform(2, 8), rng.uniform(2, 8), 1.4), (rng.uniform(-28, -14), rng.uniform(-50, 24), 1.2), ('copper', 'steel')[i % 2], name=f'pc{i}'))
    R = Rz(19)@Ry(8); put(T, R, (118, -52, 46)); put(H, R, (118, -52, 46)); P += T; hollow += H
    # charger and its lead
    hbox((70, 70, 28), 9, (-150, -92, 30), 1.8, 'plastic', Rz(11), 'chg'); C = [cube((25, 28, 19), (-10, 4, 0), 'steel', name='tr'), ring(12, 4, (18, 10, 0), 'copper', name='tor'), cube((60, 58, 1.2), (0, 0, -8), 'board', name='cb'), disc(5, 16, (16, -16, 0), 'copper', name='cap'), disc(4, 13, (4, -20, 0), 'copper', name='cap2'), cube((6, 18, 1.6), (-9, 42, 0), 'steel', name='pin1'), cube((6, 18, 1.6), (9, 42, 0), 'steel', name='pin2')]; put(C, Rz(11), (-150, -92, 30)); P += C
    t = np.linspace(0, 1, 260); a = t*2*np.pi*3.4+.6; r = 40+9*np.sin(t*17)+t*5; W = np.stack([-62+r*np.cos(a)+t*22, -86+r*.74*np.sin(a), 30+12*np.sin(t*9)+t*10], 1); W = np.vstack([spline_open(np.array([[-117, -84, 30], [-100, -72, 30], [-60, -58, 30], W[0]], float), 24)[:-1], W]); P += [tube(W, 2.4, 'plastic', 10, name='lead'), tube(W, 1.0, 'copper', 8, name='wire')]
    # keys, coins
    K = [ring(15, 1.1, (0, 0, 0), 'steel', name='kr'), ring(8, 1., (11, -20, 0), 'steel', Ry(60), name='kr2')]
    for i, a in enumerate((-128, -92, -58)):
        q = [ring(8.4, 3., (0, -10, 0), 'steel', name=f'kh{i}'), cube((7.4, 32, 2.1), (0, -35, 0), 'steel', name=f'kb{i}')]+[cube((2.6+rng.uniform(0, 2), 2.6, 2.1), (4.4, -26-j*4.4, 0), 'steel', name=f'kt{i}{j}') for j in range(5)]; put(q, Rz(a+90), (15*np.cos(np.radians(a)), 15*np.sin(np.radians(a)), (i-1)*3.4)); K += q
    put(K, Rx(14), (40, 62, 52)); P += K
    for i, (x, y, r) in enumerate(((168, -118, 11.6), (186, -104, 12.9), (150, -127, 9.4), (177, -128, 10.6), (128, -124, 11.6))): P.append(disc(r, 2.1, (x, y, 40+i*3), 'steel', Rx(20-i*13)@Ry(-15+i*9), name=f'coin{i}'))
    # umbrella
    U = [disc(3.4, 238, (0, 0, 0), 'steel', Rx(90), name='ush'), shell([(17, -96), (18.5, -20), (16, 108), (15.4, 108), (17.9, -20), (16.4, -96)], (0, 0, 0), 'leather', name='uf'), disc(13, 58, (0, -146, 0), 'plastic', Rx(90), name='uh'), disc(5, 14, (0, 124, 0), 'steel', Rx(90), name='ut')]
    for i in range(8): a = i*np.pi/4; U.append(tube(np.array([[9*np.cos(a), y, 9*np.sin(a)] for y in np.linspace(-92, 112, 12)])+[0, 0, 0], .95, 'steel', 8, name=f'ur{i}')); U.append(tube(np.array([[7*np.cos(a+.3), y, 7*np.sin(a+.3)] for y in np.linspace(-92, 20, 8)]), .8, 'steel', 8, name=f'us{i}'))
    put(U, Rz(74)@Ry(20), (6, 84, -8)); P += U
    # steel bottle: two walls
    o = [(0.4, -104), (28, -104), (32.5, -99), (32.5, 60), (28, 78), (22, 84), (22, 98)]; i_ = [(r-.55, y+(.55 if y < -90 else 0)) for r, y in o]; i_[0] = (.4, -103.4); B_ = [shell(o+i_[::-1], (0, 0, 0), 'steel', name='bo')]; o2 = [(.4, -100), (25, -100), (29.6, -95), (29.6, 58), (25, 75), (20, 82), (20, 97)]; i2 = [(r-.5, y+(.5 if y < -90 else 0)) for r, y in o2]; i2[0] = (.4, -99.5); B_ += [shell(o2+i2[::-1], (0, 0, 0), 'steel', name='bi'), shell([(.4, 88), (24.5, 88), (24.5, 116), (.4, 116), (.4, 112), (22, 112), (22, 91), (.4, 91)], (0, 0, 0), 'plastic', name='lid'), disc(28.8, 122, (0, -36, 0), 'water', Rx(90), name='tea', seg=72)]
    put(B_, Rz(-4), (-186, -16, -20)); P += B_
    return P, hollow
