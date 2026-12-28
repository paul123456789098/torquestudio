# EXR frames -> graded film, motion between frames, stills, light passes. everything the page needs, in /home/claude/work/film/pk
import os,sys,json,struct,subprocess,io,math,glob
import numpy as np, cv2
from PIL import Image
import pillow_avif
from comp import *
O='/home/claude/work/mac/out/re_undergrove/film/'; PK='/home/claude/work/film/pk/'; os.makedirs(PK,exist_ok=True)
S0=(lambda e,a:np.array([math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)]))(math.radians(15.5),math.radians(-3.2))
SR=(lambda e,a:np.array([math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)]))(math.radians(11.),math.radians(-46.))
LOOK=dict(t1=dict(ev=-.42,con=1.32,sat=1.06,shad=(.95,.995,1.07),high=(1.06,.98,.84),lift=.008),cave=dict(ev=.35,con=1.22,sat=1.05,shad=(.94,1.,1.07),high=(1.04,.99,.90),lift=.006),under=dict(ev=.90,con=1.25,sat=1.05,shad=(.94,1.,1.05),high=(1.02,1.,.93),lift=.006),cellar=dict(ev=-.55,con=1.30,sat=1.06,shad=(.97,.99,1.03),high=(1.04,.985,.88),lift=.008),row=dict(ev=-.05,con=1.26,sat=1.10,shad=(.96,.99,1.05),high=(1.05,.985,.86),lift=.008),tray=dict(ev=.10,con=1.20,sat=1.08,shad=(.96,1.,1.05),high=(1.03,.99,.92),lift=.010),dusk=dict(ev=.35,con=1.18,sat=1.02,shad=(.93,.99,1.10),high=(1.04,.98,.92),lift=.008))
GLASS=dict(t1=dict(bloom=.05,vig=0.),cave=dict(bloom=.05,vig=0.),under=dict(bloom=.07,vig=0.),cellar=dict(bloom=.045,vig=0.),row=dict(bloom=.05,vig=0.),tray=dict(bloom=.035,vig=0.),dusk=dict(bloom=.05,vig=0.))
# the corners fall off on the way to the screen, not in the frames: frames slide over each other
VIG={"t1": 0.46, "cave": 0.3, "under": 0.42, "cellar": 0.38, "row": 0.4, "tray": 0.34, "dusk": 0.4}
def cams(shot): return json.load(open(O+f'cam_{shot}.json')) if os.path.exists(O+f'cam_{shot}.json') else None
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
def light(shot,f,d,cam=None):
    """scene light after what the air adds"""
    c=d['rgb']; z=d['z']
    if shot=='t1' and cam: k=cam[f]; h,w=c.shape[:2]; q=Cam(k['p'],np.array(k['p'])+np.array(k['f']),42,k['a'],k['s'],w,h); g=.42*float(np.clip(1.25-f/30.,.0,1.)); c=shafts(c,z,q,S0,g) if g>0 and np.dot(q.f,S0)>.3 else c
    if shot=='t1' and cam:
        # the outside goes dark as the lens goes in, the way an eye closes
        q=float(np.clip((f-7)/15.,0,1)); q=q*q*(3-2*q); zc=cam[f]['p'][2]; m=np.clip((z-zc-30)/150,0,1); m=m*m*(3-2*m); k=c.shape[1]/1920.; m=cv2.medianBlur(m.astype(np.float32),5); l=film(c)[...,1]; m=guided(m,l,max(3,int(9*k))); c=c*(1-m*q*.70)[...,None]
    if shot=='under':
        # water: red goes first, and the daylight stands in it as shafts
        h,w=c.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); x=X/w; y=Y/h; zz=cv2.medianBlur(z.astype(np.float32),5); zz=cv2.GaussianBlur(zz,(0,0),max(.6,1.6*w/1920)); t=np.maximum(zz,0)[...,None]/1000.; a=np.exp(-np.array((5.5,2.0,2.3),np.float32)*t); g=sunshafts(x,y); c=c*a+(1-a)*np.array((.003,.013,.011),np.float32)+(1-a[...,1:2]**1.4)*g[...,None]*np.array((.16,.24,.17),np.float32)
    if shot=='cave' and cam: c=c+beam(z,cam[f])
    if shot=='row': h,w=c.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); g=np.exp(-((X/w+.12)**2/.16+(Y/h-.10)**2/.30)); c=c+(np.clip((z-600)/2600,0,1)*.80+.05)[...,None]*g[...,None]*np.array([.62,.36,.145],np.float32)
    return c
def develop(shot,f,d,cam=None,look=None): return film(lens(light(shot,f,d,cam),dist=0.,**GLASS[shot]),**{**LOOK[shot],**(look or {})})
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
def motion(da,db,w0,q=int(os.environ.get("MQ","78")),gw=int(os.environ.get("GW","384")),ca=None,cb=None):
    """between two neighbours. units: fractions of the frame"""
    s=[]; ims=[]
    for d,sl,cm in((da,slice(2,4),ca),(db,slice(0,2),cb)):
        v=d['v'][...,sl].copy(); h,w=v.shape[:2]; sg=1 if sl.start==0 else -1; v[...,0]*=sg/w; v[...,1]*=-sg/h; k=max(1,int(round(w/gw))); v,z=small(v,d['z'],k); v,z=calm(v,z,cm); P,R,r=fit(v); ims.append(np.concatenate([code(r,R),dz(z)[...,None]],-1)); s.append(dict(a=[round(float(x),6) for x in P.T.ravel()],r=round(R,6)))
    im=(np.concatenate(ims,0)*255+.5).astype(np.uint8); return avif(im,q,'4:4:4'),s,im.shape
# ── picture stream ──
def ivf(p):
    b=open(p,'rb').read(); h=struct.unpack('<H',b[6:8])[0]; o=h; out=[]
    while o<len(b): n,=struct.unpack('<I',b[o:o+4]); out.append(b[o+12:o+12+n]); o+=12+n
    return out
def encode(frames,name,crf=30,g=8,preset=4):
    h,w=frames[0].shape[:2]; p=PK+name+'.ivf'; c=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s',f'{w}x{h}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p10le','-c:v','libsvtav1','-preset',str(preset),'-crf',str(crf),'-g',str(g),'-svtav1-params','tune=0:enable-overlays=0:scd=0:enable-tf=0:film-grain=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-color_range','tv','-f','ivf',p]; r=subprocess.run(c,input=b''.join((np.clip(f,0,1)*65535+.5).astype('<u2').tobytes() for f in frames),capture_output=True); 
    if r.returncode: raise RuntimeError(r.stderr.decode())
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
