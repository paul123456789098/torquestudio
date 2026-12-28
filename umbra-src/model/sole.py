# sole unit of Strata 01 as signed distance fields -> meshes
import numpy as np, sys, time
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from matplotlib.path import Path
from skimage.measure import marching_cubes
import curves as C
H=float(sys.argv[1]) if len(sys.argv)>1 and __name__=='__main__' else .5
def sstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smax(a,b,k):
    h=np.clip(.5+.5*(a-b)/k,0,1); return b+(a-b)*h+k*h*(1-h)
def smin(a,b,k): return -smax(-a,-b,k)
def pch(p): p=np.array(p,float); return PchipInterpolator(p[:,0],p[:,1],extrapolate=True)
def sd_poly(P,X,Y):
    """signed distance to a closed polyline, negative inside"""
    t=cKDTree(P); q=np.c_[X.ravel(),Y.ravel()]; d,i=t.query(q,k=1)
    n=len(P); a=P[i]; best=np.full(len(q),1e9)
    for j in (-1,0):
        p0=P[(i+j)%n]; p1=P[(i+j+1)%n]; e=p1-p0; w=q-p0; tt=np.clip((w*e).sum(1)/np.maximum((e*e).sum(1),1e-12),0,1); best=np.minimum(best,np.hypot(*(w-e*tt[:,None]).T))
    ins=Path(P).contains_points(q); return np.where(ins,-best,best).reshape(X.shape)
class G: pass
def upper_ring(dz=1.5,n=1440):
    """outline of the upper where it leaves the foam"""
    import upper as U
    P,u,v=U.surface(n,121); zt=C.TOP(P[:,:,0])-dz; d=P[:,:,2]-zt; k=np.argmax(d>0,axis=1); i=np.arange(n); k=np.maximum(k,1); a,b=d[i,k-1],d[i,k]; t=(-a/(b-a))[:,None]; return P[i,k-1]*(1-t)+P[i,k]*t
def grid(h):
    g=G(); g.h=h; g.x=np.arange(-6,312,h); g.y=np.arange(-64,68,h); g.X,g.Y=np.meshgrid(g.x,g.y,indexing='ij')
    g.D=sd_poly(C.outline(),g.X,g.Y); g.DU=sd_poly(upper_ring()[:,:2],g.X,g.Y); return g
# --- wall line: where the black trim shows on the side of the shoe
WALL=pch([(0,45.5),(14,46.4),(35,46.6),(65,45.2),(94,43.2),(114,40.6),(130,36.0),(143,31.0),(156,26.8),(173,23.0),(195,20.2),(216,19.6),(237,23.0),(255,29.0),(271,36.0),(284,43.0),(300,54.0)])
def part(x,D,y):
    """surface between the two foams: follows the sheet inside, climbs to the wall line outside"""
    p=C.PLATE(x); w=WALL(x); t=sstep(-20,-4.5,D); return p+(w-p)*t
def inset(x,z,D,y):
    b=C.BOT(x); t=C.TOP(x); w=WALL(x)
    heel=1-sstep(6,46,x); toe=sstep(262,300,x)
    r=np.clip((z-b)/np.maximum(w-b,4),0,1.0)
    low=(1-r)**1.7*(8.2-2.6*sstep(150,215,x)+3.2*heel-2.0*toe)               # tucks in towards the road
    u=np.clip((z-w)/np.maximum(t-w,4),0,1.3)
    up=1.0+u**1.5*(3.0+11.5*heel**2.2+1.0*toe)+1.5*np.sin(np.pi*np.clip(u,0,1))*(1-heel)*.9 # upper foam: a waist, then the lip
    return np.where(z<w,low,up*sstep(-.2,1.6,z-w)+0*low)
def ridges(x,z):
    """strata: contour lines pressed into the heel, they follow the wall line and die out towards the arch"""
    w=WALL(x); s=(w-3.2-z)/3.55
    c=.5+.5*np.cos(2*np.pi*(s-.0)); g=np.clip((c-.62)/.38,0,1)**1.2
    m=sstep(.55,1.0,s)*(1-sstep(6.4,7.0,s))*(1-sstep(86,128,x+6*s))*sstep(-2,3,x+20)
    s2=(w-4.6-z)/2.9; c2=.5+.5*np.cos(2*np.pi*s2); m2=sstep(.55,1.0,s2)*(1-sstep(3.4,4.0,s2))*sstep(214,246,x-7*s2)*(1-sstep(284,297,x+5*s2))
    return g*m+np.clip((c2-.66)/.34,0,1)**1.2*m2*.62
def window(x,z):
    s=np.clip((x-124)/(192-124),0,1); hw=6.4*np.sin(np.pi*s**.86)**.9; zc=WALL(x)-1.0-hw*.86
    return np.abs(z-zc)-hw, s
# --- rubber plan
def capsule(X,Y,a,b,r):
    a=np.array(a,float); b=np.array(b,float); d=b-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d),0,1); return np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1])-r
def rubber_plan(X,Y,D):
    """forefoot: one web with foam showing through long windows; heel: two crescents"""
    fore=smax(D+7.0-3.0*sstep(250,300,X),(177+.20*np.abs(Y+4)**1.12*.9)-X,9)
    fore=smax(fore,(np.abs(Y-2.5)-(60-.92*np.maximum(0,X-246)+.0030*np.maximum(0,X-246)**2))*.78,7)
    w1=capsule(X,Y,(203,21),(246,17.4),6.4); w2=capsule(X,Y,(198,-13.4),(250,-12.4),6.2); w3=capsule(X,Y,(208,-36.4),(238,-33.4),4.6); w4=capsule(X,Y,(206,42.6),(232,39.8),4.2)
    w5=capsule(X,Y,(264,2.4),(285,1.6),4.2)
    for w in (w1,w2,w3,w4,w5): fore=smax(fore,-w,2.2)
    hl=smax(smax(D+7.0,X-80,8),8.5+.02*(X-40)-(-Y),4); hm=smax(smax(D+7.0,X-64,8),9.5-Y,4)
    heel=np.minimum(hl,hm)
    return fore,heel
def pressure(X,Y):
    g=lambda cx,cy,sx,sy,a:a*np.exp(-((X-cx)/sx)**2-((Y-cy)/sy)**2)
    return g(218,28,46,30,1.0)+g(212,-24,44,26,.86)+g(272,16,26,24,.72)+g(40,-6,46,34,1.05)+g(120,-22,60,20,.30)
def build(h):
    g=grid(h); X,Y,D=g.X,g.Y,g.D; out={}
    fr,hr=rubber_plan(X,Y,D); g.fr,g.hr=fr,hr; R=np.minimum(fr,hr)
    z=np.arange(-3,68,h); g.z=z
    Z=z[None,None,:]; X3=X[:,:,None]; Y3=Y[:,:,None]; D3=D[:,:,None].astype(np.float32)
    x1=g.x; bot=C.BOT(x1)[:,None,None]; top=C.TOP(x1)[:,None,None]
    S=np.empty(X.shape); P=C.PLATE(x1)[:,None]; W=WALL(x1)[:,None]; t=sstep(-20,-4.5,D); S=P+(W-P)*t; S3=S[:,:,None]
    ins=inset(g.x[:,None],z[None,:],None,None)[:,None,:]
    rid=ridges(g.x[:,None],z[None,:])[:,None,:]
    wall=(D3+ins+rid*1.25).astype(np.float32)
    # lower foam
    rec=(1.35+.62*(1-sstep(-1.2,.6,R)))[:,:,None]                       # rubber sits in a pocket
    cross=np.maximum(0,(np.abs(Y)-18)/26)**2*1.6                       # the bottom rounds up to the sides
    lo=smax(wall,(bot+rec+cross[:,:,None])-Z,6.0).astype(np.float32)
    lo=smax(lo,Z-(S3-.95),1.1)
    ch=capsule(X,Y,(-20,-1),(92,-2),5.6+.0*X)                          # split heel
    chd=(bot+(12.5-6.5*sstep(40,104,X)[:,:,None]))
    lo=smax(lo,-smax(ch[:,:,None],Z-chd,4.0),3.0)
    key=capsule(X,Y,(112,-3),(152,-3),8.6)                             # the sheet shows from below
    lo=smax(lo,-key[:,:,None],2.6)
    wz,_=window(g.x[:,None],z[None,:]); wz=wz[:,None,:]
    lo=smax(lo,-smax(wz,-(D3+15.5),3.0),1.6)
    out['lower']=(lo.astype(np.float32),z)
    # upper foam
    up=smax(wall,(S3+.95)-Z,1.1); up=smax(up,Z-(top+0*Y3),3.4)
    foot=C.FOOT(x1)[:,None]-C.INS+ .9*np.clip((np.abs(Y)-20)/18,0,2)**2
    DU=g.DU[:,:,None]+1.0+.16*np.maximum(0,top-3-Z)
    cup=smax(DU,foot[:,:,None]-Z,5.5)
    up=smax(up,-cup,1.5)
    out['upper']=(up.astype(np.float32),z)
    # insole
    il=smax(smax(DU+1.2,foot[:,:,None]+.05-Z,1.2),Z-(foot[:,:,None]+C.INS),1.6)
    out['insole']=(il.astype(np.float32),z)
    # black trim: the edge of the sandwich, set back from the wall, opening into the window
    tr=smax(np.abs(Z-S3)-.80,D3+ins+1.1,.5); tr=smax(tr,-(D3+17.0),.8); tr=smax(tr,30-X3,2.0); tr=smax(tr,X3-277,2.0)
    wb=smax(smax(wz-1.2,D3+ins+7.4+2.4*np.cos((Z-S3+7)*.36),1.2),-(D3+17.0),1.0)
    tr=smin(tr,wb,1.2)
    out['trim']=(tr.astype(np.float32),z)
    return g,out
def rubber(h,hz=.14):
    """rubber in a space that is flat on the road, then laid back on the sole"""
    g=grid(h); X,Y,D=g.X,g.Y,g.D; fr,hr=rubber_plan(X,Y,D); R=np.minimum(fr,hr)
    f=pressure(X,Y); gx,gy=np.gradient(f,h); gm=np.hypot(gx,gy)+2e-4
    # contour lines of the pressure map, spacing kept near 3 mm by reading the field through its own slope
    lv=f*17.0; ph=lv-np.round(lv); dist=np.abs(ph)/(gm*17.0)             # mm to the nearest contour
    rid=1-sstep(.60,1.0,dist); 
    slip=1-sstep(-3.4,-2.2,R)                                            # plain border around every piece
    lug=np.where(R<-2.8,rid,1.0); lug=rid*slip+(1-slip)
    tz=np.arange(-.6,2.9,hz); T=tz[None,None,:]
    lowz=(1.15*(1-lug))[:,:,None]                                        # 0 = touches the road, 1.15 = bottom of a groove
    edge=(R[:,:,None]+.35*np.clip((.8-T)/.8,0,1)**2)
    d=smax(smax(edge,(lowz-T)*.8,.45),T-2.06,.3).astype(np.float32)
    return g,d,tz,lug
def to_mesh(vol,org,h):
    v,f,n,_=marching_cubes(np.pad(vol,1,constant_values=5.),0.0,spacing=h); v=v-np.array(h)+np.array(org); return v.astype(np.float32),f[:,::-1].astype(np.int32)
if __name__=='__main__':
    t0=time.time(); g,o=build(H); m={}
    for k,(vol,z) in o.items():
        v,f=to_mesh(vol,(g.x[0],g.y[0],z[0]),(H,H,H)); m[k]=(v,f)
        a=v[f[:,0]];b=v[f[:,1]];c=v[f[:,2]]; V=np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6e3; print(k,len(v),len(f),'cm3 %.1f'%abs(V))
    g2,d,tz,lug=rubber(min(H,.45)); v,f=to_mesh(d,(g2.x[0],g2.y[0],tz[0]),(g2.h,g2.h,tz[1]-tz[0]))
    v[:,2]+=C.BOT(v[:,0])+np.maximum(0,(np.abs(v[:,1])-18)/26)**2*1.6; m['rubber']=(v,f)
    a=v[f[:,0]];b=v[f[:,1]];c=v[f[:,2]]; V=np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6e3; print('rubber',len(v),len(f),'cm3 %.1f'%abs(V))
    np.savez('/home/claude/umbra/out/sole.npz',**{k+'_v':v for k,(v,f) in m.items()},**{k+'_f':f for k,(v,f) in m.items()}); print('%.1fs'%(time.time()-t0))
