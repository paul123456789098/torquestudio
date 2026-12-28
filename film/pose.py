# the folded frames standing in a tray, front up and facing the viewer
import numpy as np, sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','geo')); sys.path.insert(0,H)
from scipy.spatial import ConvexHull
ALL=['nulla','kastel','vitrine','grava','parapet','subject']; NPZ=os.path.join(H,'..','geo','npz')
def rot_y(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def parts(nm,k=1.):
    d=np.load(f'{NPZ}/{nm}.npz'); piv=d['pivot']; fd=d['fold']; V=[];F=[]
    for i in range(len(d['names'])):
        v=d[f'v{i}'].astype(float); g=str(d['grps'][i])
        if g in('tl','tr'):
            sx=1 if g=='tl' else -1; q=piv*[sx,1,1]; a=np.radians(fd[0] if sx>0 else fd[1])*k*(-1 if sx>0 else 1); v=(v-q)@rot_y(a).T+q
        V.append(v);F.append(d[f'f{i}'])
    return V,F
def stand(nm,k=1.,down=(0,-1,0),lim=50):
    V,F=parts(nm,k); W=np.vstack(V); com=np.zeros(3);m=0
    for v,f in zip(V,F): a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1); com+=((a+b+c)/3*ar[:,None]).sum(0);m+=ar.sum()
    com/=m; H=ConvexHull(W); eq=np.unique(np.round(H.equations,4),axis=0); g=np.asarray(down,float); best=[]
    for e in eq:
        n=e[:3]; ang=np.degrees(np.arccos(np.clip(n@g,-1,1)))
        if ang>lim: continue
        on=W[np.abs(W@n+e[3])<.05]; x=np.cross(n,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(n,x); P=np.stack([on@x,on@y],1); c=np.array([com@x,com@y])
        try: h=ConvexHull(P); ok=(h.equations[:,:2]@c+h.equations[:,2]).max(); 
        except Exception: continue
        if ok<0: best.append((ang,-ok,n))
    best.sort(key=lambda t:t[0]); 
    if not best: return None
    ang,marg,n=best[0]; up=-n; x=np.array([1.,0,0]); x=x-up*(x@up); x/=np.linalg.norm(x); z=np.cross(x,up); R=np.stack([x,up,z]); Q=W@R.T
    return R,Q[:,1].min(),ang,marg,Q
if __name__=='__main__':
    o={}
    for nm in ALL:
        r=stand(nm); 
        if r is None: print(nm,'no stable'); continue
        R,lo,a,m,Q=r; mid=(Q.max(0)+Q.min(0))/2; print(nm,'tilt',round(a,1),'margin',round(m,1),'h',round(Q[:,1].max()-lo,1),'x',Q[:,0].min().round(1),Q[:,0].max().round(1),'z',Q[:,2].min().round(1),Q[:,2].max().round(1)); o[nm+'_R']=R;o[nm+'_t']=np.array([-mid[0],-lo,-mid[2]])
    np.savez(os.path.join(H,'pose.npz'),**o)
