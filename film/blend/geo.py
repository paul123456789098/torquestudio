# the shape of the house, piece by piece, for the page: boards as boxes, everything turned or bent as it is
import sys, os, numpy as np, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, stage, kit, mathutils
REC = {}; ob_, or_ = kit.Batch.boxes, kit.Batch.raw; BUSY = [0]
def boxes(s, C, S, R=None, ch=.004, seed=0, rnd=None, skew=None):
    n0 = len(s.V); BUSY[0] += 1; r = ob_(s, C, S, R, ch, seed, rnd, skew); BUSY[0] -= 1; C = np.atleast_2d(np.asarray(C, float)); n = len(C); S = np.array(np.broadcast_to(np.asarray(S, float), (n, 3))); R = np.array(np.broadcast_to(np.eye(3) if R is None else np.asarray(R, float), (n, 3, 3)))
    REC.setdefault(s.name, []).append(('skew', s.V[-1].reshape(n, 24, 3).copy()) if skew is not None else ('box', C.copy(), S, R)); return r
def raw(s, V, F, U=None, rnd=.5, smooth=True):
    r = or_(s, V, F, U, rnd, smooth); REC.setdefault(s.name, []).append(('raw', np.asarray(V, float).copy(), [list(map(int, f)) for f in np.asarray(F).tolist()] if not isinstance(F, list) else [list(map(int, f)) for f in F], smooth)); return r
kit.Batch.boxes = boxes; kit.Batch.raw = raw
import house
s = stage.reset(False); obs = house.build(lamps=1.)
for k, o in obs.items():
    if o.type == 'MESH' and np.abs(np.array(o.matrix_world) - np.eye(4)).max() > 1e-5: print('moved', k, np.array(o.matrix_world).round(3).tolist())
pickle.dump(REC, open('/tmp/house.pkl', 'wb'))
for k, v in REC.items(): print(k, 'boxes', sum(len(q[1]) for q in v if q[0] == 'box'), 'skewed', sum(len(q[1]) for q in v if q[0] == 'skew'), 'raw pieces', sum(q[0] == 'raw' for q in v), 'verts', sum(len(q[1]) for q in v if q[0] == 'raw'), 'faces', sum(len(q[2]) for q in v if q[0] == 'raw'))
print({k: getattr(house, k) for k in ('LX', 'LY', 'RZ', 'ANG', 'WH') if hasattr(house, k)}, list(obs))
