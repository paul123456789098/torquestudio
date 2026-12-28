"""race-track asphalt: angular aggregate pressed into bitumen, tops worn flat by tyres"""
import numpy as np,time,sys
import numba as nb
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image
N=int(sys.argv[1]) if len(sys.argv)>1 else 2048; L=500.; out=sys.argv[2] if len(sys.argv)>2 else 'asphalt'
rng=np.random.default_rng(11); t0=time.time(); px=L/N
def noise(res,seed):
    q=np.random.default_rng(seed).normal(size=(res,res)).astype(np.float32); q=np.pad(q,3,mode='wrap'); f=N/res; z=zoom(q,f,order=3,grid_mode=True,mode='nearest'); a=int(round(3*f)); z=z[a:a+N,a:a+N]; return z/z.std()
@nb.njit(fastmath=True,cache=True)
def splat(H,I,cx,cy,r,z,K,ang,rad,slo,tx,ty,wx,wy,px):
    N=H.shape[0]
    for s in range(len(cx)):
        w=int(r[s]*1.9/px)+2; ix=int(cx[s]/px); iy=int(cy[s]/px)
        ca=np.empty(K); sa=np.empty(K)
        for k in range(K): ca[k]=np.cos(ang[s,k]); sa[k]=np.sin(ang[s,k])
        for j in range(iy-w,iy+w+1):
            for i in range(ix-w,ix+w+1):
                jj=j%N; ii=i%N
                dx=(i+.5)*px-cx[s]+wx[jj,ii]*(.10+.05*r[s]); dy=(j+.5)*px-cy[s]+wy[jj,ii]*(.10+.05*r[s])
                h=1e9
                for k in range(K):
                    v=(rad[s,k]-(dx*ca[k]+dy*sa[k]))*slo[s,k]
                    if v<h: h=v
                t=z[s]+dx*tx[s]+dy*ty[s]
                h=h+z[s]-1.5
                # soft shoulder towards the worn top
                k0=.35; u=min(max(.5+.5*(t-h)/k0,0.),1.); h=t*(1-u)+h*u-k0*u*(1-u)
                if h>H[jj,ii]: H[jj,ii]=h; I[jj,ii]=s
def stones(r):
    n=len(r); K=7
    return dict(cx=rng.random(n)*L,cy=rng.random(n)*L,r=r,K=K,ang=np.sort(rng.random((n,K))*.55+np.arange(K)[None])/K*2*np.pi+rng.random((n,1))*6.28,rad=r[:,None]*rng.uniform(.62,1.12,(n,K)),slo=rng.uniform(1.6,4.5,(n,K)),tx=rng.normal(0,.035,n),ty=rng.normal(0,.035,n))
wx,wy=noise(N//5,1)*.9+noise(N//16,3)*.8,noise(N//5,2)*.9+noise(N//16,4)*.8
big=np.sort(np.clip(rng.gamma(9,.42,2600),2.2,6.2)); mid=np.clip(rng.gamma(6,.30,9000),1.0,2.6); fin=np.clip(rng.gamma(5,.13,60000),.32,1.1)
R=np.r_[big,mid,fin]; Z=np.r_[rng.normal(1.05,.32,len(big)),rng.normal(.72,.34,len(mid)),rng.normal(.30,.30,len(fin))]; Z=np.minimum(Z,1.42+.05*rng.normal(size=len(Z)))
# loosen overlaps between the big ones
from scipy.spatial import cKDTree
P=rng.random((len(big),2))*L
for it in range(60):
    tr=cKDTree(P,boxsize=L); d,j=tr.query(P,k=7); D=P[:,None]-P[j[:,1:]]; D-=L*np.round(D/L); l=d[:,1:,None]+1e-6; P=(P+(np.clip((big[:,None]+big[j[:,1:]])[...,None]*.98-l,0,None)*D/l*.3).sum(1))%L
S=stones(R); S['cx'][:len(big)]=P[:,0]; S['cy'][:len(big)]=P[:,1]
H=np.full((N,N),-9.,np.float64); I=np.zeros((N,N),np.int32)
splat(H,I,S['cx'],S['cy'],R,Z,S['K'],S['ang'],S['rad'],S['slo'],S['tx'],S['ty'],wx.astype(np.float64),wy.astype(np.float64),px); print('splat',round(time.time()-t0,1),flush=True)
f1,f2,f3=noise(N//2,5),noise(N//4,6),noise(N//12,7); macro=noise(5,8)
B=.18+.10*f3+.03*f2+.02*f1+.06*macro                                   # bitumen level
k=np.clip((H-B)/.22+.5,0,1); k=k*k*(3-2*k)
n=len(R); g=rng.normal(size=(n,3)); base=np.clip(rng.lognormal(-2.35,.40,n),.035,.40); base[rng.random(n)<.05]*=2.0
tone=np.stack([base*(1+.07*g[:,0]+.05*g[:,1]),base*(1+.03*g[:,0]),base*(1-.06*g[:,0]-.03*g[:,1])],1); skin=rng.random(n)<.30; tone[skin]=tone[skin]*.22+.010
C=tone[I]*k[...,None]*(1+.13*f2+.10*f1)[...,None]+np.array([.0165,.0160,.0158])*(1-k[...,None])*(1+.35*f2[...,None]); C=np.clip(C,.004,.7)
ro=np.clip(rng.normal(.60,.07,n),.42,.8); ro[skin]=.5; RO=np.clip(ro[I]*k+(.52+.05*f3)*(1-k)+.035*f2+.02*f1,.25,.95)
h=np.maximum(H,B)*k+B*(1-k)+f1*.014+f2*.022
gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px); s=.85
nz=1/np.sqrt(1+(gx*gx+gy*gy)*s*s); nrm=np.stack([-gx*nz*s,gy*nz*s,nz],-1)
w=lambda f,s: gaussian_filter(f,s/px,mode='wrap'); ao=np.clip(1-.55*np.clip(w(h,2.4)-h,0,2)-.35*np.clip(w(h,.8)-h,0,2),.10,1)
lo,hi=-.2,1.6; Hn=np.clip((h-lo)/(hi-lo),0,1); print('h',np.percentile(h,[1,5,50,95,99]),'albedo',C.mean())
srgb=lambda x: np.where(x<.0031308,12.92*x,1.055*np.clip(x,0,1)**(1/2.4)-.055)
sv=lambda a,n: Image.fromarray((a*255+.5).clip(0,255).astype(np.uint8)).save(f'{out}_{n}.png')
sv(srgb(C),'c'); sv(nrm*.5+.5,'n'); sv(np.stack([ao,RO,Hn],-1),'orh'); print('done',round(time.time()-t0,1))
