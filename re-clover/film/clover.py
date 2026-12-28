# glass clover as one body: smooth union of four inflated leaves, a node and a stem. units: cm
import numpy as np, numba as nb, math, sys, time
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from skimage import measure
# ---- outline of a leaf, a unit long: inflated height field from the poisson equation, no creases
HALF=np.array([(0.0,.030),(.055,.050),(.16,.125),(.31,.268),(.48,.418),(.64,.512),(.79,.532),(.915,.462),(.985,.330),(.995,.205),(.955,.095),(.885,.0)])
GX0,GX1,GY0,GY1,GN=-.25,1.25,-.75,.75,300
def catmull(P,n=24):
    P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=P[i-1],P[i],P[i+1],P[i+2]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    return np.vstack(o+[P[-2][None]])
def outline(seed):
    r=np.random.default_rng(seed); up=HALF.copy(); dn=HALF.copy(); 
    for h,k in((up,1),(dn,-1)):
        h[:,1]*=1+r.uniform(-.055,.055); h[1:-1]+=r.normal(0,.0075,(len(h)-2,2)); 
    n=.885+r.uniform(-.012,.012); up[-1,0]=dn[-1,0]=n; dn[:,1]*=-1
    a=catmull(up); b=catmull(dn); return np.vstack([a,b[::-1][1:]])
def field(seed):
    import cv2
    P=outline(seed); S=4; im=np.zeros((GN*S,GN*S),np.uint8); q=np.stack([(P[:,0]-GX0)/(GX1-GX0)*GN*S,(P[:,1]-GY0)/(GY1-GY0)*GN*S],1); cv2.fillPoly(im,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
    m=cv2.resize(im,(GN,GN),interpolation=cv2.INTER_AREA).astype(np.float32)/255; ins=m>.5; idx=-np.ones(ins.shape,int); k=np.argwhere(ins); idx[ins]=np.arange(len(k)); 
    R=[];C=[];V=[]; n=len(k); rhs=np.full(n,1.0)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        j=idx[k[:,0]+dy,k[:,1]+dx]; ok=j>=0; R.append(np.arange(n)[ok]);C.append(j[ok]);V.append(-np.ones(ok.sum()))
    R.append(np.arange(n));C.append(np.arange(n));V.append(np.full(n,4.0)); A=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(n,n)).tocsc(); f=np.zeros(ins.shape); f[ins]=splu(A).solve(rhs); f/=f.max()
    out=cv2.distanceTransform((~ins).astype(np.uint8),cv2.DIST_L2,5); ing=cv2.distanceTransform(ins.astype(np.uint8),cv2.DIST_L2,5); near=(ing>1.5)&(ing<4); sl=np.median(f[near]/ing[near]); f=np.where(ins,f,-out*sl); return nd.gaussian_filter(f,.8).astype(np.float32)
@nb.njit(fastmath=True,cache=True)
def samp(f,x,y):
    u=(x-GX0)/(GX1-GX0)*GN-.5; v=(y-GY0)/(GY1-GY0)*GN-.5
    if u<1: u=1.
    if v<1: v=1.
    if u>GN-3: u=GN-3.
    if v>GN-3: v=GN-3.
    i=int(u); j=int(v); a=u-i; b=v-j; return (f[j,i]*(1-a)+f[j,i+1]*a)*(1-b)+(f[j+1,i]*(1-a)+f[j+1,i+1]*a)*b
@nb.njit(fastmath=True,cache=True)
def local(px,py,pz,o,B,L,kap,fold,wav,ph):
    dx=px-o[0];dy=py-o[1];dz=pz-o[2]; x=dx*B[0,0]+dy*B[0,1]+dz*B[0,2]; y=dx*B[1,0]+dy*B[1,1]+dz*B[1,2]; z=dx*B[2,0]+dy*B[2,1]+dz*B[2,2]
    if abs(kap)>1e-4:
        R=1/abs(kap); sg=1. if kap>0 else -1.; zz=z*sg; a=math.atan2(x,R-zz); s=a*R; h=(R-math.sqrt(x*x+(R-zz)**2))*sg
    else: s=x;h=z
    w=.22; q=math.sqrt(y*y+w*w); t=math.tan(fold); h=h-t*(q-w); yy=y*math.sqrt(1+t*t*(y*y/(q*q)))
    sm=min(1.,max(0.,(abs(yy)/L-.12)/.40)); sm=sm*sm*(3-2*sm); h=h-wav*sm*(math.sin(s/L*5.1+ph+(1.7 if y>0 else 0.))+.45*math.sin(s/L*10.3+2.1*ph+yy/L*4.))
    return s,yy,h
@nb.njit(fastmath=True,cache=True)
def leafF(f,s,y,h,L,T):
    p=samp(f,s/L,y/L); 
    if p>0:
        g=1-(1-min(p,1.))**2.0
    else: g=2.0*p
    r=s/L; g=g*(1+.20*math.exp(-(y/L/.10)**2)*(1-min(1.,max(0.,r)))+.07*math.sin(6.*r+3.*y/L)); return h*h-T*T*g
@nb.njit(fastmath=True,cache=True)
def smin(a,b,k):
    h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*h*k*(1/6.)
@nb.njit(parallel=True,fastmath=True,cache=True)
def grid(x0,y0,z0,hh,nx,ny,nz,F,O,B,Ls,Ts,kap,fold,wav,ph,stem,node):
    out=np.empty((nx,ny,nz),np.float32); m=O.shape[0]
    for i in nb.prange(nx):
        px=x0+i*hh
        for j in range(ny):
            py=y0+j*hh
            for k in range(nz):
                pz=z0+k*hh; d=1e9
                # stem
                b2=1e9
                for q in range(stem.shape[0]-1):
                    ax,ay,az,ar=stem[q]; bx,by,bz,br=stem[q+1]; ex=bx-ax;ey=by-ay;ez=bz-az; L2=ex*ex+ey*ey+ez*ez+1e-12; t=((px-ax)*ex+(py-ay)*ey+(pz-az)*ez)/L2; t=min(1.,max(0.,t)); dd=math.sqrt((px-ax-ex*t)**2+(py-ay-ey*t)**2+(pz-az-ez*t)**2)-(ar+(br-ar)*t)
                    if dd<b2: b2=dd
                d=b2
                dn=math.sqrt((px-node[0])**2+(py-node[1])**2+(pz-node[2])**2)-node[3]; d=smin(d,dn,.30)
                lf=1e9
                for q in range(m):
                    dx=px-O[q,0];dy=py-O[q,1];dz=pz-O[q,2]
                    if dx*dx+dy*dy+dz*dz>(1.35*Ls[q])**2: 
                        v=math.sqrt(dx*dx+dy*dy+dz*dz)-1.1*Ls[q]
                    else:
                        s,y,h=local(px,py,pz,O[q],B[q],Ls[q],kap[q],fold[q],wav[q],ph[q]); f0=leafF(F[q],s,y,h,Ls[q],Ts[q]); e=.02
                        gs=(leafF(F[q],s+e,y,h,Ls[q],Ts[q])-leafF(F[q],s-e,y,h,Ls[q],Ts[q]))/(2*e); gy=(leafF(F[q],s,y+e,h,Ls[q],Ts[q])-leafF(F[q],s,y-e,h,Ls[q],Ts[q]))/(2*e); g=math.sqrt(gs*gs+gy*gy+4*h*h)+.02*Ts[q]; v=f0/g
                        if v>.8: v=.8
                    lf=smin(lf,v,.05)
                out[i,j,k]=smin(d,lf,.26)
    return out
@nb.njit(parallel=True,cache=True)
def attrs(V,F,O,B,Ls,Ts,kap,fold,wav,ph):
    n=V.shape[0]; A=np.zeros((n,4),np.float32)
    for i in nb.prange(n):
        best=1e9
        for q in range(O.shape[0]):
            s,y,h=local(V[i,0],V[i,1],V[i,2],O[q],B[q],Ls[q],kap[q],fold[q],wav[q],ph[q])
            if s<-.05*Ls[q]: continue
            f=abs(leafF(F[q],s,y,h,Ls[q],Ts[q]))
            if f<best: best=f; A[i,0]=q+1; A[i,1]=s/Ls[q]; A[i,2]=y/Ls[q]; A[i,3]=h/Ts[q]
        if best>.02: A[i,0]=0
    return A
_F=None
def fields():
    global _F
    if _F is None:
        import os; c='/tmp/leaf_fields.npy'
        _F=np.load(c) if os.path.exists(c) else np.stack([field(s) for s in(11,23,5,42)]); np.save(c,_F)
    return _F
def norm(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def bez(P,n=48):
    t=np.linspace(0,1,n)[:,None]; P=np.asarray(P,float); return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
def build(root,ctrl,N,up,twist=0.,g=1.,hh=.035,size=3.5,T=.34,seed=3,m=4):
    """root..ctrl: 4 bezier points of the stem, N: rosette normal, g: how open it is (0 bud, 1 open)"""
    r=np.random.default_rng(seed); st=bez(ctrl); n=len(st); rad=np.interp(np.linspace(0,1,n),[0,.12,.5,.93,1],[.27,.215,.19,.18,.20])*(0.55+.45*min(1,g*1.6)); stem=np.hstack([st,rad[:,None]]).astype(np.float64); c=st[-1]; N=norm(N); X=norm(np.cross(up,N)); Y=np.cross(N,X)
    O=[];B=[];Ls=[];Ts=[];K=[];FO=[];W=[];PH=[]; e=lambda a:max(0,min(1,a)); s3=lambda t:t*t*(3-2*t)
    for i in range(m):
        gi=s3(e((g-.06*i)/.80)); a=twist+math.pi/4+i*2*math.pi/m+r.uniform(-.09,.09); d=math.cos(a)*X+math.sin(a)*Y; el=(1-gi)*1.36+gi*(.17+r.uniform(-.07,.10)); xa=norm(math.cos(el)*d+math.sin(el)*N); za=norm(-math.sin(el)*d+math.cos(el)*N); ya=np.cross(za,xa); ro=r.uniform(-.09,.09)*gi; ya,za=math.cos(ro)*ya+math.sin(ro)*za,-math.sin(ro)*ya+math.cos(ro)*za
        L=size*(.20+.80*gi)*(1+[.03,-.045,.0,-.02][i]); O.append(c+xa*.10); B.append(np.stack([xa,ya,za])); Ls.append(L); Ts.append(T*(.45+.55*gi)*(1+r.uniform(-.05,.05))); K.append((-.055-.04*r.random())*gi+(1-gi)*.10); FO.append((1-gi)*1.0+gi*(.16+r.uniform(-.04,.05))); W.append(.045*gi); PH.append(r.uniform(0,6))
    O=np.array(O);B=np.array(B);Ls=np.array(Ls);Ts=np.array(Ts);K=np.array(K);FO=np.array(FO);W=np.array(W);PH=np.array(PH); node=np.array([*c,.27*(.6+.4*g)])
    ext=[st.min(0)-.4,st.max(0)+.4]; 
    for i in range(m):
        for s in(0,.35,.7,1.02):
            for y in(-.58,0,.58): p=O[i]+B[i,0]*s*Ls[i]+B[i,1]*y*Ls[i]; ext[0]=np.minimum(ext[0],p-.55); ext[1]=np.maximum(ext[1],p+.55)
    lo,hi=ext; dim=np.ceil((hi-lo)/hh).astype(int)+1; G=grid(lo[0],lo[1],lo[2],hh,*[int(x) for x in dim],fields()[:m],O,B,Ls,Ts,K,FO,W,PH,stem,node)
    V,Fc,_,_=measure.marching_cubes(G,0.0); C=nd.spline_filter(G.astype(np.float32),order=3,output=np.float32)
    ev=lambda P:nd.map_coordinates(C,P.T,order=3,prefilter=False)
    def gr(P,q=.5): return np.stack([ev(P+q*np.eye(3)[k])-ev(P-q*np.eye(3)[k]) for k in range(3)],1)/(2*q)
    for _ in range(3): d=ev(V); g_=gr(V); V=V-(d/np.maximum((g_**2).sum(1),1e-6))[:,None]*g_
    nr=gr(V); nr/=np.linalg.norm(nr,axis=1,keepdims=True); P=lo+V*hh; A=attrs(P.astype(np.float64),fields()[:m],O,B,Ls,Ts,K,FO,W,PH); 
    return dict(v=P.astype(np.float32),f=Fc.astype(np.int32),n=nr.astype(np.float32),a=A,O=O,B=B,L=Ls,T=Ts,node=node,stem=stem)
if __name__=='__main__':
    t=time.time(); m=build(None,[(0,0,-1.2),(.3,.1,2.0),(-.5,.0,4.4),(.2,-.5,6.6)],N=(.10,-.86,.50),up=(0,0,1),twist=.12,g=1.0); print('verts',len(m['v']),'faces',len(m['f']),round(time.time()-t,1),'s'); np.savez_compressed('/tmp/clover1.npz',**m); print(m['v'].min(0),m['v'].max(0))
