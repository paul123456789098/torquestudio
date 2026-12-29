# EXR frames -> graded film, motion between frames, stills, light passes. everything the page needs, in /home/claude/work/film/pk
import os,sys,json,struct,subprocess,io,math,glob
import numpy as np, cv2
from PIL import Image
import pillow_avif
from comp import *
O=os.environ.get('OUTD','/home/claude/work/mac/out/re_undergrove/film/'); PK='/home/claude/work/film/pk/'; os.makedirs(PK,exist_ok=True)
S0=(lambda e,a:np.array([math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)]))(math.radians(15.5),math.radians(-3.2))
SR=(lambda e,a:np.array([math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)]))(math.radians(11.),math.radians(-46.))
LOOK=dict(t1=dict(ev=-.42,con=1.32,sat=1.06,shad=(.95,.995,1.07),high=(1.06,.98,.84),lift=.008),cave=dict(ev=.35,con=1.22,sat=1.05,shad=(.94,1.,1.07),high=(1.04,.99,.90),lift=.006),under=dict(ev=.90,con=1.25,sat=1.05,shad=(.94,1.,1.05),high=(1.02,1.,.93),lift=.006),cellar=dict(ev=-.55,con=1.30,sat=1.06,shad=(.97,.99,1.03),high=(1.04,.985,.88),lift=.008),row=dict(ev=-.05,con=1.26,sat=1.10,shad=(.96,.99,1.05),high=(1.05,.985,.86),lift=.008),tray=dict(ev=.10,con=1.20,sat=1.08,shad=(.96,1.,1.05),high=(1.03,.99,.92),lift=.010),dusk=dict(ev=.35,con=1.18,sat=1.02,shad=(.93,.99,1.10),high=(1.04,.98,.92),lift=.008))
GLASS=dict(t1=dict(bloom=.05,vig=0.),cave=dict(bloom=.05,vig=0.),under=dict(bloom=.07,vig=0.),cellar=dict(bloom=.045,vig=0.),row=dict(bloom=.05,vig=0.),tray=dict(bloom=.035,vig=0.),dusk=dict(bloom=.05,vig=0.))
# the corners fall off on the way to the screen, not in the frames: frames slide over each other
VIG={"t1": 0.46, "cave": 0.3, "under": 0.42, "cellar": 0.38, "row": 0.4, "tray": 0.34, "dusk": 0.4}
def cams(shot): return json.load(open(O+f'cam_{shot}.json')) if os.path.exists(O+f'cam_{shot}.json') else None
PLAN=json.load(open('/home/claude/work/film/plan.json'))
def camtable(s):
    """the camera at every moment of a shot: whole marks and whatever lies between them"""
    C={float(i):c for i,c in enumerate(cams(s) or [])}; q=cams(s+'@') if s in PLAN else None
    if q: C.update(dict(zip(PLAN[s],q)))
    return C or None
def reel(s,N,pre=''):
    """what there is of a shot, in order: moment, file, camera, the two moments its traced vectors point to"""
    P=PLAN.get(s,[]); C=camtable(s); o=[]
    for t in sorted(set(P)|{float(i) for i in range(N)}):
        a=f'{O}{pre}{s}@{t:07.3f}.exr'; b=f'{O}{pre}{s}_{int(t):03d}.exr'
        if t in P and os.path.exists(a): i=P.index(t); o.append((t,a,C[t],(P[i-1] if i else None,P[i+1] if i+1<len(P) else None)))
        elif t%1==0 and os.path.exists(b): o.append((t,b,C[t],(t-1,t+1)))
    return o
def beam(z,k,A=(40.,300.,-70.),B_=(13.,0.,0.),gain=.058,seed=0.):
    """daylight hanging in the damp air on its way from the hole to the water"""
    h,w=z.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); p,r,u,f=(np.array(k[n],np.float32) for n in'pruf'); d=f+r*(((X+.5)/w-.5)*36/42)[...,None]+u*((.5-(Y+.5)/h)*20.25/42)[...,None]; L=np.linalg.norm(d,axis=-1); a=np.array(A,np.float32); ax=np.array(B_,np.float32)-a; ax/=np.linalg.norm(ax); w0=p-a; dd=d/L[...,None]; b=dd@ax; dw=dd@w0; ew=float(ax@w0); den=np.maximum(1-b*b,1e-3); s=(b*ew-dw)/den; t=(ew-b*dw)/den; P=p+dd*s[...,None]; Q=a+ax*t[...,None]; q=np.linalg.norm(P-Q,axis=-1); y=Q[...,1]; R=13+np.clip(96-y,0,120)*.20; zz=s/L; n=.80+.35*np.sin(q*.05+y*.021+1.3)*np.sin(y*.033+X/w*5.); m=np.exp(-(q/R)**2)*np.clip((y+2)/26,0,1)*np.clip((118-y)/40,0,1)*np.clip((z-zz)/18+.5,0,1)*(s>0)*n; return cv2.GaussianBlur((gain*m).astype(np.float32),(0,0),2.2*w/1920)[...,None]*np.array([1.,.93,.80],np.float32)
def sunshafts(x,y,seed=3):
    ang=math.radians(17); u=(x-.62)*1.7778*math.cos(ang)+(y+.35)*math.sin(ang); v=-(x-.62)*1.7778*math.sin(ang)+(y+.35)*math.cos(ang); t=u/np.maximum(v,.05); r=np.random.default_rng(seed); s=0
    for k in range(9): f=r.uniform(6,34); s=s+r.uniform(.4,1)*np.sin(t*f+r.uniform(0,6.28))
    return np.clip(.5+.125*s,0,1)**1.6*np.exp(-(t/.62)**2)*np.exp(-np.maximum(v-.3,0)/.62)
def guided(m,g,r,eps=.0006):
    """a noisy matte takes the edges of the picture itself"""
    b=lambda a:cv2.boxFilter(a,-1,(2*r+1,2*r+1),borderType=cv2.BORDER_REPLICATE); g=g.astype(np.float32); m=m.astype(np.float32); mg,mm=b(g),b(m); a=(b(g*m)-mg*mm)/(b(g*g)-mg*mg+eps); c=mm-a*mg; return np.clip(b(a)*g+b(c),0,1)
def smooth_matte(m,c):
    """a matte made from distance is grainy where the picture is soft, since each point there met another thing. it is evened out under the guidance of the picture"""
    w=m.shape[1]; m=cv2.medianBlur(m.astype(np.float32),5); m=guided(m,film(c)[...,1],max(3,int(10*w/1920))); return np.clip(cv2.GaussianBlur(m,(0,0),1.6*w/1920),0,1)
def crumbs(n=90):
    """earth that hung in the air by the can when the first take was shot"""
    q=np.random.default_rng(4); sd=q.choice([-1,1],n); P=np.stack([sd*q.uniform(14,31,n),q.uniform(24,142,n),q.uniform(6,34,n)],1); [q.uniform(-2,16,n),q.uniform(-4,16,n),q.uniform(2,26,n)]; return P,np.minimum(.16*(1-q.random(n)*.97)**(-1/1.9),2.1)
def retouch(c,z,k):
    """those of them that stand against the open air are painted out from their own rim inwards"""
    from scipy.ndimage import distance_transform_edt as edt
    P,S=crumbs(); h,w=z.shape; p,r,u,f=(np.array(k[n]) for n in'pruf'); D=P-p; zz=D@f; x=((D@r)/zz*42/36+.5)*w-.5; y=(.5-(D@u)/zz*42/20.25)*h-.5; R=S*42/36*w/zz; k=w/1920; c=c.copy(); z=z.copy()
    for i in range(len(P)):
        a,b,q=int(round(x[i])),int(round(y[i])),R[i]*1.25+1.6*k; e=int(q*3+9*k)
        if a<e or b<e or a>=w-e or b>=h-e: continue
        s=np.s_[b-e:b+e+1,a-e:a+e+1]; g=z[s]; C=c[s]; Y,X=np.mgrid[-e:e+1,-e:e+1]; ro=np.hypot(X-(x[i]-a),Y-(y[i]-b)); own=(ro<q)&(np.abs(g-zz[i])<S[i]*1.5+1.5)
        if not own.any() or (g[(ro>q)&(ro<q*2.+2*k)]>zz[i]+45).mean()<.10: continue
        t=cv2.dilate(own.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)),iterations=max(1,int(round(1.7*k)))); L=np.log2(np.maximum(C,1e-5)).astype(np.float32)
        n=edt(t>0,return_distances=False,return_indices=True); g[:]=g[n[0],n[1]]; o=L[n[0],n[1]]; far=(g>zz[i]+45).astype(np.float32); M=t[...,None]>0
        for m in(1.1,1.8,2.6,1.4):
            v=np.zeros_like(o)
            for K in(far,1-far): v+=K[...,None]*cv2.GaussianBlur(o*K[...,None],(0,0),m*k)/np.maximum(cv2.GaussianBlur(K,(0,0),m*k),1e-4)[...,None]
            o=np.where(M,v,L)
        o=np.where(M,cv2.GaussianBlur(o,(0,0),.55*k),L); c[s]=np.where(M,2.**o,C)
    return c,z
def light(shot,f,d,cam=None):
    """scene light after what the air adds"""
    c=d['rgb']; z=d['z']
    if shot=='t1' and cam and not d.get('clean'): c,z=retouch(c,z,cam[f])
    if shot=='t1' and cam: k=cam[f]; h,w=c.shape[:2]; q=Cam(k['p'],np.array(k['p'])+np.array(k['f']),42,k['a'],k['s'],w,h); g=.42*float(np.clip(1.25-f/30.,.0,1.)); c=shafts(c,z,q,S0,g,m=smooth_matte(np.clip((np.minimum(z,6e4)-700)/900,0,1),c)) if g>0 and np.dot(q.f,S0)>.3 else c
    if shot=='t1' and cam:
        # the outside goes dark as the lens goes in, the way an eye closes
        q=float(np.clip((f-7)/15.,0,1)); q=q*q*(3-2*q); zc=cam[f]['p'][2]; m=np.clip((z-zc-30)/150,0,1); m=m*m*(3-2*m); k=c.shape[1]/1920.; m=cv2.medianBlur(m.astype(np.float32),5); l=film(c)[...,1]; m=guided(m,l,max(3,int(9*k))); c=c*(1-m*q*.70)[...,None]
    if shot=='under':
        # water: red goes first, and the daylight stands in it as shafts
        h,w=c.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); x=X/w; y=Y/h; zz=cv2.medianBlur(z.astype(np.float32),5); zz=cv2.GaussianBlur(zz,(0,0),max(.6,1.6*w/1920)); t=np.maximum(zz,0)[...,None]/1000.; a=np.exp(-np.array((5.5,2.0,2.3),np.float32)*t); g=sunshafts(x,y); c=c*a+(1-a)*np.array((.003,.013,.011),np.float32)+(1-a[...,1:2]**1.4)*g[...,None]*np.array((.16,.24,.17),np.float32)
    if shot=='cave' and cam: c=c+beam(z,cam[f])
    if shot=='row': h,w=c.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); g=np.exp(-((X/w+.12)**2/.16+(Y/h-.10)**2/.30)); m=smooth_matte(np.clip((np.minimum(z,6e4)-600)/2600,0,1),c); c=c+(m*.80+.05)[...,None]*g[...,None]*np.array([.62,.36,.145],np.float32)
    return c
def soft_(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s,borderType=cv2.BORDER_REPLICATE)
def spread(v,m,s=(3,6,12,24,48,96)):
    """what is known where m is set, carried on softly to where it is not"""
    m=m.astype(np.float32); o=None; W=None
    for q in s:
        k=soft_(m,q); x=soft_(v*(m[...,None] if v.ndim==3 else m),q)/np.maximum(k,1e-5)[...,None] if v.ndim==3 else soft_(v*m,q)/np.maximum(k,1e-5); w=np.clip(k*6.,0,1); w=w[...,None] if v.ndim==3 else w
        if o is None: o,W=x*w,w
        else: o,W=o+x*w*(1-W),W+w*(1-W)
    return o/np.maximum(W,1e-4)
def pool(c,z):
    """the still under water: red goes first, and the daylight stands in it as shafts. at the rim of a soft stone the light is part stone, part the dark behind it, and each part has come through its own length of water"""
    h,w=z.shape; k=w/2560; Y,X=np.mgrid[0:h,0:w].astype(np.float32); x=X/w; y=Y/h; K=np.array((5.5,2.0,2.3),np.float32)
    # ripples comb what is mirrored high above the root. it is far out of focus, so it runs together
    q=np.clip((.182-y)/.03,0,1); q=q*q*(3-2*q)*np.where(y<.106,1.,np.clip((np.abs(x-.535)-.012)/.012,0,1)); L=np.log2(np.maximum(c,1e-5)).astype(np.float32); c=np.where(q[...,None]>0,2.**(L+(cv2.GaussianBlur(L,(0,0),sigmaX=11*k,sigmaY=3*k)-L)*q[...,None]),c)
    zz=cv2.medianBlur(z.astype(np.float32),5); zz=soft_(zz,max(.6,2.1*k)); n=(z<125).astype(np.float32); al=soft_(n,8*k); al=np.clip((al-.02)/.96,0,1)
    zn=spread(np.minimum(z,125.).astype(np.float32),n); zf=np.where(al>.004,spread(np.maximum(zz,125.),(al<.004)),zz); an=np.exp(-K*np.maximum(zn,0)[...,None]/1000.); af=np.exp(-K*np.maximum(zf,0)[...,None]/1000.)
    S=spread(c,al>.985); B=spread(c,al<.015); a_=al[...,None]; p=a_*S; r=(1-a_)*B; m=p/np.maximum(p+r,1e-6); a=an*m+af*(1-m); f=an*a_+af*(1-a_); g=sunshafts(x,y)
    return c*a+(1-f)*np.array((.003,.013,.011),np.float32)+(1-f[...,1:2]**1.4)*g[...,None]*np.array((.16,.24,.17),np.float32)
def develop(shot,f,d,cam=None,look=None): return film(lens(pool(d['rgb'],d['z']) if shot=='under' else light(shot,f,d,cam),dist=0.,**GLASS[shot]),**{**LOOK[shot],**(look or {})})
# ── motion ──
def small(v,z,k=4):
    """quarter size, the nearest thing in each block wins"""
    h,w=z.shape; h-=h%k; w-=w%k; z=z[:h,:w].reshape(h//k,k,w//k,k).transpose(0,2,1,3).reshape(h//k,w//k,k*k); v=v[:h,:w].reshape(h//k,k,w//k,k,2).transpose(0,2,1,3,4).reshape(h//k,w//k,k*k,2); m=z.min(-1,keepdims=True); q=(z<m*1.06).astype(np.float32); return (v*q[...,None]).sum(2)/q.sum(-1)[...,None],m[...,0]
def calm(v,z,cam=None,w0=1600):
    """defocused parts come with grainy vectors: smooth them, but never across an edge in depth. what is sharp stays as it was traced"""
    raw,zr=v.astype(np.float32),z.astype(np.float32); coc=np.full(z.shape,9.,np.float32)
    if cam: coc=(42.*42./cam['a']*np.abs(zr-cam['s'])/np.maximum(zr*(cam['s']-42.),1.)/36.*1600.).astype(np.float32)
    def pas(v,z,R,sz,ss): 
        l=np.log(np.maximum(z,1.)); o=np.zeros_like(v,dtype=np.float32); w=np.zeros(z.shape,np.float32)
        for dy in range(-R,R+1):
            for dx in range(-R,R+1):
                M=np.float32([[1,0,dx],[0,1,dy]]); q=cv2.warpAffine(v,M,(z.shape[1],z.shape[0]),borderMode=cv2.BORDER_REPLICATE); lz=cv2.warpAffine(l,M,(z.shape[1],z.shape[0]),borderMode=cv2.BORDER_REPLICATE); k=np.exp(-((lz-l)/sz)**2-(dx*dx+dy*dy)/ss); o+=q*k[...,None]; w+=k
        return o/w[...,None]
    zm=cv2.medianBlur(zr,5); soft=pas(np.stack([cv2.medianBlur(raw[...,i],5) for i in(0,1)],-1),zm,3,.06,7.); hard=pas(raw,zr,1,.008,2.); k=np.clip((coc-3.)/5.,0,1); k=cv2.GaussianBlur(k,(0,0),1.)*np.clip((coc-1.5)/1.5,0,1); return hard*(1-k[...,None])+soft*k[...,None],np.where(k>.5,zm,zr)
def fit(v):
    """an affine move for the bulk of the picture, what is left goes into eight bits"""
    h,w=v.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); x=(X.ravel()+.5)/w-.5; y=(Y.ravel()+.5)/h-.5; A=np.stack([x,y,np.ones_like(x)],1); b=v.reshape(-1,2); W=np.ones(len(x),np.float32)
    for _ in range(12): s=A*W[:,None]; P=np.linalg.lstsq(s.T@A,s.T@b,rcond=None)[0]; r=np.linalg.norm(b-A@P,axis=1); W=1/(1+(r/(np.median(r)+.0004))**2)
    r=(b-A@P).reshape(h,w,2); R=float(max(np.percentile(np.abs(r),99.7),.0012)); return P,R,r
def code(r,R): return np.clip(np.sign(r)*np.sqrt(np.clip(np.abs(r)/R,0,1))*.5+.5,0,1)
def avif(a,q,sub='4:2:0',sp=4): b=io.BytesIO(); Image.fromarray(a).save(b,'AVIF',quality=q,subsampling=sub,speed=sp); return b.getvalue()
Z0,Z1=20.,60000.
dz=lambda z:np.clip((np.log(np.clip(z,Z0,Z1))-math.log(Z0))/math.log(Z1/Z0),0,1)
def repro(z,a,b,deep=False):
    """where a point that stands still goes when the camera moves from a to b. fractions of the frame, down is plus"""
    h,w=z.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); x=(X+.5)/w-.5; y=.5-(Y+.5)/h; g=lambda c,n:np.array(c[n],np.float64); D=g(a,'f')+g(a,'r')*x[...,None]*36/42+g(a,'u')*y[...,None]*20.25/42; P=g(a,'p')+z[...,None]*D-g(b,'p'); q=np.maximum(P@g(b,'f'),1e-3); m=np.stack([(P@g(b,'r'))/q*42/36-x,-((P@g(b,'u'))/q*42/20.25-y)],-1).astype(np.float32); return (m,q.astype(np.float32)) if deep else m
def rays(c,w,h):
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); return np.array(c['f'],np.float32)+np.array(c['r'],np.float32)*((X+.5)/w-.5)[...,None]*36/42+np.array(c['u'],np.float32)*(.5-(Y+.5)/h)[...,None]*20.25/42
def wetland(z,c):
    """where one looks at the pool: down, and past nothing that stands in front of it. a soft picture met the surface at many places, so the verdict is that of the neighbourhood"""
    h,w=z.shape; d=rays(c,w,h)[...,1]; t0=np.where(d<-1e-4,c['p'][1]/np.maximum(-d,1e-4),1e9); q=np.clip(z/t0,0,4).astype(np.float32); q=cv2.medianBlur(q,5)
    if w>600: q=cv2.medianBlur(q,5)
    lo=min(.86,max(.40,1-1.3*21./c['a']/max(c['p'][1],1e-3))); m=((q>lo)&(d<-1e-4)&(t0<900)).astype(np.uint8); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); n=max(1,w//384); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,e,iterations=2*n); return cv2.morphologyEx(m,cv2.MORPH_OPEN,e,iterations=n)>0
SOFTPX=7.   # spread wider than this, in pixels of a 1920 frame, a thing counts as soft
def blurpx(z,c,w=1920.): return 42.*42./c['a']*np.abs(z-c['s'])/np.maximum(z*(c['s']-42.),1.)/36.*w
CANS=dict(row=[((i-2)*235.,-(i-2)*190.) for i in range(5)])
def fill(l,o,s):
    """what is known, carried into what is not"""
    a=cv2.GaussianBlur(l*o,(0,0),s); b=cv2.GaussianBlur(o,(0,0),s); return a/np.maximum(b,1e-4),b
def layers(d,cam,shot='',w=960):
    """what each point of the picture belongs to, on the grid where moves are decided. a thing in front of the plane of focus, or a can wherever it stands, is one body: it reaches as far as its blurred rim does, for the rim goes where the thing goes. gives distance, bodies, what is soft behind the plane of focus, the pool"""
    z=np.minimum(d.get('zr',d['z']),6e4).astype(np.float32); h0,w0=z.shape; h=w*9//16; k_=w0/1920; el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)); s=float(cam['s']); T=(z<s)&(blurpx(z,cam)>SOFTPX)
    if shot in CANS:
        P=np.array(cam['p'],np.float32)+z[...,None]*rays(cam,w0,h0)
        for X,Z in CANS[shot]: T|=(np.hypot(P[...,0]-X,P[...,2]-Z)<33.5)&(P[...,1]>1.)&(P[...,1]<161.)
    l=np.log(np.maximum(z,1.)).astype(np.float32); t=T.astype(np.float32); lt,cov=fill(l,t,2.6*k_); lf,nf=fill(l,1-t,7.*k_); zf=np.where(T,np.where(nf>2e-3,np.exp(lf),6e4),z).astype(np.float32); z3=cv2.medianBlur(zf,3); n1,n2=max(1,int(round(1.6*k_))),max(2,int(round(3.6*k_))); a1=cv2.erode(z3,el(n1)); a2=cv2.erode(z3,el(n2)); zs=np.where((blurpx(a2,cam)>2.5)&(a2<a1*.97),a2,a1); zt=np.exp(lt); B_=cv2.morphologyEx((cov>.14).astype(np.uint8),cv2.MORPH_OPEN,el(max(1,int(round(1.6*k_)))))>0; B_=B_&~(zs<zt*.94); zs=np.where(B_,zt,zs).astype(np.float32); n=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_NEAREST); zs,B_=n(zs),n(B_.astype(np.uint8))>0
    soft=(blurpx(cv2.medianBlur(zs,5),cam)>SOFTPX)&(zs>s)&~B_; soft=cv2.morphologyEx(soft.astype(np.uint8),cv2.MORPH_OPEN,el(1)); soft=(cv2.morphologyEx(soft,cv2.MORPH_CLOSE,el(1))>0)&~B_; W_=wetland(zs,cam) if shot=='cave' else np.zeros(zs.shape,bool); return zs,B_&~W_,soft&~W_,W_
def most(z,k,q=.14):
    """how far away most of what is seen in a patch is. each point of a soft picture saw through one spot of the lens only"""
    h,w=z.shape; h-=h%k; w-=w%k; b=z[:h,:w].reshape(h//k,k,w//k,k).transpose(0,2,1,3).reshape(h//k,w//k,k*k); n=[]
    for dy in(-1,0,1):
        for dx in(-1,0,1): n.append(np.roll(np.roll(np.pad(b,((1,1),(1,1),(0,0)),'edge'),dy,0),dx,1)[1:-1,1:-1])
    n=np.concatenate(n,-1); i=int(n.shape[-1]*q); return np.partition(n,i,-1)[...,i]
def traced(v,t,ref,to):
    """a frame knows where its points were at one moment and will be at another. from the two, where they are at a third"""
    h,w=v.shape[:2]; h_,w_=v.shape[0],v.shape[1]; a=v[...,0:2]; b=v[...,2:4]; tm,tp=ref; d=to-t
    if tm is None: return b*(d/(tp-t))
    if tp is None: return a*(d/(tm-t))
    dm,dp=tm-t,tp-t
    if abs(d-dp)<1e-6: return b
    if abs(d-dm)<1e-6: return a
    B=(b/dp-a/dm)/(dp-dm); A=a/dm-B*dm; return A*d+B*d*d
def sweep(zc,A,B,a,b,cm,co,sg=2.6,ob=None,wa=None):
    """soft things: which of the distances the lens met there makes the two pictures agree best. A, B: pictures at 960 across. ob: how far away things are in the other picture, since what is hidden there cannot be compared; wa: which points of this one count"""
    H,W=A.shape[:2]; h,w=zc[0][0].shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); best=None; w0=np.ones((H,W),np.float32) if wa is None else wa.astype(np.float32)
    for n,(z,c0) in enumerate(zc):
        m,q=repro(z,cm,co,True); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST); x=X+m[...,0]*W; y=Y+m[...,1]*H; e=np.minimum(np.abs(cv2.remap(B,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-A).mean(-1),.25); k=w0*((x>=0)&(x<=W-1)&(y>=0)&(y<=H-1))
        if ob is not None: k=k*(cv2.remap(ob,x,y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)>cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)*.93)
        dn=cv2.resize(cv2.GaussianBlur(k.astype(np.float32),(0,0),sg),(w,h),interpolation=cv2.INTER_AREA); e=cv2.resize(cv2.GaussianBlur((e*k).astype(np.float32),(0,0),sg),(w,h),interpolation=cv2.INTER_AREA)/np.maximum(dn,1e-4); e=np.where(dn>.12,e,.03)+c0
        if best is None: best,zz,cf=e,z.copy(),dn
        else: q=e<best; best=np.where(q,e,best); zz=np.where(q,z,zz); cf=np.where(q,dn,cf)
    return zz,cf
def pools(zs,cm):
    """places where what is seen in the pool may stand: its surface, its bed at three depths, and upside down the root, the middle and the wall"""
    h,w=zs.shape; dr=rays(cm,w,h); dn=np.minimum(dr[...,1],-1e-4); wl=lambda zw:np.clip((zw-cm['p'][2])/np.minimum(dr[...,2],-1e-3),zs,6e4); bd=lambda y:np.clip((y-cm['p'][1])/dn,zs,3*zs); return [zs]+[bd(y) for y in(-5.,-11.,-20.)]+[wl(zw) for zw in(3.,-60.,-130.)]
def rowfit(zs,W_,A,B,cm,co):
    H,W=A.shape[:2]; h,w=zs.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); g=cv2.GaussianBlur(np.abs(A-cv2.GaussianBlur(A,(0,0),6)).mean(-1),(0,0),2.)+.0015; U=cv2.resize(W_.astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST)*g; E=[]
    for z in pools(zs,cm):
        m=cv2.resize(repro(z.astype(np.float32),cm,co),(W,H),interpolation=cv2.INTER_LINEAR); x=X+m[...,0]*W; y=Y+m[...,1]*H; q=U*((x>0)&(x<W-1)&(y>0)&(y<H-1)); e=np.minimum(np.abs(cv2.remap(B,x,y,cv2.INTER_LINEAR)-A).mean(-1),.2); n=q.reshape(h,-1).sum(1); s=(e*q).reshape(h,-1).sum(1); k=np.exp(-.5*(np.arange(-12,13)/5.)**2); n=np.convolve(n,k,'same'); s=np.convolve(s,k,'same'); f=np.convolve(U.reshape(h,-1).sum(1),k,'same'); E.append(np.where(n>.35*f+1e-6,s/np.maximum(n,1e-6),np.nan))
    E=np.array(E); ok=~np.isnan(E).any(0); return np.where(ok,np.nan_to_num(E),0.),ok
def rowpick(Ea,oa,Eb,ob):
    E=Ea*oa+Eb*ob; n=E.shape[0]; D_=np.abs(np.arange(n)[:,None]-np.arange(n)[None])*.02; c=E[:,0].copy(); bk=[]
    for r_ in range(1,E.shape[1]): q=c[:,None]+D_; k=q.argmin(0); bk.append(k); c=q[k,np.arange(n)]+E[:,r_]
    o=[int(c.argmin())]
    for k in bk[::-1]: o.append(int(k[o[-1]]))
    return np.array(o[::-1])
def mirror(zs,W_,cm,o):
    h=zs.shape[0]; L=np.log(np.stack(pools(zs,cm))); l=L[o,np.arange(h)]; M=W_.astype(np.float32); l=cv2.GaussianBlur(np.where(W_,l,0).astype(np.float32),(0,0),sigmaX=.6,sigmaY=5.)/np.maximum(cv2.GaussianBlur(M,(0,0),sigmaX=.6,sigmaY=5.),1e-3); return np.where(W_,np.exp(l),zs).astype(np.float32)
def inside(z,c):
    """in the can of the first take"""
    P=np.array(c['p'],np.float32)+z[...,None]*rays(c,z.shape[1],z.shape[0]); return (np.hypot(P[...,0],P[...,2])<64)&(P[...,1]>-3)&(P[...,1]<151)
def behind(z,cam,shot=''):
    """the distances behind the bodies, as if those were not there"""
    T=(z<cam['s'])&(blurpx(z,cam)>SOFTPX)
    if shot in CANS:
        P=np.array(cam['p'],np.float32)+z[...,None]*rays(cam,z.shape[1],z.shape[0])
        for X,Z in CANS[shot]: T|=(np.hypot(P[...,0]-X,P[...,2]-Z)<33.5)&(P[...,1]>1.)&(P[...,1]<161.)
    if not T.any() or T.all(): return z
    from scipy.ndimage import distance_transform_edt as edt
    n=edt(T,return_distances=False,return_indices=True); return z[n[0],n[1]]
def motion(da,db,w0,la=None,lb=None,q=int(os.environ.get("MQ","78")),gw=int(os.environ.get("GW","384")),ca=None,cb=None,ta=0.,tb=1.,ra=None,rb=None,still=False,va=None,vb=None,wet=False,shot=''):
    """between two neighbours. units: fractions of the frame"""
    s=[]; ims=[]; sm=lambda v:cv2.resize(v,(960,540),interpolation=cv2.INTER_AREA) if v is not None else None; va,vb=sm(va),sm(vb)
    if wet and va is not None:
        k=max(1,int(round(da['z'].shape[1]/gw))); zl=[np.minimum(d['zs'] if 'zs' in d else small(np.zeros(d['z'].shape+(2,),np.float32),d['z'],k)[1],6e4).astype(np.float32) for d in(da,db)]; pick=rowpick(*rowfit(zl[0],wetland(zl[0],ca),va,vb,ca,cb),*rowfit(zl[1],wetland(zl[1],cb),vb,va,cb,ca))
    for d,cm,co,t,to,ref,A,B,ly,lo_ in((da,ca,cb,ta,tb,ra or(ta-1,ta+1),va,vb,la,lb),(db,cb,ca,tb,ta,rb or(tb-1,tb+1),vb,va,lb,la)):
        h,w=d['z'].shape; k=max(1,int(round(w/gw))); few='vs' in d
        if few: v,z=d['vs'].astype(np.float32),d['zs']
        else: v,z=zip(*(small(d['v'][...,s_],d['z'],k) for s_ in(slice(0,2),slice(2,4)))); v,z=np.concatenate(v,-1),z[0]
        v=v*np.array([1./w,-1./h,-1./w,1./h],np.float32); v,z=traced(v,t,ref,to),z.astype(np.float32); z=np.minimum(z,6e4)
        if cm and cm is not co:
            """a thing that stands still goes where the camera path says. so does all that is out of focus, where the traced vectors are an average of what the lens saw"""
            K=(blurpx(cv2.medianBlur(z,3),cm)>SOFTPX)&(blurpx(z,cm)>SOFTPX*.8); G_=None; ob=wa=None
            if ly is not None:
                # bodies with their blurred rims move as one. what lies behind is looked at without them
                C_=lambda a:cv2.resize(a.astype(np.float32),(z.shape[1],z.shape[0]),interpolation=cv2.INTER_AREA); cb_=C_(ly[1]); G_=cb_>.5; zg=np.exp(C_(np.log(np.maximum(ly[0],1.))*ly[1])/np.maximum(cb_,1e-3)); fr=C_(~ly[1]); zb=np.exp(C_(np.log(np.maximum(ly[0],1.))*~ly[1])/np.maximum(fr,1e-3)); K=(C_(ly[2])>.5*np.maximum(fr,1e-3))&~G_; zl=cv2.resize(cv2.erode(np.where(ly[1],6e4,ly[0]).astype(np.float32),np.ones((2,2),np.uint8)),(z.shape[1],z.shape[0]),interpolation=cv2.INTER_NEAREST); zl=np.where(zl<5e4,zl,zb); z=np.where(G_,zg,zl if still else np.where(inside(z,cm)|inside(zl,cm),z,zl)).astype(np.float32); ob=np.where(lo_[2],6e4,lo_[0]).astype(np.float32); wa=ly[2]
            v0,z0=repro(z,cm,co),z
            if not still:
                # what moves of its own accord is all in the can: the door and the slices
                in_=inside(z,cm); in_=cv2.dilate(in_.astype(np.uint8),np.ones((3,3),np.uint8))>0; vt,zt=calm(v,z,cm); v0=np.where(in_[...,None],vt,v0); z0=np.where(in_,zt,z0)
            zf=np.minimum(d.get('zr',d['z']),6e4); zf=behind(zf,cm,shot) if ly is not None else zf; zq=[cv2.medianBlur(most(zf,k,q_).astype(np.float32),5) for q_ in(.14,.40,.04)]; zm=zq[0]
            if A is not None:
                near=zm.copy()
                for r_ in(1,2,3,4): e_=cv2.erode(zm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r_+1,2*r_+1))); near=np.where((e_<near*.94)&(blurpx(e_,cm)/1920.*zm.shape[1]*.45>=r_-.5),e_,near)
                zc=[(zm,0.)]+[(zm*x,.0012+.012*abs(math.log(x))) for x in(.87,.935,1.07,1.15)]+[(near*x,.0018+.012*abs(math.log(x))) for x in(.935,1.,1.07)]+[(zq[1]*x,.0018+.012*abs(math.log(x))) for x in(.935,1.,1.07)]+[(zq[2]*x,.0022) for x in(.96,1.05)]
                zm,cf=sweep(zc,A,B,t,to,cm,co,ob=ob,wa=wa); zm=cv2.medianBlur(zm.astype(np.float32),3)
                if ly is not None:
                    # what the other picture does not show takes the distance of what it does show next to it
                    ok=(K&(cf>.12)).astype(np.float32); f_,n_=fill(np.log(np.maximum(zm,1.)).astype(np.float32),ok,5.); zm=np.where(ok>0,zm,np.where(n_>.01,np.exp(f_),zm)).astype(np.float32)
            if still and A is not None and shot!='row':
                # a mirror, a lid, a jar: what is seen in it moves as if it stood elsewhere. true distance stays in the map, only the move is taken from the apparent one
                zs=z.astype(np.float32); cz=[(zs,0.)]+[(zs*x,.0065) for x in(.93,.965,1.035,1.07)]
                za,_=sweep(cz,A,B,t,to,cm,co,ob=ob); za=cv2.medianBlur(za.astype(np.float32),3); v0=np.where(K[...,None],v0,repro(za,cm,co))
                if wet:
                    # the pool: near the lens its bed shows, further off the root stands on its head in it. row by row the distance that fits best, passing smoothly from one to the other
                    W_=wetland(z,cm); K=K&~W_
                    if W_.any():
                        za=mirror(zs,W_,cm,pick); v0=np.where(W_[...,None],repro(za,cm,co),v0); z0=np.where(W_,za,z0)
            m=soften(repro(zm,cm,co),zm,1,.05,2.); v0=np.where(K[...,None],m,v0); z0=np.where(K,zm,z0)
        else: v0,z0=calm(v,z,cm)
        P,R,r=fit(v0); ims.append(np.concatenate([code(r,R),dz(z0)[...,None]],-1)); s.append(dict(a=[round(float(x),6) for x in P.T.ravel()],r=round(R,6)))
    im=(np.concatenate(ims,0)*255+.5).astype(np.uint8); return avif(im,q,'4:4:4'),s,im.shape
def own(d,cam,w=960,q=int(os.environ.get('DQ','68')),shot=''):
    """how far away each point is, at the grid on which moves are decided: says which of two things a point at a border belongs to. what is soft behind the plane of focus is all one: 255. even steps of z/(z+s), finest round the plane of focus"""
    zs,B_,soft,W_=layers(d,cam,shot,w); s=float(cam['s']); g=zs/(zs+s); f=g[~soft&~W_] if (~soft&~W_).any() else g; g0,g1=float(np.percentile(f,.1)),float(np.percentile(f,99.9)); g1=max(g1,g0+.02); a=np.where(W_,236.,np.where(soft,255.,np.clip((g-g0)/(g1-g0),0,1)*215.+.5)).astype(np.uint8); return avif(np.repeat(a[...,None],3,-1),q,'4:2:0'),[round(s,2),round(g0,5),round((g1-g0)*255/215,5)]
def soften(v,z,R=2,sz=.07,ss=4.):
    l=np.log(np.maximum(z,1.)).astype(np.float32); o=np.zeros_like(v,dtype=np.float32); w=np.zeros(z.shape,np.float32); S=(z.shape[1],z.shape[0])
    for dy in range(-R,R+1):
        for dx in range(-R,R+1): M=np.float32([[1,0,dx],[0,1,dy]]); q=cv2.warpAffine(v,M,S,borderMode=cv2.BORDER_REPLICATE); lz=cv2.warpAffine(l,M,S,borderMode=cv2.BORDER_REPLICATE); k=np.exp(-((lz-l)/sz)**2-(dx*dx+dy*dy)/ss); o+=q*k[...,None]; w+=k
    return o/w[...,None]
# ── picture stream ──
def ivf(p):
    b=open(p,'rb').read(); h=struct.unpack('<H',b[6:8])[0]; o=h; out=[]
    while o<len(b): n,=struct.unpack('<I',b[o:o+4]); out.append(b[o+12:o+12+n]); o+=12+n
    return out
def encode(frames,name,crf=30,g=8,preset=4):
    """frames may be pictures or ways to get them: they pass one by one, never all in memory"""
    get=lambda f:f() if callable(f) else f; f0=get(frames[0]); h,w=f0.shape[:2]; p=PK+name+'.ivf'; c=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s',f'{w}x{h}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p10le','-c:v','libsvtav1','-preset',str(preset),'-crf',str(crf),'-g',str(g),'-svtav1-params','tune=0:enable-overlays=0:scd=0:enable-tf=0:film-grain=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-color_range','tv','-f','ivf',p]
    q=subprocess.Popen(c,stdin=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        for f in frames: q.stdin.write((np.clip(get(f),0,1)*65535+.5).astype('<u2').tobytes())
        q.stdin.close()
    except BrokenPipeError: pass
    e=q.stderr.read().decode()
    if q.wait(): raise RuntimeError(e)
    return ivf(p)
def keyflag(t):
    """is this temporal unit a key frame: walk its OBUs"""
    i=0
    while i<len(t):
        h=t[i]; ty=(h>>3)&15; ext=(h>>2)&1; sz=(h>>1)&1; i+=1+ext; n=0; s=0
        if sz:
            while True:
                b=t[i]; i+=1; n|=(b&127)<<s; s+=7
                if not b&128: break
        else: n=len(t)-i
        if ty==1: return True
        i+=n
    return False
