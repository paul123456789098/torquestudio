# how each folded frame really comes to lie, front up: the face of the convex hull it settles on
import numpy as np
from scipy.spatial import ConvexHull
def rot_y(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def folded(d, k=1.):
    """vertices of all parts with the arms closed by k (0..1)"""
    V=[]; piv=d['pivot']
    for p in d['parts']:
        v=p.v
        if p.grp in('tl','tr'):
            sx=1 if p.grp=='tl' else -1; q=piv*[sx,1,1]; a=np.radians(d['fold'][0 if sx>0 else 1])*k*(-1 if sx>0 else 1); v=(v-q)@rot_y(a).T+q
        V.append(v)
    return V
def settle(d, k=1., down=(0,0,-1)):
    V=folded(d,k); W=np.vstack(V); 
    com=np.zeros(3); m=0
    for p,v in zip(d['parts'],V):
        a=v[p.f[:,0]];b=v[p.f[:,1]];c=v[p.f[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2; com+=((a+b+c)/3*ar[:,None]).sum(0); m+=ar.sum()
    com/=m; H=ConvexHull(W); eq=np.unique(np.round(H.equations,5),axis=0); g=np.asarray(down,float); best=None
    for e in eq:
        n=e[:3]; ang=np.degrees(np.arccos(np.clip(n@g,-1,1)))
        if ang>40: continue
        on=W[np.abs(W@n+e[3])<.02]
        # centre of mass above the support polygon?
        x=np.cross(n,[0,1,0.]); x/=np.linalg.norm(x); y=np.cross(n,x); P=np.stack([on@x,on@y],1); c=np.array([com@x,com@y])
        try: h=ConvexHull(P); ok=(h.equations[:,:2]@c+h.equations[:,2]).max()<0
        except Exception: ok=False
        if ok and (best is None or ang<best[0]): best=(ang,n,e[3])
    ang,n,off=best
    # rotation that takes n to -Y (down), keeping the front's x to the right
    dn=n; up=-dn; x=np.array([1.,0,0]); x=x-up*(x@up); x/=np.linalg.norm(x); z=np.cross(x,up); R=np.stack([x,up,z])   # rows: new axes; y is up
    return R, float((W@R.T)[:,1].min()), ang
if __name__=='__main__':
    from frames import ALL
    for k in ALL:
        d=ALL[k](); R,lo,a=settle(d); W=np.vstack(folded(d))@R.T; print(k,'tilt',round(a,1),'height',round(W[:,1].max()-lo,1),'span',(W.max(0)-W.min(0)).round(1))
