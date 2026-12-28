import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from math import pi, sin, cos, radians
I3 = np.eye(3)

def surf_wrap(a, b, Rv):
    def f(q):
        x, y = q[:, 0], q[:, 1]; k = np.sqrt(np.clip(1-(x/a)**2, 1e-4, 1)); z = -b*(1-k)-y*y/(2*Rv)
        n = np.stack([b*x/(a*a*k), y/Rv, np.ones_like(x)], 1); return np.stack([x, y, z], 1), nrm(n)
    return f
def surf_ball(Rh, Rv):
    def f(q):
        x, y = q[:, 0], q[:, 1]; z = -x*x/(2*Rh)-y*y/(2*Rv); n = np.stack([x/Rh, y/Rv, np.ones_like(x)], 1); return np.stack([x, y, z], 1), nrm(n)
    return f

def ring(I, O, surf, tf, tb, ri, ro, bi, bo, name, mat, crown=0., grp='front', nf=7, k=5, back=None):
    """band between two matched loops on a surface: a milled rim. tf/tb: height above / below the surface"""
    n = len(I); w = np.linalg.norm(surf(O)[0]-surf(I)[0], axis=1); tf = np.broadcast_to(tf, n); tb = np.broadcast_to(tb, n); rows = []
    def put(d, h, crn=0.):   # d: distance from the inner edge as an array
        q = I+(O-I)*(d/w)[:, None]; S, N = surf(q); rows.append(S+N*(h+crn)[:, None])
    Z = np.zeros(n); th = np.linspace(0, pi/2, k+1)
    for t in np.linspace(0, 1, 4)[:-1]: put(Z, -(tb-bi)*(1-t)+(tf-ri)*t)
    for a in th: put(Z+ri*(1-cos(a)), tf-ri+ri*sin(a))
    for t in np.linspace(0, 1, nf+2)[1:-1]: put(ri+(w-ri-ro)*t, tf, crown*4*t*(1-t)*np.ones(n))
    for a in th[::-1]: put(w-ro*(1-cos(a)), tf-ro+ro*sin(a))
    for t in np.linspace(0, 1, 4)[1:-1]: put(w, (tf-ro)*(1-t)-(tb-bo)*t)
    for a in th: put(w-bo*(1-cos(a)), -(tb-bo)-bo*sin(a))
    for t in np.linspace(0, 1, nf+2)[1:-1]: put(w-bo-(w-bo-bi)*t, -tb)
    for a in th[::-1][:-1]: put(Z+bi*(1-cos(a)), -(tb-bi)-bi*sin(a))
    P = np.stack(rows, 1); s = arclen((I+O)/2, True); per = arclen(P[0], True); uv = np.stack(np.meshgrid(s, per, indexing='ij'), -1)
    return grid(P, True, True, uv, name, mat, grp, flip=True)

def mirror_loop(half):
    """half outline from the top of the axis to its bottom, x <= 0"""
    h = np.asarray(half, float); m = h[::-1]*[-1, 1]; return np.vstack([h, m[1:-1]])

def sm(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)

def temple(side, p, hh, tt, name, mat, L=None, r=.5, cap=(.6, 4.), n=260, crown=0., side_n=(6, 8), roll=0., k=6):
    """p: control points of the centre line for the left arm (x<0). hh, tt: half height / thickness as functions of s in mm"""
    C = spline_open(p, n); s = arclen(C); tan = nrm(np.gradient(C, axis=0)); up = np.array([0, 1., 0])
    T = nrm(np.cross(tan, up)); H = nrm(np.cross(T, tan))           # T points inwards (+x) for the left arm
    m = loft(C, H, T, hh(s), tt(s), np.minimum(r, np.minimum(hh(s), tt(s))*.96), name, mat, 'tl', cap=cap, k=k, side=side_n, crown=crown)
    if side > 0: m = m.mirror(name, 'tr')
    return m

def barrels(at, r, hs, gap, name, mat, grp, steel='steel', head='slot', axis=(0, 1, 0)):
    """hinge knuckles stacked along y with a pin screw on top"""
    ps = []; tot = sum(hs)+gap*(len(hs)-1); y = tot/2
    for i, h in enumerate(hs):
        ps.append(cyl(r, h, np.array(at)+[0, y-h/2, 0], axis, f'{name}{i}', mat, .18, 48, grp)); y -= h+gap
    ps.append(screw(r*.84, .5, head, np.array(at)+[0, tot/2+.02, 0], axis, name+'_pin', steel, grp, rot=.6))
    ps.append(cyl(r*.55, .5, np.array(at)-[0, tot/2+.1, 0], axis, name+'_pinb', steel, .1, 32, grp))
    return ps

def nosepad(at, nn, up, name, L=13.2, W=7.4, T=2.3, mat='silicone', core=True):
    """soft pad: a flattened, slightly bean-shaped ellipsoid; nn points at the nose"""
    U, V = 64, 40; a = np.linspace(0, 2*pi, U, endpoint=False); b = np.linspace(0, pi, V)
    R = frame_to(nn, None); z = nrm(np.asarray(nn, float)[None])[0]; y = np.asarray(up, float); y = nrm((y-z*(y@z))[None])[0]; x = np.cross(y, z); R = np.stack([x, y, z], 1)
    P = []
    for t in b:
        s = sin(t)**.62; zz = np.sign(cos(t))*abs(cos(t))**.8
        X = np.sign(np.cos(a))*np.abs(np.cos(a))**.92*s*W/2; Y = np.sign(np.sin(a))*np.abs(np.sin(a))**.92*s*L/2
        X = X*(1-.16*Y/(L/2))+.5*(Y/(L/2))**2
        Z = zz*T/2-.018*Y*Y+.02*X*X; P.append(np.stack([X, Y, Z], 1))
    P = np.stack(P, 1); uv = np.stack(np.meshgrid(np.linspace(0, 30, U+1), np.linspace(0, 12, V), indexing='ij'), -1)
    p = grid(P, True, False, uv, name, mat, 'front', flip=True); p.v = p.v@R.T+np.asarray(at, float); p.n = vnormals(p.v, p.f); out = [p]
    if core:
        c = box((2.6, 4.6, .9), .4, np.asarray(at, float)-z*.25, np.stack([x, y, z], 1), name+'_core', 'steel'); out.append(c)
    return out

def wire(P, r, name, mat='steel', n=60, grp='front', cap=.3):
    C = spline_open(P, n); tan = nrm(np.gradient(C, axis=0)); u = np.array([.3, .2, .9]); T = nrm(np.cross(tan, u)); H = nrm(np.cross(T, tan))
    return loft(C, H, T, r, r, r*.98, name, mat, grp, cap=(cap, cap), k=5, side=(1, 1))

# ------------------------------------------------------------------ F-01 Nulla
def nulla():
    k = 10.28; f = lambda L: np.array([((x-1264)/k, (900-y)/k) for x, y in L])
    O = [(1264,636),(1180,635),(1090,631.5),(1000,627),(920,623.8),(850,624),(790,629),(730,638.5),(670,654),(610,673),(560,691),(525,705),(509.5,712.6),(504,721),(503.3,745),(503,790),(503,835),(503,880),(503.5,922),(505.5,941),(511.5,954),(530,978),(562,1013),(605,1056),(660,1099),(715,1135),(775,1166),(835,1187.5),(895,1198),(950,1200),(1000,1194),(1045,1175),(1080,1146),(1106,1108),(1130,1064),(1152,1015),(1173,966),(1190,927),(1206,902),(1229,884.5),(1264,877)]
    I = [(1264,677),(1180,675.5),(1090,671),(1000,665.5),(922,661.5),(855,662),(797,666),(742,674),(690,684),(640,695.5),(603,708),(580,721),(565,737),(555,757),(548.5,782),(544,815),(542,848),(542.5,880),(545,912),(548.5,938),(553.5,960),(562.5,984),(580,1013),(612,1044),(655,1077.5),(706,1106.5),(763,1133),(820,1152.5),(880,1165),(938,1168.5),(990,1162),(1028,1146),(1055,1121),(1077,1091),(1098,1052),(1121,1007),(1144,961),(1163,920),(1180,883),(1206,855),(1264,839)]
    O = f(O); I = f(I); full = lambda h: np.vstack([h, (h[::-1]*[-1, 1])[1:-1]])
    Ic, Oc = paired(full(I), full(O), 1500); surf = surf_wrap(75.4, 46, 420); ps = []
    ax = np.abs((Ic+Oc)[:, 0]/2); T = 3.3+1.0*sm(ax, 58, 72)
    ps.append(ring(Ic, Oc, surf, np.full(1500, 1.2), T-1.2, .34, .5, .5, .7, 'rim', 'alu', crown=.10, nf=9))
    # gasket and lens
    G0, _ = offset_curve(Ic, .42); G1, _ = offset_curve(Ic, -.35)
    if abs(area2(G0)) > abs(area2(Ic)): G0, _ = offset_curve(Ic, -.42); G1, _ = offset_curve(Ic, .35)
    ps.append(ring(G0, G1, surf, np.full(1500, .42), np.full(1500, 1.9), .16, .1, .16, .1, 'gasket', 'rubber', nf=2, k=3))
    Lo = resample(G1, 900, True); ps += lens(Lo, surf, -.62, 1.4, 'lens', 'lens', 1.7)
    # strap behind the glass
    ys = np.linspace((900-668)/k, (900-850)/k, 24); S, N = surf(np.stack([ys*0, ys], 1)); C = S-N*2.9
    ps.append(loft(C, np.repeat([[1., 0, 0]], 24, 0), N, 3.7, .8, .35, 'strap', 'black', k=4, side=(3, 6)))
    # pads on brackets
    for sx in (-1, 1):
        q = np.array([[sx*12.9, -13.2]]); S, N = surf(q); at = S[0]+np.array([-sx*1.6, 0, -6.6]); nn = np.array([-sx*.80, .10, -.58]); up = np.array([-sx*.30, .92, .12])
        ps += nosepad(at, nn, up, f'pad{sx}'); 
        ps.append(box((1.7, 6.2, 5.6), .5, S[0]+np.array([-sx*.1, 0, -4.3]), None, f'padarm{sx}', 'black'))
    # hinge side
    y0 = 6.85; piv = np.array([-71.55, y0, -39.6]); hp = []
    e = np.array([[-72.35, y0]]); S, N = surf(e); tn = nrm(np.cross([[0, 1., 0]], N)); R = np.stack([tn[0], [0, 1, 0], N[0]], 1)
    lc = S[0]-N[0]*3.35; hp.append(box((6.4, 10.4, 1.3), .45, lc, R, 'leafF', 'aluraw'))
    for dy in (-3.3, 3.3): hp.append(screw(1.15, .3, 'torx', lc-N[0]*.62+[0, dy, 0], -N[0], f'scF{dy}', 'steel'))
    hp += barrels(piv, 1.62, [3.0, 3.6, 3.0], .16, 'knu', 'aluraw', 'front')
    pts = [(-74.2, y0, -38.75), (-75.6, y0+.1, -46), (-76.6, y0+.5, -58), (-77.0, y0+1.9, -76), (-76.6, y0+3.4, -94), (-75.4, y0+3.6, -116), (-73.2, y0+1.2, -136), (-70.6, y0-5.2, -152), (-67.8, y0-13.4, -166), (-65.6, y0-20.6, -177)]
    hh = lambda s: 11.15-1.1*sm(s, 0, 30)-5.3*sm(s, 29, 42)-1.0*sm(s, 44, 100)+1.0*sm(s, 112, 140)
    tt = lambda s: 1.28-.26*sm(s, 30, 60)+.45*sm(s, 105, 138)
    A = []; A.append(temple(-1, pts, hh, tt, 'arm', 'alu', r=.42, cap=(.35, 4.1), n=420, crown=.05))
    c = np.array([-73.6+1.95, y0, -46.2]); d = nrm(np.array([[-.17, 0, -1.]]))[0]; Rt = np.stack([d, [0, 1, 0], np.cross(d, [0, 1, 0])], 1)
    A.append(box((10.4, 7.0, 1.25), .45, c, Rt, 'leafT', 'aluraw', 'tl'))
    for q in (-2.6, 2.6): A.append(screw(1.15, .3, 'torx', c+d*q+np.array([.60, 0, 0]), (1, 0, .17), f'scT{q}', 'steel', 'tl', rot=.3))
    ps += hp+[h.mirror() for h in hp]; ps += A+[a.mirror(None, 'tr') for a in A]
    return dict(parts=ps, pivot=piv, fold=(84.6, 81.4), name='nulla', text=dict(arm='OBSKURA   NULLA   F-01   7075'))

# ------------------------------------------------------------------ plates with two lenses
def two_lens(name, half_out, hole, T, rf, rb, surf, mat, lensmat, step=1.5, lens_off=-.55, lens_T=1.5, gasket=False):
    """half_out: closed outline of the whole front; hole: left opening"""
    O = spline_closed(half_out, 1500); H = spline_closed(hole, 640); Hm = (H*[-1, 1])[::-1]; ps = plate([O, H, Hm], T, rf, rb, surf, 'front', mat, step)
    for i, L in enumerate((H, Hm)):
        g, _ = offset_curve(L if area2(L) > 0 else L[::-1], -.45); ps += lens(resample(g, 460, True), surf, lens_off, lens_T, f'lens{i}', lensmat, 1.7)
        if gasket:
            a, _ = offset_curve(L if area2(L) > 0 else L[::-1], .34); ps.append(ring(resample(a, 460, True), resample(g, 460, True), surf, np.full(460, lens_off+lens_T/2+.16), np.full(460, 1.2), .1, .08, .1, .08, f'gasket{i}', 'rubber', nf=1, k=2))
    return ps

def kastel():
    k = 5.13; f = lambda L: np.array([((x-750)/k, (410-y)/k*1.03) for x, y in L])
    out = f([(750,299),(700,298),(650,293.5),(600,289.5),(550,287),(500,286.3),(450,289),(410,293.5),(384,298),(379.5,299.6),(378,304),(377.6,330),(377.8,358),(379.5,363.5),(383,366.5),(390,372),(396,384),(400,400),(409,440),(419,474),(434,500),(455,518),(480,529.5),(520,537),(560,539.5),(600,537),(637,530.5),(660,517.5),(676,498),(690,468),(700,440),(711.5,406),(721,384),(734,371.5),(750,368)])
    hole = f([(550,310.5),(500,313),(460,320),(438,331),(427,346),(424,370),(427,402),(435,440),(445,474),(456,497),(474,514),(500,522),(540,524.8),(580,524),(620,518.5),(645,509),(660,494),(675,465),(687,430),(694.5,396),(696,366),(689.5,345),(675,332),(650,322),(620,315.5),(585,311.5)])
    surf = surf_ball(330, 900); ps = two_lens('kastel', mirror_loop(out), hole, 4.4, .75, .9, surf, 'nylon', 'lensdark', lens_off=-.4, lens_T=1.6)
    y0 = 15.4; ze = surf(np.array([[-69.5, y0]]))[0][0, 2]; piv = np.array([-67.2, y0, ze-4.6]); hp = barrels(piv, 1.5, [1.9, 1.9, 1.9, 1.9, 1.9], .1, 'knu', 'steel', 'front')
    pts = [(-70.4, y0, ze-2.55), (-70.9, y0, ze-14), (-71.2, y0+.2, ze-40), (-70.8, y0+.2, ze-70), (-69.4, y0-.6, ze-98), (-67.4, y0-6, ze-116), (-65, y0-15, ze-131), (-63.4, y0-24, ze-142)]
    hh = lambda s: 6.1-.9*sm(s, 8, 60)-.5*sm(s, 60, 100)+1.9*sm(s, 104, 138); tt = lambda s: 2.05-.35*sm(s, 5, 60)+.3*sm(s, 100, 140)
    A = [temple(-1, pts, hh, tt, 'arm', 'nylon', r=.95, cap=(.3, 6.0), n=360, crown=.12)]
    ps += hp+[h.mirror() for h in hp]+A+[a.mirror(None, 'tr') for a in A]
    return dict(parts=ps, pivot=piv, fold=(86.0, 83.2), name='kastel', text=dict(arm='OBSKURA   KASTEL   F-02'))

def vitrine():
    k = 7.42; f = lambda L: np.array([((x-750)/k, (445-y)/k) for x, y in L])
    out = f([(750,321),(722,321),(707,320),(698,315),(689,303),(676,285),(661,268.5),(645,257),(622,250),(590,247),(550,245),(500,243),(450,241.6),(400,242),(350,244.5),(318,248.5),(295,254),(275,263),(259,277),(246,294),(236,306.5),(222,313.5),(207,317),(202,319.5),(200.6,325),(200.3,352),(200.6,380),(203,386.5),(209,392),(220,400),(229,413),(234.5,438),(242.5,480),(252,520),(264,556),(280,588.5),(300,612.5),(330,630),(370,641),(420,646.5),(460,649),(500,649),(548,645),(590,632.5),(619,612.5),(640,584),(660,544.5),(680,500),(696,452),(702.5,424),(710,405),(722,394),(750,388.5)])
    hole = f([(450,271),(400,273),(350,277),(320,282.5),(298,292),(280,308),(268.5,330),(263,360),(261.5,400),(264.5,440),(270.5,480),(280,520),(292.5,555),(310,582),(335,601.5),(370,614.5),(420,623),(470,626.5),(520,624.5),(560,616.5),(590,603),(610,585),(626,560),(641,528),(655.5,490),(667,450),(674,410),(676,370),(672,335),(660.5,309.5),(640,292),(615,283),(580,278.5),(540,275),(500,272.3)])
    surf = surf_ball(360, 1200); ps = two_lens('vitrine', mirror_loop(out), hole, 3.9, .55, .7, surf, 'polished', 'mirror', gasket=True)
    y0 = (445-352)/k; ze = surf(np.array([[-72.5, y0]]))[0][0, 2]; fx = []
    S, N = surf(np.array([[-70.6, y0]]))
    for dy in (-.72, .72):       # the double line that runs round the corner
        P = [(-67.4, y0+dy, S[0, 2]+2.0), (-71, y0+dy, S[0, 2]+1.75), (-73.4, y0+dy, S[0, 2]+1.35), (-74.35, y0+dy, S[0, 2]+.4), (-74.5, y0+dy, S[0, 2]-1.6), (-74.5, y0+dy, S[0, 2]-3.4)]
        C = spline_open(P, 60); tan = nrm(np.gradient(C, axis=0)); H = np.repeat([[0, 1., 0]], 60, 0); Tt = nrm(np.cross(H, tan)); fx.append(loft(C, H, Tt, .62, .5, .16, f'rivet{dy}', 'polished', cap=(.15, .15), k=4, side=(2, 2)))
    piv = np.array([-70.6, y0, ze-4.3]); hp = barrels(piv, 1.35, [1.7, 1.7, 1.7, 1.7, 1.7], .1, 'knu', 'steel', 'front')
    pts = [(-73.0, y0, ze-2.35), (-73.5, y0, ze-14), (-73.9, y0+.3, ze-40), (-73.4, y0+.3, ze-72), (-72, y0-.4, ze-100), (-69.8, y0-6, ze-119), (-67.2, y0-15, ze-134), (-65.4, y0-23, ze-145)]
    hh = lambda s: 4.7-1.3*sm(s, 6, 60)-.3*sm(s, 60, 100)+1.0*sm(s, 106, 140); tt = lambda s: 1.35-.35*sm(s, 5, 50)+.35*sm(s, 104, 140)
    A = [temple(-1, pts, hh, tt, 'arm', 'polished', r=.45, cap=(.3, 4.0), n=360, crown=.05)]
    hp += fx; ps += hp+[h.mirror() for h in hp]+A+[a.mirror(None, 'tr') for a in A]
    return dict(parts=ps, pivot=piv, fold=(86.2, 83.8), name='vitrine', text=dict(arm='OBSKURA   VITRINE   F-03   7075'))

def grava():
    from shapely.geometry import Polygon, box as sbox
    from shapely import affinity
    from shapely.ops import unary_union
    a = np.linspace(0, 2*pi, 400, endpoint=False); cx = 34.6
    def sup(rx, ry, e, x0, y0, rot=0.): 
        x = rx*np.sign(np.cos(a))*np.abs(np.cos(a))**e; y = ry*np.sign(np.sin(a))*np.abs(np.sin(a))**e; c, s = cos(rot), sin(rot); return np.stack([x0+x*c-y*s, y0+x*s+y*c], 1)
    lo = sup(23.4, 19.6, .97, -cx, 0, radians(-4)); ou = sup(27.4, 23.5, .97, -cx, .1, radians(-4)); L = Polygon(ou); R = Polygon(ou*[-1, 1])
    br = Polygon([(-15, 12.5), (-5, 13.6), (0, 13.9), (5, 13.6), (15, 12.5), (15, 3.2), (7, 5.0), (3.6, 7.4), (0, 8.2), (-3.6, 7.4), (-7, 5.0), (-15, 3.2)])
    ep = Polygon([(-52, 15.4), (-60, 14.2), (-66.2, 14.8), (-67.0, 14.2), (-67.0, 4.4), (-66.2, 3.8), (-60, 3.4), (-54, -2.0)])
    U = unary_union([L, R, br, ep, affinity.scale(ep, -1, 1, origin=(0, 0))]).buffer(3.2, 32).buffer(-6.0, 32).buffer(2.8, 32)
    out = np.array(U.exterior.coords)[:-1]; out = resample(out, 700, True); out = smooth_closed(out, 5)
    surf = surf_ball(300, 700); ps = []
    O = resample(out, 1500, True); H = resample(lo, 640, True); Hm = (H*[-1, 1])[::-1]; ps += plate([O, H, Hm], 3.7, 1.15, 1.15, surf, 'front', 'blasted', 1.4)
    for i, Q in enumerate((H, Hm)):
        g, _ = offset_curve(Q if area2(Q) > 0 else Q[::-1], -.4); ps += lens(resample(g, 460, True), surf, -.45, 1.5, f'lens{i}', 'lensbrown', 1.7)
    y0 = 9.3; ze = surf(np.array([[-65, y0]]))[0][0, 2]; piv = np.array([-62.4, y0, ze-4.2]); hp = barrels(piv, 1.5, [2.1, 2.6, 2.1], .12, 'knu', 'steel', 'front')
    c = np.array([-61.2, y0, ze-2.6]); hp.append(box((7.0, 5.6, 1.7), .5, c, None, 'leafF', 'steel'))
    pts = [(-65.3, y0, ze-2.3), (-66.2, y0, ze-14), (-67.2, y0+.2, ze-40), (-67.2, y0+.2, ze-72), (-66.2, y0-.4, ze-100), (-64.6, y0-6, ze-117), (-62.6, y0-14.5, ze-131), (-61.2, y0-22.5, ze-142)]
    hh = lambda s: 5.0-1.5*sm(s, 4, 60)-.2*sm(s, 60, 100)+1.1*sm(s, 106, 138); tt = lambda s: 1.65-.45*sm(s, 5, 55)+.4*sm(s, 104, 140)
    A = [temple(-1, pts, hh, tt, 'arm', 'blasted', r=.8, cap=(.35, 4.2), n=360, crown=.1)]
    ps += hp+[h.mirror() for h in hp]+A+[a_.mirror(None, 'tr') for a_ in A]
    return dict(parts=ps, pivot=piv, fold=(86.4, 83.6), name='grava', text=dict(arm='OBSKURA   GRAVA   F-04   7075'))

# ------------------------------------------------------------------ wire fronts
def rim_loop(P, surf, n, hh, tt, r, name, mat):
    """h across the lens plane, t along the view"""
    C2 = spline_closed(P, n); S, N = surf(C2); tan = nrm(np.roll(S, -1, 0)-np.roll(S, 1, 0)); H = nrm(np.cross(N, tan)); return loft(S, H, N, hh, tt, r, name, mat, closed=True, k=6, side=(3, 3)), C2

def bar(P, hh, tt, r, name, mat, up=(0, 1, 0), n=70, cap=(.25, .25), grp='front', side=(3, 3)):
    C = spline_open(P, n); tan = nrm(np.gradient(C, axis=0)); u = np.asarray(up, float); T = nrm(np.cross(tan, u)); H = nrm(np.cross(T, tan)); return loft(C, H, T, hh, tt, r, name, mat, grp, cap=cap, k=5, side=side)

def pads_arms(ps, surf, x, y, dx, mat, z=-7.6):
    for sx in (-1, 1):
        S = surf(np.array([[sx*x, y]]))[0][0]; at = np.array([sx*(x-dx), y-1.2, S[2]+z]); nn = np.array([-sx*.78, .08, -.62]); up = np.array([-sx*.30, .93, .10])
        ps += nosepad(at, nn, up, f'pad{sx}', 13.0, 7.2, 2.2); b = at-nrm(nn[None])[0]*.5
        ps.append(wire([S+[0, 3.2, -.6], S+[sx*.3, 3.9, -3.0], (S+b)/2+[sx*1.3, 3.4, -2.6], b+[sx*1.4, .9, 1.0], b], .46, f'padarm{sx}', mat))

def parapet():
    c = 35.4; P = np.array([(0,21.7),(-10,21.4),(-18,20.2),(-23.6,17.0),(-26.2,11.4),(-26.9,4),(-26.6,-4),(-25.0,-12),(-20.6,-19.0),(-13,-22.8),(-4,-24.0),(6,-23.4),(14,-20.4),(19.6,-14.4),(22.8,-6.5),(24.9,2.5),(26.0,10.4),(24.2,16.8),(18.4,20.2),(9,21.5)])*[1, .95]+[-c, -1.5]
    surf = surf_ball(300, 800); ps = []
    r, C2 = rim_loop(P, surf, 760, .82, 1.45, .32, 'rim', 'blackened'); ps += [r, r.mirror()]
    L = resample(C2, 460, True); q = lens(L, surf, 0., 1.6, 'lens0', 'lensdark', 1.7); ps += q+[x.mirror() for x in q]
    zt = lambda x, y: surf(np.array([[x, y]]))[0][0, 2]
    ytop = 20.6; ps.append(bar([(x, ytop+.35-.0009*x*x, zt(x, 20)+.5) for x in np.linspace(-31.5, 31.5, 9)], 1.15, .8, .3, 'brow', 'blackened', n=120))
    ps.append(bar([(-10.4, 8.6, zt(10, 8)-.2), (-7.4, 10.8, .4), (-3.6, 12.4, .9), (0, 12.8, 1.0), (3.6, 12.4, .9), (7.4, 10.8, .4), (10.4, 8.6, zt(10, 8)-.2)], 1.25, 1.0, .35, 'bridge', 'blackened', n=90))
    pads_arms(ps, surf, 11.4, -4.6, 2.2, 'blackened')
    y0 = 9.6; xe = -(c+26.0); ze = zt(xe, y0); hp = [bar([(xe+.6, y0, ze), (xe-3.5, y0, ze-.1), (xe-6.6, y0, ze-1.0), (xe-8.0, y0, ze-3.4), (xe-8.3, y0, ze-7.0)], 2.35, .95, .4, 'end', 'blackened', n=60)]
    piv = np.array([xe-6.3, y0, ze-8.6]); hp += barrels(piv, 1.35, [1.5, 1.5, 1.5], .1, 'knu', 'blackened', 'front', head='torx')
    pts = [(xe-8.35, y0, ze-7.4), (xe-8.9, y0, ze-20), (xe-9.3, y0+.2, ze-46), (xe-8.9, y0+.2, ze-78), (xe-7.6, y0-.4, ze-104), (xe-5.8, y0-6.4, ze-121), (xe-3.6, y0-15, ze-135), (xe-2.0, y0-23, ze-146)]
    hh = lambda s: 2.3-.55*sm(s, 6, 60)+.25*sm(s, 92, 100)+.9*sm(s, 104, 138); tt = lambda s: .85-.15*sm(s, 5, 50)+.75*sm(s, 92, 100)+.2*sm(s, 110, 140)
    A = [temple(-1, pts, hh, tt, 'arm', 'blackened', r=.4, cap=(.25, 3.6), n=380, crown=.03, side_n=(4, 4))]
    ps += hp+[h.mirror() for h in hp]+A+[a.mirror(None, 'tr') for a in A]
    return dict(parts=ps, pivot=piv, fold=(87.2, 85.2), name='parapet', text=dict(arm='OBSKURA   PARAPET   F-05   7075'))

def subject():
    c = 33.6; P = np.array([(-22.6,3),(-22.3,8.6),(-20.4,11.6),(-15,12.7),(-5,13.4),(5,13.2),(13,11.9),(18.6,9.7),(21.6,6.6),(22.9,2),(22.7,-4),(21.5,-9.6),(18.4,-12.5),(10,-13.4),(0,-13.4),(-10,-12.3),(-17.4,-10.5),(-21,-7.7),(-22.4,-3)])+[-c, 0]
    surf = surf_ball(300, 700); ps = []
    r, C2 = rim_loop(P, surf, 760, .78, 1.15, .42, 'rim', 'steelp'); ps += [r, r.mirror()]
    L = resample(C2, 420, True); q = lens(L, surf, 0., 1.3, 'lens0', 'lensdark', 1.6); ps += q+[x.mirror() for x in q]
    zt = lambda x, y: surf(np.array([[x, y]]))[0][0, 2]
    ps.append(bar([(-11.6, 3.4, zt(11, 4)), (-9.4, 5.2, .5), (-6, 6.4, 1.4), (-2.5, 6.9, 1.8), (2.5, 6.9, 1.8), (6, 6.4, 1.4), (9.4, 5.2, .5), (11.6, 3.4, zt(11, 4))], .82, .95, .5, 'bridge', 'steelp', n=110))
    pads_arms(ps, surf, 11.6, -3.6, 2.4, 'steelp', -7.0)
    y0 = 3.6; xe = -(c+22.5); ze = zt(xe, y0); hp = [bar([(xe+.5, y0, ze), (xe-4, y0, ze), (xe-7.0, y0, ze-.4), (xe-8.8, y0, ze-2.0), (xe-9.3, y0, ze-5.0), (xe-9.4, y0, ze-8.0)], 1.35, .9, .45, 'end', 'steelp', n=70)]
    hp.append(screw(1.0, .3, 'slot', (xe-3.8, y0, ze+.92), (0, 0, 1), 'esc', 'steelp', rot=.5))
    piv = np.array([xe-7.6, y0, ze-9.2]); hp += barrels(piv, 1.3, [1.2, 1.3, 1.2], .08, 'knu', 'steelp', 'front')
    pts = [(xe-9.4, y0, ze-8.3), (xe-9.7, y0, ze-20), (xe-9.8, y0+.2, ze-46), (xe-9.2, y0+.2, ze-78), (xe-7.6, y0-.3, ze-103), (xe-5.8, y0-6, ze-120), (xe-3.6, y0-14.5, ze-134), (xe-2.2, y0-22, ze-144)]
    hh = lambda s: 1.25-.3*sm(s, 4, 40)+.65*sm(s, 104, 136); tt = lambda s: .72-.08*sm(s, 5, 50)+.35*sm(s, 104, 136)
    A = [temple(-1, pts, hh, tt, 'arm', 'steelp', r=.42, cap=(.2, 1.9), n=360, side_n=(3, 3))]
    ps += hp+[h.mirror() for h in hp]+A+[a.mirror(None, 'tr') for a in A]
    return dict(parts=ps, pivot=piv, fold=(88.2, 86.6), name='subject', text={})

ALL = dict(nulla=nulla, kastel=kastel, vitrine=vitrine, grava=grava, parapet=parapet, subject=subject)

def save(d, path):
    o = {'pivot': d['pivot'], 'fold': np.array(d['fold']), 'names': np.array([p.name for p in d['parts']]), 'mats': np.array([p.mat for p in d['parts']]), 'grps': np.array([p.grp for p in d['parts']])}
    for i, p in enumerate(d['parts']):
        o[f'v{i}'] = p.v.astype('f4'); o[f'n{i}'] = p.n.astype('f4'); o[f'uv{i}'] = p.uv.astype('f4'); o[f'f{i}'] = p.f.astype('i4')
    np.savez_compressed(path, **o)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k in (sys.argv[2:] or ALL):
        d = ALL[k](); save(d, f'{out}/{k}.npz'); v = np.vstack([p.v for p in d['parts']]); print(k, 'parts', len(d['parts']), 'verts', len(v), 'tris', sum(len(p.f) for p in d['parts']), 'bbox', v.min(0).round(1), v.max(0).round(1))
