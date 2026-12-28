# parts of one room's geometry that stick out into a neighbouring room. usage: overrun.py
import numpy as np,sys
O='/home/claude/og/out/'
R={'a2':((-9.5,-7.6,-10.2),(9.5,-.45,0)),'z1':((-3.0,-6.4,-25),(9.2,6,-10.6)),'z2':((-15.0,-4.3,-15.1),(-3.35,-.9,-10.66)),'z3':((-33,-7.6,-37),(-10,.4,-15.5)),'z4':((-50.6,-4.3,-41.6),(-9.4,-.3,-37.4)),'z5':((-50.6,-4.3,-37),(-46.2,-.8,-25.6)),'z6':((-61.6,-4.3,-29.3),(-51.1,-.95,-22)),'b1':((-100,-4.35,-21),(-48.5,.4,-15.1))}
def clip(q,lo,hi):
    for ax in range(3):
        for v,g in ((lo[ax],1),(hi[ax],-1)):
            r=[]
            for j in range(len(q)):
                A,B=q[j],q[(j+1)%len(q)]; da,db=(A[ax]-v)*g,(B[ax]-v)*g
                if da>=0: r.append(A)
                if da*db<0: r.append(A+(B-A)*(da/(da-db)))
            q=r
            if len(q)<3: return None
    return np.array(q)
def area(q): return .5*np.linalg.norm(np.cross(q[1:-1]-q[0],q[2:]-q[0]).sum(0))
for B in R:
    z=np.load(O+B+'_geo.npz',allow_pickle=True); P=z['p'].reshape(-1,3,3).astype(float); ob=z['o'].reshape(-1,3)[:,0]; names=[str(v) for v in z['names']]; mt=z['m'].reshape(-1); mt=mt if len(mt)==len(P) else mt.reshape(-1,3)[:,0]; s=np.load(O+B+'_soup.npz',allow_pickle=True); SP=s['p'][s['f']].astype(float); so=s['g'][s['f'][:,0]]
    for A in R:
        if A==B: continue
        lo,hi=np.array(R[A][0],float)+.004,np.array(R[A][1],float)-.004
        for kind,T,Q in (('wall',P,ob),('thing',SP,so)):
            I=np.nonzero((T.max(1)>lo).all(1)&(T.min(1)<hi).all(1))[0]; acc={}
            for i in I:
                q=clip(list(T[i]),lo,hi)
                if q is None: continue
                a=area(q); k=int(Q[i])
                if a>1e-6: d=acc.setdefault(k,[0,q.min(0),q.max(0),names[mt[i]] if kind=='wall' else '']); d[0]+=a; d[1]=np.minimum(d[1],q.min(0)); d[2]=np.maximum(d[2],q.max(0))
            for k,d in sorted(acc.items(),key=lambda t:-t[1][0]):
                if d[0]>1e-4: print(f'{B} -> into {A}: {kind} {k} {d[3]} {d[0]:.4f} m2 from {d[1].round(3).tolist()} to {d[2].round(3).tolist()}')
