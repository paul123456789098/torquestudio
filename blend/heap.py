# Drops the first screen's things on the table with rigid bodies and writes their resting poses.
# python3 heap.py <raw bake dir> <out.json> [seed]
import bpy, sys, json, math, struct, random
import numpy as np
from mathutils import Matrix, Vector, Quaternion, Euler
SRC, OUT = sys.argv[1], sys.argv[2]; SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1; random.seed(SEED); K = .01
# page axes: x right, y up, z to the viewer  ->  blender: x, z, -y
P2B = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); B2P = P2B.inverted()
def raw(n):
    b = open(f'{SRC}/{n}.raw','rb').read(); V, I = struct.unpack('<II', b[:8]); P = np.frombuffer(b, '<f4', V*3, 8).reshape(-1,3); F = np.frombuffer(b, '<u4', I, 8 + V*(3+3+2)*4).reshape(-1,3); return P, F
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.rigidbody.world_add(); rw = sc.rigidbody_world; rw.substeps_per_frame = 40; rw.solver_iterations = 60; sc.gravity = (0,0,-9.8); sc.frame_end = 420; rw.point_cache.frame_end = 420
def body(o, shape, mass, fr=.7, kind='ACTIVE', damp=.12):
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type=kind); r = o.rigid_body; r.collision_shape = shape; r.mass = mass; r.friction = fr; r.restitution = .05; r.use_margin = True; r.collision_margin = .008; r.linear_damping = damp; r.angular_damping = .35; o.select_set(False); return r
def mesh(name, V, F):
    m = bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); m.update(); o = bpy.data.objects.new(name, m); sc.collection.objects.link(o); return o
def box(name, c, s):
    x,y,z = s; V = [(c[0]+a*x/2, c[1]+b*y/2, c[2]+d*z/2) for a in (-1,1) for b in (-1,1) for d in (-1,1)]; F = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o = mesh(name, V, F); return o
def hull(P):
    from scipy.spatial import ConvexHull
    P = P[np.random.RandomState(0).permutation(len(P))[:6000]]; h = ConvexHull(P); u = np.unique(h.simplices); return P[u], None
floor = box('floor', (3,-1.6,-.2), (22,3.24,.4)); body(floor, 'CONVEX_HULL', 1, .9, 'PASSIVE'); wall = box('wall', (3,.35,2), (22,.5,8)); body(wall, 'CONVEX_HULL', 1, .4, 'PASSIVE')
T = {} ; S = dict(house=1.04, umbrella=.86, acorn=1.0, taxes=.86, will=.84, bobber=.84, bootie=.98)
def thing(n, x, y, z, e, m, parts=None):
    P, F = raw(n); s = S[n]*K; Q = (P*s); Qb = np.stack([Q[:,0], -Q[:,2], Q[:,1]], 1); V, _ = hull(Qb); o = mesh(n, V, []); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.convex_hull(bm, input=bm.verts); bm.to_mesh(o.data); bm.free()
    if parts == 'umbrella': # canopy as a shell of wedges, shaft and crook as boxes: a hull would be a solid lump
        bpy.data.objects.remove(o); keep = []; q = Qb; top = q[:,2].max(); r = np.hypot(q[:,0], q[:,1]); can = q[(r > .12)]; a = np.arctan2(can[:,1], can[:,0]); root = None
        me = []; from scipy.spatial import ConvexHull
        o = bpy.data.objects.new(n, None); sc.collection.objects.link(o); bmA = bmesh.new()
        for i in range(8):
            lo, hi = -math.pi + i*math.pi/4 - .02, -math.pi + (i+1)*math.pi/4 + .02; c = can[(a >= lo) & (a <= hi) & (can[:,2] > can[:,2].max() - .75)]
            if len(c) < 12: continue
            c = c[np.random.RandomState(1).permutation(len(c))[:900]]
            for k0, k1 in ((0,.34),(.3,.7),(.66,1.02)):
                rr = np.hypot(c[:,0], c[:,1]); R = rr.max(); d = c[(rr >= k0*R) & (rr <= k1*R)]
                if len(d) >= 8: me.append(d)
        sh = q[(r < .1)]; zs = np.linspace(sh[:,2].min(), sh[:,2].max(), 7)
        for i in range(6):
            d = sh[(sh[:,2] >= zs[i]-.02) & (sh[:,2] <= zs[i+1]+.02)]
            if len(d) >= 8: me.append(d[np.random.RandomState(2).permutation(len(d))[:300]])
        lowz = q[:,2].min(); cr = q[q[:,2] < lowz + .45]; 
        for a0 in np.linspace(cr[:,0].min(), cr[:,0].max(), 4)[:-1]:
            w = (cr[:,0].max()-cr[:,0].min())/3; d = cr[(cr[:,0] >= a0-.01) & (cr[:,0] <= a0+w+.01)]
            if len(d) >= 8: me.append(d[np.random.RandomState(3).permutation(len(d))[:300]])
        bpy.data.objects.remove(o); o = box(n, (0,0,.1), (.05,.05,.05)); cs = []
        for i, d in enumerate(me):
            try: h = ConvexHull(d)
            except Exception: continue
            c = mesh(f'{n}_{i}', d[np.unique(h.simplices)], []); bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.convex_hull(bm, input=bm.verts); bm.to_mesh(c.data); bm.free(); c.parent = o; cs.append(c)
        for c in cs: body(c, 'CONVEX_HULL', .01)
        r = body(o, 'COMPOUND', m, .8); 
    else: r = body(o, 'CONVEX_HULL', m, .85 if n not in ('bobber','acorn') else .95)
    o.rotation_mode = 'QUATERNION'; q = Euler(e, 'XYZ').to_quaternion() if len(e) == 3 else Quaternion((e[3], *e[:3])); Mp = Matrix.Translation(Vector((x*K, y*K, z*K))) @ q.to_matrix().to_4x4(); Mb = P2B @ Mp @ B2P; o.matrix_world = Mb; T[n] = o; return o
def arm(name, L, s, h, x, y, z, e, m=.12):
    al = L*s; V = []; F = []; N = 18
    for i in range(N+1):
        u = i/N; k = (1-u/max(s,.02)) if u < s else (u-s)/max(1-s,.02); px = u*L-al; py = h*(1-k*k) - h
        for j in range(6): a = j/6*2*math.pi; V.append(((px)*K, -math.sin(a)*3*K, (py+math.cos(a)*3)*K))
    for i in range(N):
        for j in range(6): a = i*6+j; b = i*6+(j+1)%6; F.append((a,b,b+6,a+6))
    o = box(name, (0,0,0), (.02,.02,.02)); cs = []
    for i in range(0, N, 3):
        c = mesh(f'{name}_{i}', V[i*6:(i+4)*6], []); import bmesh; bm = bmesh.new(); bm.from_mesh(c.data); bmesh.ops.convex_hull(bm, input=bm.verts); bm.to_mesh(c.data); bm.free(); c.parent = o; cs.append(c)
    for c in cs: body(c, 'CONVEX_HULL', .01)
    body(o, 'COMPOUND', m, .8); o.rotation_mode = 'QUATERNION'; q = Euler(e, 'XYZ').to_quaternion(); Mp = Matrix.Translation(Vector((x*K, y*K, z*K))) @ q.to_matrix().to_4x4(); o.matrix_world = P2B @ Mp @ B2P; T[name] = o; A[name] = (L, s, h); return o
A = {}; J = lambda a: random.uniform(-a, a); C = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
d = dict(house=(468,64,118,(0,-.42,0),1.7), umbrella=(196,130,150,(.55,.4,.95),.5), taxes=(330,110,96,(-.42,.12,.05),.9), will=(590,110,150,(-1.25,.3,.12),.6), acorn=(300,60,232,(1.35,.5,.25),.8), bobber=(118,60,236,(.5,0,1.2),.4), bootie=(420,70,236,(-1.35,.6,-.2),.5)); d.update({k: tuple(tuple(q) if isinstance(q, list) else q for q in v) for k, v in C.get('things', {}).items()})
PL = C.get('placed', {})
for n, v in PL.items():
    o = thing(n, v[0], v[1], v[2], tuple(v[3]), 1., n if n == 'umbrella' else None); o.rigid_body.type = 'PASSIVE'; o.rigid_body.kinematic = False
    if len(v[3]) == 4: q = Quaternion((v[3][3], *v[3][:3])); Mp = Matrix.Translation(Vector((v[0]*K, v[1]*K, v[2]*K))) @ q.to_matrix().to_4x4(); o.matrix_world = P2B @ Mp @ B2P
for n, v in d.items():
    if n in PL: continue
    thing(n, v[0]+J(10), v[1], v[2]+J(6), tuple(a+J(.06) for a in v[3]), v[4], n if n == 'umbrella' else None)
W = dict(umbrella=2.1, acorn=.9, taxes=1.2, will=1.0, bobber=.7, bootie=.95, house=1.7); wt = lambda k: W[k] if isinstance(k, str) else wt(k[0]) + wt(k[1]) + .42
D = ('acorn','taxes'); B = ('umbrella', D); F_ = ('bobber','bootie'); E = ('will', F_); C_ = (E, 'house'); A_ = (B, C_); bal = lambda k: (wt(k[1])+.15)/(wt(k[0])+wt(k[1])+.3)
da = dict(A=(330,A_,30,330,430,190,(.2,.05,0)), B=(236,B,24,200,360,200,(-.5,.2,.1)), D=(196,D,20,300,300,170,(.9,-.2,0)), C=(250,C_,24,520,370,170,(-.7,-.1,0)), E=(210,E,20,400,310,200,(.6,.2,0)), F=(150,F_,16,500,270,215,(1.2,-.1,0))); da.update({k: tuple(tuple(q) if isinstance(q, list) else q for q in v) for k, v in C.get('arms', {}).items()})
for n in ('ABDCEF' if not C.get('noarms') else ''):
    L, k, h, x, y, z, e = da[n]; k = k if isinstance(k, tuple) else dict(A=A_,B=B,D=D,C=C_,E=E,F=F_)[n]; arm('arm'+n, L, bal(k), h, x+J(8), y, z+J(6), tuple(a+J(.15) for a in e))
for f in range(1, 400): sc.frame_set(f)
def pose(o):
    M = B2P @ o.matrix_world @ P2B; t = M.translation / K; q = M.to_quaternion(); return M, dict(x=round(t.x,2), y=round(t.y,2), z=round(t.z,2), q=[round(q.x,5), round(q.y,5), round(q.z,5), round(q.w,5)])
R = {}; RA = []
for n, o in T.items():
    M, r = pose(o)
    if n[:3] == 'arm':
        L, sb, h = A[n]; f = lambda x, y: [round(c/K, 2) for c in (M @ Vector((x*K, y*K, 0)))]; RA.append(dict(A=f(-L*sb, -h), B=f(L*(1-sb), -h), P=f(0, 0)))
    else: R[n] = r

if C.get('noarms'): print('POSE', json.dumps({k: R[k] for k in ('umbrella','acorn','bobber')})); json.dump(dict(things=R, arms=[]), open(OUT, 'w')); sys.exit()
ds = lambda a, b: math.dist(a, b); a = dict(zip('ABDCEF', RA)); L = C.get('cords', dict(B=66, C=44, D=96, E=84, F=62)); chk = {k: round(ds(a[p][e], a[k]['P']) - L[k], 1) for k, p, e in (('B','A','A'),('C','A','B'),('D','B','B'),('E','C','A'),('F','E','B'))}; hi = max(max(r[k][1] for k in 'AB') for r in RA); zr = (min(min(r[k][2] for k in 'AB') for r in RA), max(max(r[k][2] for k in 'AB') for r in RA))
print('SEED', SEED, 'over', round(sum(max(0, v) for v in chk.values()), 1), chk, 'top', hi, 'z', zr); json.dump(dict(things=R, arms=RA), open(OUT, 'w'))
