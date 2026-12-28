"""tileable micro surface: R,G = slope of orange peel + hairline scratches, B = smudge/roughness, A = dust/pits"""
import numpy as np,cv2
rng=np.random.default_rng(7);S=1024;K=2;W=S*K
def fnoise(n,beta,lo,hi):
    f=np.fft.fftfreq(n)*n;kx,ky=np.meshgrid(f,f);k=np.hypot(kx,ky);k[0,0]=1
    a=np.where((k>=lo)&(k<=hi),k**-beta,0);z=np.fft.ifft2(np.fft.fft2(rng.standard_normal((n,n)))*a).real
    return (z-z.mean())/z.std()
def scratches(n,l0,l1,w,curv):
    im=np.zeros((W*2,W*2),np.float32)
    for _ in range(n):
        L=rng.uniform(l0,l1)*K;a=rng.uniform(0,np.pi*2);c=rng.uniform(-curv,curv);x,y=rng.uniform(W*.5,W*1.5,2);pts=[]
        for i in range(24):
            pts.append((x,y));a+=c;x+=np.cos(a)*L/24;y+=np.sin(a)*L/24
        t=np.zeros_like(im) if False else None
        cv2.polylines(im,[np.int32(np.array(pts)*16)],False,float(rng.uniform(.15,1)),w,cv2.LINE_AA,4)
    q=im[:W,:W]+im[W:,:W]+im[:W,W:]+im[W:,W:];return np.clip(q,0,1.4)
peel=fnoise(S,0.2,14,46)
s1=scratches(300,60,420,1,.03);s2=scratches(40,20,120,1,.10)
scr=cv2.resize(s1*.7+s2,(S,S),interpolation=cv2.INTER_AREA)
sm=fnoise(S,1.25,2,60);sm2=fnoise(S,.6,30,300)
# wipe marks: smeared noise
wipe=fnoise(S,.9,6,220);ker=np.zeros((61,61),np.float32);cv2.line(ker,(4,40),(56,20),1,1,cv2.LINE_AA);ker/=ker.sum()
wipe=cv2.filter2D(np.tile(wipe,(3,3)).astype(np.float32),-1,ker)[S:2*S,S:2*S];wipe/=wipe.std()
h=peel*.42-scr*.62
gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2;gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2
gx2=(np.roll(peel,-1,1)-np.roll(peel,1,1))/2;gy2=(np.roll(peel,-1,0)-np.roll(peel,1,0))/2
sc=scr*1.0
dust=np.zeros((S,S),np.float32)
for _ in range(520):
    x,y=rng.integers(0,S,2);r=rng.choice([0,0,0,0,0,1]);cv2.circle(dust,(int(x),int(y)),int(r),float(rng.uniform(.3,1)),-1,cv2.LINE_AA)
for _ in range(22):  # lint
    x,y=rng.integers(0,S,2);a=rng.uniform(0,6.28);p=[]
    for i in range(10): p.append((x,y));a+=rng.uniform(-.5,.5);x+=np.cos(a)*2.2;y+=np.sin(a)*2.2
    cv2.polylines(dust,[np.int32(np.array(p)*16)],False,.7,1,cv2.LINE_AA,4)
n=lambda v,s: np.clip(128+v*s,0,255).astype(np.uint8)
R=n(gx,150);G=n(gy,150);B=np.clip(118+34*sm+20*wipe+10*sm2+38*scr,0,255).astype(np.uint8);A=np.clip(255*(1-dust),0,255).astype(np.uint8)
cv2.imwrite('../web/raw/micro.png',np.dstack([B,G,R]));cv2.imwrite('../web/raw/dust.png',A)
cv2.imwrite('../web/dist/micro.webp',np.dstack([B,G,R]),[cv2.IMWRITE_WEBP_QUALITY,92]);cv2.imwrite('../web/dist/dust.webp',A,[cv2.IMWRITE_WEBP_QUALITY,90])
print('peel slope',gx2.std(),'all',gx.std(),'scr',scr.mean(),scr.max())
