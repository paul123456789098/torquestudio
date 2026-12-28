# tileable detail textures shared by Blender and the browser
import numpy as np, cv2, math
rng=np.random.default_rng(5); T='tex/'
def blur(a,s):
    k=int(s*4)|1; p=k; b=np.pad(a,p,mode='wrap'); b=cv2.GaussianBlur(b.astype(np.float32),(0,0),s); return b[p:-p,p:-p]
def nrm(a): a=a-a.min(); return a/(a.max()+1e-9)
def fbm(n,base,octs,seed=0,p=.5):
    r=np.random.default_rng(seed); out=np.zeros((n,n),np.float32); amp=1
    for o in range(octs):
        f=base*2**o; g=r.random((f,f)).astype(np.float32); g=np.pad(g,3,mode='wrap'); big=cv2.resize(g,None,fx=n/f,fy=n/f,interpolation=cv2.INTER_CUBIC); q=int(round(3*n/f)); out+=amp*big[q:q+n,q:q+n]; amp*=p
    return nrm(out)
def normal(h,strength):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*strength; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*strength
    n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255+.5).astype(np.uint8)
def lines(n,count,lmin,lmax,wid,seed,bend=.6,val=(.4,1)):
    r=np.random.default_rng(seed); SS=2; acc=np.zeros((n*SS,n*SS),np.float32)
    for _ in range(count):
        x,y=r.random(2)*n; a=r.random()*2*math.pi; L=r.uniform(lmin,lmax); pts=[]; b=r.uniform(-bend,bend)
        for t in np.linspace(0,1,9): pts.append((x,y)); x+=math.cos(a)*L/8; y+=math.sin(a)*L/8; a+=b/4+r.uniform(-.05,.05)
        pts=np.array(pts); v=r.uniform(*val); w=max(1,int(round(r.uniform(.6,1.4)*wid*SS)))
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                q=pts+[ox,oy]
                if q[:,0].max()<-4 or q[:,0].min()>n+4 or q[:,1].max()<-4 or q[:,1].min()>n+4: continue
                lay=(q*SS*16).astype(np.int32).reshape(-1,1,2); cv2.polylines(acc,[lay],False,float(v),w,cv2.LINE_AA,4)
    return cv2.resize(acc,(n,n),interpolation=cv2.INTER_AREA)
def save(p,a): cv2.imwrite(T+p,a if a.ndim==2 else cv2.cvtColor(a,cv2.COLOR_RGB2BGR))
# cotton paper: tangled fibres, soft tooth
n=1024; fib=sum(lines(n,1500,40,190,1.0,s,1.0) for s in range(3)); fib=np.minimum(fib,1.6); h=.62*nrm(blur(fib,.8))+.55*fbm(n,32,5,3,.62)+.35*nrm(blur(rng.random((n,n)),1.1))
save('paper_n.png',normal(h,2.6)); save('paper_r.png',(np.clip(.5+.5*(nrm(h)-.5)*1.6,0,1)*255).astype(np.uint8))
# powder coat
n=512; h=nrm(blur(rng.random((n,n)),2.4))*.8+nrm(blur(rng.random((n,n)),6))*.6; save('powder_n.png',normal(h,5.5))
# handling marks on enamel and glass: hairline scratches, smudges, a few prints
n=1024; scr=blur(lines(n,260,60,420,.5,11,.25,(.25,1)),.45); smd=fbm(n,5,6,21,.55); smd=np.clip((smd-.45)*2.4,0,1)
fp=np.zeros((n,n),np.float32); r=np.random.default_rng(9)
for _ in range(7):
    cx,cy=r.integers(130,n-130,2); s=int(r.integers(60,95)); yy,xx=np.mgrid[-s*1.3:s*1.3,-s:s]; a=r.random()*6; u=xx*math.cos(a)-yy*math.sin(a); v=xx*math.sin(a)+yy*math.cos(a); d=np.hypot(u,v*.78+12*np.sin(u/33)); rid=.5+.5*np.sin(d*1.05+2.2*np.sin(v/19)); m=np.clip(1-np.hypot(xx/s,yy/(s*1.3))**4,0,1)*np.clip(fbm(256,6,4,int(r.integers(99)))[0:1,0:1]+.6,0,1); p=(rid*m).astype(np.float32); H,W=p.shape; y0,x0=cy-H//2,cx-W//2
    ys=np.arange(y0,y0+H)%n; xs=np.arange(x0,x0+W)%n; fp[np.ix_(ys,xs)]=np.maximum(fp[np.ix_(ys,xs)],p*r.uniform(.35,.8))
marks=np.clip(.55*smd+.65*fp+.85*np.clip(scr,0,1),0,1); save('marks.png',(marks*255).astype(np.uint8)); save('scratch_n.png',normal(-np.clip(scr,0,1)*.6+.12*fbm(n,64,3,8),2.2))
# spread smears against glass
n=1024; h=fbm(n,4,6,31,.55); str_=blur(rng.random((n,n)),1.2); str_=nrm(cv2.GaussianBlur(np.pad(str_,64,mode='wrap'),(0,0),sigmaX=24,sigmaY=1.2)[64:-64,64:-64]); h=.7*h+.3*str_; bub=np.zeros((n,n),np.float32); r=np.random.default_rng(3)
for _ in range(150):
    x,y=r.integers(0,n,2); rr=float(r.choice([2,2,3,3,4,6,8])); 
    for ox in(-n,0,n):
        for oy in(-n,0,n):
            if -20<x+ox<n+20 and -20<y+oy<n+20: cv2.circle(bub,(int(x+ox),int(y+oy)),int(rr),float(r.uniform(.5,1)),-1,cv2.LINE_AA)
save('spread_n.png',normal(h-.35*blur(bub,.8),3.2)); save('spread_b.png',(np.clip(blur(bub,.7),0,1)*255).astype(np.uint8))
