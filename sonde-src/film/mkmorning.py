# everything soft for the flat-lay, computed here once: dense linen, a sheet of paper that has been folded, resting heights
import numpy as np, cv2, sys, scipy.ndimage as nd
import mkfolds
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; ox,oy=[float(v) for v in (sys.argv[2].split(',') if len(sys.argv)>2 else (0,0))]; KF=float(sys.argv[3]) if len(sys.argv)>3 else 1.7; KC=float(sys.argv[4]) if len(sys.argv)>4 else .36
N0=1600; F=cv2.resize(mkfolds.make(seed,N=1080),(N0,N0),interpolation=cv2.INTER_CUBIC)*KF; C=cv2.imread('tex/crumple.png',-1).astype(np.float32)/65535-.5; C=cv2.resize(C,(N0,N0),interpolation=cv2.INTER_AREA)*.044*KC; T=(F+C)[::-1]*1000   # row 0 = bottom
R=370; n=int(2*R/1000*N0); x0=int((500-R+ox)/1000*N0); y0=int((500-R+oy)/1000*N0); Zs=T[y0:y0+n,x0:x0+n]; Zs=Zs-np.percentile(Zs,2); g=np.linspace(-R,R,n,dtype=np.float32); P=np.stack([np.tile(g,(n,1)),np.tile(g[:,None],(1,n)),Zs],-1).astype(np.float32); print('sheet',P.shape,Zs.min(),Zs.max())
# height field in 1 mm cells, the highest cloth wins
S=760; H=np.full((S,S),-50,np.float32); a=(P[...,0]+S/2).astype(int).clip(0,S-1); c=(P[...,1]+S/2).astype(int).clip(0,S-1); np.maximum.at(H,(c,a),P[...,2]); H=nd.maximum_filter(H,3)
def rest(cx,cy,r): q=H[int(cy+S/2-r):int(cy+S/2+r)+1,int(cx+S/2-r):int(cx+S/2+r)+1]; return float(np.percentile(q,97))
def paper(cx,cy,w,h,ang,seed):
    n,mm_=93,131; u=np.linspace(-.5,.5,n)*w; v=np.linspace(-.5,.5,mm_)*h; U,V=np.meshgrid(u,v); r=np.random.default_rng(seed); t=np.radians(ang); X=cx+U*np.cos(t)-V*np.sin(t); Y=cy+U*np.sin(t)+V*np.cos(t)
    env=nd.gaussian_filter(nd.maximum_filter(H,31),16); Z=cv2.remap(env,(X+S/2).astype(np.float32),(Y+S/2).astype(np.float32),cv2.INTER_LINEAR); flat=np.poly1d([0]); 
    A=np.stack([X.ravel(),Y.ravel(),np.ones(X.size)],1); co=np.linalg.lstsq(A,Z.ravel(),rcond=None)[0]; pl=(A@co).reshape(Z.shape); Z=pl+(Z-pl)*.55; hs=cv2.remap(H,(X+S/2).astype(np.float32),(Y+S/2).astype(np.float32),cv2.INTER_LINEAR); Z+=max(0,float(np.percentile(hs-Z,99.3)))+.3
    # one old fold across the middle, corners that lift
    Z+=-np.abs(V/h)*7+3.5+3.2*np.exp(-(V/7)**2)*.6; Z+=15*np.clip((U/w+.5)*1.0-.72+(-V/h+.5)*0,0,1)**2*np.clip(-V/h*2,0,1)**2*30*.35; Z+=9*np.clip(-(U/w)*2-.55,0,1)**2*np.clip(V/h*2-.3,0,1)*3.
    Z=np.maximum(Z,hs+.25); return np.stack([X,Y,Z],-1).astype(np.float32)
pa=paper(122,96,230,325,-3.2,4)
def press(cx,cy,w,h,ang,z,soft):
    """cloth gives way under a thing that lies on it"""
    global Zs
    t=np.radians(ang); X=P[...,0]-cx; Y=P[...,1]-cy; a=np.abs(X*np.cos(t)+Y*np.sin(t))-w/2; b=np.abs(-X*np.sin(t)+Y*np.cos(t))-h/2; d=np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0); k=np.clip(1-d/soft,0,1); k=k*k*(3-2*k); T_=np.minimum(Zs,z-.6)+(Zs-nd.gaussian_filter(Zs,14))*.12; Zs=np.where(d<=0,np.minimum(T_,z-.5),np.where(k>0,Zs*(1-k)+np.minimum(T_,z+9*(1-k))*k,Zs))
k=dict(mug=rest(-205,-172,40),phone=rest(176,-205,45),glasses=rest(-60,-205,40),pen=rest(-22,-60,30)); k={a:b_*.72+H[S//2].mean()*0 for a,b_ in k.items()}; k['pen']=rest(-22,-60,18); press(-205,-172,76,76,0,k['mug'],80); press(176,-205,82,163,9,k['phone'],110); press(-62,-262,160,170,24,k['glasses'],95)
print('rest',{a:round(b_,1) for a,b_ in k.items()},'paper',pa[...,2].min(),pa[...,2].max())
np.savez_compressed('sim/morning.npz',sheetz=Zs.astype(np.float32),R=np.float32(R),paper=pa,rest=np.array([k['mug'],k['phone'],k['glasses'],k['pen']],np.float32)); import os; print(os.path.getsize('sim/morning.npz')//1024,'KB')
