# the person in the hall walks: one half of a step cycle in twelve frames, the other half is its mirror. phase 0 is the right heel touching the ground
import sys,numpy as np; sys.path.insert(0,'/home/claude/og/film/geo')
from people import *
from scipy.interpolate import CubicSpline
def cur(K): x=np.array([k[0] for k in K]); y=np.array([k[1] for k in K],float); y[-1]=y[0]; return CubicSpline(x,y,bc_type='periodic')
HIP=cur([(0,25),(.12,21),(.30,6),(.48,-13),(.60,-8),(.74,14),(.88,27),(1,25)]); KNEE=cur([(0,5),(.13,17),(.30,9),(.42,9),(.52,24),(.62,48),(.72,57),(.84,30),(.94,7),(1,5)]); FOOT=cur([(0,-13),(.10,0),(.25,-3),(.42,-8),(.54,16),(.64,14),(.78,-3),(.90,-8),(1,-13)])
def pose(p):
    a,b=p%1,(p+.5)%1; L=lambda q:(float(HIP(q)),2.2,max(2.,float(KNEE(q)))); arm=lambda q:(float(-.72*(HIP(q)-7)),6.5,15+8*max(0,-(HIP(q)-7)/20),0)
    return dict(arm=[arm(b),arm(a)],leg=[L(b),L(a)],foot=(float(FOOT(b)),float(FOOT(a))))
W=dict(sex='w',dress=.43,hair='bun')
if __name__=='__main__':
    import fast_simplification as fs, cv2; out={}; ims=[]; N=12
    for i in range(N+1):
        if i<N: V,F,J=make(pose(i/24.),lean=2.5,twist=5*np.cos(2*np.pi*i/24.),**W); n='%d'%i
        else: d=np.load('/home/claude/og/film/geo/people.npz'); V,F=d['V_w_stand'],d['F_w_stand']; n='s'
        V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.935); out['V_'+n]=V.astype(np.float32); out['F_'+n]=F.astype(np.int32); print(n,len(V),len(F),V.min(0).round(2),V.max(0).round(2))
        for ax in (0,1):
            im=np.full((420,230),235,np.uint8); P=np.stack([115+V[:,ax]*200,400-V[:,2]*200],-1); [cv2.fillConvexPoly(im,(t*8).astype(np.int32),20,shift=3) for t in P[F]]; ims.append(im)
    np.savez_compressed('/home/claude/og/film/geo/walk.npz',**out); a=np.vstack([np.hstack(ims[0::2]),np.hstack(ims[1::2])]); cv2.imwrite('/tmp/walk.png',cv2.resize(a,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))
