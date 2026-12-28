"""leaf outline + fields. Local frame: leaf axis = +x, centre of the clover at (0,0), R=1 = outer reach of lobes."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
def bez(p0,p1,p2,p3,n):
    t=np.linspace(0,1,n,endpoint=False)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
def outline(n=6000):
    # upper half from inner tip to notch
    a=[((.075,.0),(.075,.022),(.085,.038),(.110,.062)),
       ((.110,.062),(.235,.182),(.330,.300),(.455,.420)),
       ((.455,.420),(.590,.548),(.790,.560),(.905,.440)),
       ((.905,.440),(1.010,.330),(1.015,.150),(.915,.045)),
       ((.915,.045),(.900,.028),(.884,.012),(.884,.000))]
    up=np.concatenate([bez(*s,n) for s in a]); lo=up[1:][::-1]*[1,-1]
    p=np.concatenate([up,[[.884,0]],lo]); return p
def fields(N=1024,x0=-.04,x1=1.08,y0=-.62,y1=.62):
    P=outline(); 
    # resample uniformly
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[P,P[:1]],axis=0).T))]; s=np.linspace(0,d[-1],24000,endpoint=False)
    Q=np.r_[P,P[:1]]; P=np.stack([np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1])],1)
    # soften corners a little
    k=60; ker=np.hanning(2*k+1); ker/=ker.sum(); P=np.stack([np.convolve(np.r_[P[-k:,i],P[:,i],P[:k,i]],ker,'valid') for i in (0,1)],1)
    H=int(round(N*(y1-y0)/(x1-x0))); xs=x0+(np.arange(N)+.5)*(x1-x0)/N; ys=y0+(np.arange(H)+.5)*(y1-y0)/H
    X,Y=np.meshgrid(xs,ys); T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.hypot(*T.T)[:,None]; Nn=np.stack([T[:,1],-T[:,0]],1)
    t=cKDTree(P); dist,idx=t.query(np.stack([X.ravel(),Y.ravel()],1),workers=-1)
    v=np.stack([X.ravel(),Y.ravel()],1)-P[idx]; sg=np.sign((v*Nn[idx]).sum(1)); 
    area=.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)); sg=sg*np.sign(area)
    # refine with tangent-plane distance
    d2=(sg*dist).reshape(H,N)
    return P,X,Y,d2,(x0,x1,y0,y1)
def poisson(mask,h,it=0):
    """solve lap u=-1 inside mask, u=0 outside : multigrid-ish via sparse solve"""
    import scipy.sparse as sp, scipy.sparse.linalg as sla
    H,W=mask.shape; id=-np.ones(mask.shape,int); id[mask]=np.arange(mask.sum()); n=mask.sum(); ii,jj=np.nonzero(mask)
    rows=[np.arange(n)];cols=[np.arange(n)];vals=[4*np.ones(n)]
    for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
        k=id[np.clip(ii+di,0,H-1),np.clip(jj+dj,0,W-1)]; ok=k>=0; rows.append(np.arange(n)[ok]);cols.append(k[ok]);vals.append(-np.ones(ok.sum()))
    A=sp.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)); u=sla.spsolve(A,np.full(n,h*h)); r=np.zeros(mask.shape); r[mask]=u; return r
if __name__=='__main__':
    P,X,Y,d2,b=fields(1024); print(d2.shape,d2.min(),d2.max(),b, 'angle max',np.degrees(np.max(np.arctan2(P[:,1],P[:,0]))))
    np.savez('leaf.npz',P=P,X=X,Y=Y,d2=d2,b=np.array(b))
    from PIL import Image, ImageDraw
    im=Image.new('RGB',(1000,1000),'white'); dr=ImageDraw.Draw(im)
    for k in range(4):
        a=np.radians(45+90*k); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); q=(P[::20]@R.T)*440+500; dr.polygon([tuple(v) for v in q],fill=(170,200,245),outline=(20,60,180))
    im.save('outline.png')
