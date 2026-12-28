# wear maps, all seamless, 8 bit grey: smudges, scratches, dust, fingerprints, concrete, brick grime
import numpy as np, cv2, os
OUT='/home/claude/work/film/tex/'; N=2048
def noise(n,lo,hi,seed,ax=1.,ay=1.):
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.normal(size=(n,n)).astype(np.float32)); y=np.fft.fftfreq(n)[:,None]*n; x=np.fft.rfftfreq(n)[None]*n; d=np.sqrt((x*ax)**2+(y*ay)**2)+1e-3; w=np.exp(-((np.log(d)-np.log(np.sqrt(lo*hi)))/(np.log(hi/lo)/2))**2); a=np.fft.irfft2(f*w,s=(n,n)); return (a/a.std()).astype(np.float32)
def save(n,a,q=None): a=np.clip(a,0,1); cv2.imwrite(OUT+n+'.png',(a*255+.5).astype(np.uint8)); print(n,os.path.getsize(OUT+n+'.png')//1024,'KB',round(float(a.mean()),3),round(float(a.std()),3))
def wrapdraw(img,fn):
    for dx in(-N,0,N):
        for dy in(-N,0,N): fn(img,dx,dy)
def sm(a,lo,hi): t=np.clip((a-lo)/(hi-lo),0,1); return t*t*(3-2*t)
rng=np.random.default_rng(5)
# smudges: wiped streaks, hand grease, uneven cleaning. .5 = neutral
a=noise(N,1.5,6,1)*.45+noise(N,3,14,2,.35,1.)*.35+noise(N,3,14,3,1.,.3)*.3+noise(N,14,90,4)*.16+noise(N,30,260,5,.12,1.)*.14
save('smudge',.5+a*.16)
# scratches: hairlines in all directions, a few deep ones, clusters. white = scratch
S=np.zeros((N,N),np.float32)
def lines(cnt,lmin,lmax,wt,val,curve):
    for _ in range(cnt):
        x,y=rng.uniform(0,N,2); L=rng.uniform(lmin,lmax); t=rng.uniform(0,np.pi*2); c=rng.normal(0,curve); k=14; s=np.linspace(0,1,k); th=t+c*s; px=x+np.cumsum(np.cos(th))*L/k; py=y+np.cumsum(np.sin(th))*L/k; P=np.stack([px,py],1); v=val*rng.uniform(.25,1)
        T=np.zeros((N,N),np.uint8) if False else None
        for dx in(-N,0,N):
            for dy in(-N,0,N):
                Q=(P+[dx,dy]); 
                if Q[:,0].max()<0 or Q[:,0].min()>N or Q[:,1].max()<0 or Q[:,1].min()>N: continue
                cv2.polylines(S,[np.round(Q*16).astype(np.int32)],False,float(v),wt,cv2.LINE_AA,4)
lines(900,60,420,1,.42,.35); lines(130,200,1100,1,.8,.18); lines(26,120,500,2,1.0,.1)
for _ in range(16):   # rubbed clusters
    cx,cy=rng.uniform(0,N,2); t=rng.uniform(0,np.pi)
    for _ in range(40):
        x=cx+rng.normal(0,60); y=cy+rng.normal(0,40); L=rng.uniform(30,150); a_=t+rng.normal(0,.12); p=np.array([[x,y],[x+np.cos(a_)*L,y+np.sin(a_)*L]]); cv2.polylines(S,[np.round(p*16).astype(np.int32)],False,float(rng.uniform(.15,.6)),1,cv2.LINE_AA,4)
S*=.55+.45*sm(noise(N,3,40,8),-.6,.9); save('scratch',S)
# dust: soft drifts, specks and fibres. white = dust
d=sm(noise(N,2,9,11)*.6+noise(N,30,200,12)*.5,.1,2.2)*.5+sm(noise(N,120,700,13),1.3,2.6)*.55
F=np.zeros((N,N),np.float32)
for _ in range(1500):
    x,y=rng.integers(0,N,2); r=float(rng.choice([.6,.8,1.1,1.6,2.4],p=[.35,.3,.2,.1,.05])); cv2.circle(F,(int(x*16),int(y*16)),int(r*16),float(rng.uniform(.4,1)),-1,cv2.LINE_AA,4)
for _ in range(120):   # lint
    x,y=rng.uniform(60,N-60,2); t=rng.uniform(0,6.28); k=26; cur=np.cumsum(rng.normal(0,.22,k)); L=rng.uniform(16,70); P=np.stack([x+np.cumsum(np.cos(t+cur))*L/k,y+np.cumsum(np.sin(t+cur))*L/k],1); cv2.polylines(F,[np.round(P*16).astype(np.int32)],False,float(rng.uniform(.5,1)),1,cv2.LINE_AA,4)
save('dust',np.maximum(d,F*.95))
# fingerprints and palm touches, white = grease
G=np.zeros((N,N),np.float32); yy,xx=np.mgrid[-70:71,-52:53].astype(np.float32)
for i in range(46):
    r=np.random.default_rng(100+i); w=r.uniform(26,36); h=w*r.uniform(1.25,1.5); q=(xx/w)**2+(yy/h)**2; m=np.exp(-np.maximum(q-.55,0)*5)*(q<1.6)
    cx,cy=r.normal(0,5),r.uniform(4,16); wob=cv2.GaussianBlur(r.normal(size=xx.shape).astype(np.float32),(0,0),9)*22; R=np.sqrt((xx-cx)**2*1.5+(yy-cy)**2)+wob+np.where(yy<cy,(xx-cx)**2/60,0); rid=.5+.5*np.sin(R*2*np.pi/r.uniform(4.2,5.2)); br=cv2.GaussianBlur(r.normal(size=xx.shape).astype(np.float32),(0,0),3); br=sm(br/br.std(),-1.3,.4); f=m*sm(rid,.25,.75)*br*r.uniform(.35,1)
    M=cv2.getRotationMatrix2D((52,70),r.uniform(-50,50),r.uniform(.85,1.1)); f=cv2.warpAffine(f,M,(105,141)); gx,gy=r.integers(0,N-141,2) if i%3 else (r.integers(300,900),r.integers(300,900)); G[gy:gy+141,gx:gx+105]=np.maximum(G[gy:gy+141,gx:gx+105],f)
smear=noise(N,4,22,21,.5,1.3); G=np.maximum(G,sm(smear,1.5,3.)*.35); save('finger',G)
# concrete, 6 m tile: R height, G roughness, B tone packed as three maps
c=noise(N,1.2,5,31)*.5+noise(N,5,30,32)*.32+noise(N,30,200,33)*.14; st=sm(noise(N,2,8,34)*.7+noise(N,10,60,35)*.35,.5,1.9); pit=sm(noise(N,150,700,36),2.0,3.2); cr=np.exp(-np.abs(noise(N,2.2,6,37)+noise(N,20,80,38)*.08)*38)*sm(noise(N,1.5,5,39),.3,1.1)
tone=.5+c*.11-st*.13-pit*.18-cr*.3; rough=.5+noise(N,1.5,7,40)*.13+noise(N,6,40,41)*.09-st*.10+pit*.3+noise(N,30,160,42,.15,1.)*.05; h=.6-pit*.55-cr*.5+noise(N,60,400,43)*.03
cv2.imwrite(OUT+'concrete.png',(np.clip(np.stack([h,rough,tone],-1),0,1)*255+.5).astype(np.uint8)); print('concrete',os.path.getsize(OUT+'concrete.png')//1024)
# grime running down walls, 8 m tile
g=sm(noise(N,3,60,51,1.,.10),.4,2.6)*.6+sm(noise(N,1.5,6,52),.0,2.)*.4+noise(N,20,150,53)*.05; save('grime',g)
