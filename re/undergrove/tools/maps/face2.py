# a fresh cut through a chicory taproot, 42 mm square, disc of 20 mm radius: wood in the middle, bast around it, milk beading out of the rings
import numpy as np, cv2, os, time
from scipy import fft as F
T0=time.time(); log=lambda *a:print('[%.1f]'%(time.time()-T0),*a,flush=True)
n=int(os.environ.get('N','2048')); P=42.; px=P/n; y,x=np.meshgrid((np.arange(n,dtype=np.float32)+.5)*px-P/2,(np.arange(n,dtype=np.float32)+.5)*px-P/2,indexing='ij'); sm=lambda a,b,q:(lambda t:t*t*(3-2*t))(np.clip((q-a)/(b-a),0,1))
fy=F.fftfreq(n,px)[:,None].astype(np.float32); fx=F.rfftfreq(n,px)[None,:].astype(np.float32)
def noise(lx,ly,seed,slope=1.6):
    r=np.random.default_rng(seed); w=r.standard_normal((n,n),dtype=np.float32); q=np.sqrt((fx*lx)**2+(fy*ly)**2); a=F.irfft2(F.rfft2(w,workers=2)/(1+q**2)**(slope*.75),s=(n,n),workers=2).astype(np.float32); a-=a.mean(); return a/a.std()
blur=lambda a,s:F.irfft2(F.rfft2(a,workers=2)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),s=(n,n),workers=2).astype(np.float32)
# image rows go down; the map's own y goes up, as before
Y=-y; X=x-.5; Yc=Y+.35; R=np.hypot(X,Yc); th=np.arctan2(Yc,X); wob=(.42*noise(9,9,1,2.0)+.10*noise(2.6,2.6,2,1.8))*(1-.86*sm(.74,.93,R/20)); q=(R+wob)/20.
TW=.034*noise(9,9,3,2.2)*np.clip(R/6,0,1)+.0022*noise(1.8,1.8,4,1.6)*np.clip(R/4,0,1)
NT,NR=8192,1024
def polar(cyc,lr,seed,slope=1.0):
    """fibres: cyc = turns per circle, lr = mm along the radius"""
    r=np.random.default_rng(seed); w=r.standard_normal((NR,NT),dtype=np.float32); ft=F.rfftfreq(NT,1/NT)[None,:]/cyc; fr=(F.fftfreq(NR,22./NR)[:,None]*lr); a=F.irfft2(F.rfft2(w,workers=2)*(1-np.exp(-(ft*1.6)**2))/(1+ft**4+fr**2)**slope,s=(NR,NT),workers=2).astype(np.float32); a/=a.std(); mx=((th+TW)/(2*np.pi)%1*NT).astype(np.float32); my=(np.clip(R+wob*.6,0,21.9)/22*NR).astype(np.float32); return cv2.remap(a,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def bands(lr,sp,seed,k=1.0):
    """same thread width everywhere: pick the octave that fits the radius"""
    o=[24,48,96,192,384,768,1536]; out=np.zeros((n,n),np.float32); f=np.log2(np.maximum(2*np.pi*R/sp,24)/24); 
    for i,c in enumerate(o):
        w=np.clip(1-np.abs(f-i),0,1)
        if w.max()>0: out+=np.sqrt(w)*polar(c*k,lr,seed+i)
    return out
cf=sm(.5,2.6,R); f1=bands(9,.95,100)*cf; f2=bands(5,.34,120)*cf; f3=bands(2.6,.13,140)*cf; log('fibres')
xy=sm(.522,.500,q); core=sm(.085,.02,q); cork=sm(.978,.990,q); ph=(1-xy)*(1-cork)
ves=sm(.55,.95,bands(2.5,.55,160))*xy*sm(.04,.10,q)              # open vessels in the wood
iso=noise(.16,.16,10,.9); cell=noise(.07,.07,11,.7); soft=noise(3.2,3.2,12,1.7); patch=noise(9,9,13,2.)
ringp=(q*20+.10*f1+.12*noise(3,3,14))/1.45; rg=.5+.5*np.sin(ringp*2*np.pi); rg=rg**2.2*ph*sm(.56,.64,q)
cam=np.exp(-((q-.512)/.0085)**2)
mix=lambda a,b,t:a+(np.asarray(b,np.float32)-a)*t[...,None]
C=np.empty((n,n,3),np.float32); C[:]=(.735,.665,.505)
C=mix(C,(.715,.615,.420),xy*.75); C*=(1+(.050*f1*(.4+.9*xy)+.028*f2))[...,None]
C=mix(C,(.60,.475,.270),xy*sm(.3,1.9,f1)*.40); C=mix(C,(.83,.775,.635),xy*sm(.5,1.9,-f1)*.42); C=mix(C,(.60,.505,.330),ph*sm(.3,1.9,f1)*.34); C=mix(C,(.80,.755,.63),rg*.40*sm(-.9,.9,f2)); C=mix(C,(.54,.43,.24),cam*.62); C=mix(C,(.56,.45,.27),core*.5); C=mix(C,(.52,.40,.215),ves*.34)
ox=sm(.80,.965,q)*.36+.10*sm(-.2,1.4,patch); C=mix(C,(.60,.455,.265),ox); C=mix(C,(.42,.27,.135),sm(.955,.980,q)*.50); C=mix(C,(.20,.115,.055),cork)
# relief: threads, the pull of the knife, vessels, a faint dish
kn=lambda L,w,s,a:(lambda c,d:cv2.warpAffine(noise(L,w,s,1.0),cv2.getRotationMatrix2D((n/2,n/2),a,1),(n,n),borderMode=cv2.BORDER_WRAP))(0,0)
knife=kn(26,.26,50,13)*.0050*sm(-.6,1.2,noise(14,14,52))+kn(20,.09,51,17)*.0028; tear=sm(1.75,2.3,bands(1.6,.24,180))*ph
H=.0105*f1*(.30+.70*xy)+.0020*f2+knife-.014*ves-.012*tear-.040*cam+.016*rg-.03*core+.030*soft*.5-.55*sm(.985,1.03,q); C*=(1-.16*tear-.06*np.clip(ves-.5,0,1))[...,None]
log('relief'); H0=H.copy()
# milk: beads along the cambium and the rings, each a smooth cap
rng=np.random.default_rng(6); den=np.clip((np.exp(-((q-.525)/.020)**2)*1.0+np.exp(-((q-.655)/.012)**2)*.50+np.exp(-((q-.745)/.012)**2)*.42+np.exp(-((q-.835)/.012)**2)*.30+np.exp(-((q-.915)/.010)**2)*.16+.020)*sm(-1.0,1.1,polar(7,6,200)),0,1)
M=np.zeros((n,n),np.float32); B=np.zeros((n,n),np.float32)
for rad,k in[(.045,26000),(.075,9000),(.12,3300),(.19,1100),(.28,420),(.42,130),(.60,26)]:
    ii=rng.integers(3,n-3,(k,2)); keep=rng.random(k)<den[ii[:,0],ii[:,1]]*(q[ii[:,0],ii[:,1]]<.95); ii=ii[keep]; Rr=rad/px; K=int(np.ceil(Rr*1.4))+1
    for a,b in ii:
        if a<K+1 or b<K+1 or a>n-K-2 or b>n-K-2: continue
        s=rng.uniform(.75,1.3); e=rng.uniform(.90,1.10); an=rng.uniform(0,3.14); yy,xx=np.mgrid[-K:K+1,-K:K+1].astype(np.float32)*px/(rad*s); u=xx*np.cos(an)+yy*np.sin(an); v=-xx*np.sin(an)+yy*np.cos(an); d=np.sqrt((u*e)**2+(v/e)**2); cap=np.clip(1-d*d,0,1)**.62; w=slice(a-K,a+K+1),slice(b-K,b+K+1); m=np.clip((1-d)*rad*s/px+.5,0,1); H[w]=np.maximum(H[w],np.where(m>0,blur_base:=float(H0[a,b])+cap*rad*s*.56,H[w])) if rad>.06 else H[w]+cap*rad*s*.5; M[w]=np.maximum(M[w],m)
log('beads',M.mean()); wet=np.clip(blur(M,.35)*1.6,0,1); C=mix(C,(.60,.52,.36),wet*(1-M)*.30); C=mix(C,(.885,.865,.795),M*.93)
dx=np.gradient(H,px,axis=1); dy=np.gradient(H,px,axis=0); l=np.sqrt(1+dx**2+dy**2); N=np.stack([-dx/l,dy/l],-1); ao=np.ones((n,n),np.float32)
for s,a in((.06,3.0),(.18,2.0),(.5,1.0)): ao/=1+np.clip(blur(H,s)-H,0,None)*a/s
ao=np.where(q>1.02,1,ao); srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055); o='/home/claude/work/tex/'; C=np.clip(C,.01,.95)
A=(srgb(C)*255+.5).clip(0,255).astype(np.uint8); Nn=(np.concatenate([N*.5+.5,np.sqrt(ao)[...,None]],-1)*255+.5).clip(0,255).astype(np.uint8); cv2.imwrite(o+'face_a.png',A[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(o+'face_n.png',Nn[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
nz=np.sqrt(np.clip(1-(N**2).sum(-1),0,1)); nl=np.clip(-.50*N[...,0]+.55*N[...,1]+.66*nz,0,1); hv=np.array([-.50,.55,1.66]); hv/=np.linalg.norm(hv); sp=np.clip(N[...,0]*hv[0]+N[...,1]*hv[1]+nz*hv[2],0,1)**160; v=C*(nl[...,None]*np.array([1.7,1.5,1.2])+ao[...,None]*np.array([.30,.31,.34]))+sp[...,None]*.5; v=v/(v+.75)*1.75; pv=(srgb(np.clip(v,0,1))*255).astype(np.uint8)[...,::-1]; cv2.imwrite(o+'face_prev.jpg',np.concatenate([cv2.resize(pv,(900,900),interpolation=cv2.INTER_AREA),pv[int(.36*n):int(.36*n)+900,int(.42*n):int(.42*n)+900]],1),[cv2.IMWRITE_JPEG_QUALITY,92]); log('done')
