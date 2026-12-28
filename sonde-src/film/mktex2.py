# linen: crumple (1 m, 16 bit) and weave (120 mm tile); report page and small props
import numpy as np, cv2, os
OUT='/home/claude/work/film/tex/'; rng=np.random.default_rng(21); N=2048
H=np.zeros((N,N),np.float32); px=1.0/N
def folds(n,win,slope,soft):
    for _ in range(n):
        cx,cy=rng.uniform(0,1,2); w=win*rng.uniform(.55,1.5); L=w*rng.uniform(1.2,3.2); a=rng.uniform(0,np.pi); R=min(N//2-1,int(max(w,L)*2.4/px)); xs=np.arange(-R,R+1); X,Y=np.meshgrid(xs,xs); X=X*px; Y=Y*px; u=X*np.cos(a)+Y*np.sin(a); v=-X*np.sin(a)+Y*np.cos(a); u=u+.25*w*np.sin(v/L*2.+rng.uniform(0,6))*rng.uniform(-1,1)
        d=np.sqrt(u*u+(soft)**2)-soft; e=np.clip((1-np.maximum(np.abs(X),np.abs(Y))/(R*px))/.35,0,1); g=np.exp(-(u/w)**2*1.4-(v/L)**2*1.6)*e*e*(3-2*e); h=(w*.55-d)*g*slope*rng.choice([-1,1],p=[.35,.65])*rng.uniform(.4,1.2)
        ix=(xs+int(cx*N))%N; iy=(xs+int(cy*N))%N; H[np.ix_(iy,ix)]+=h.astype(np.float32)
folds(46,.16,.050,.004); folds(330,.052,.075,.0014); folds(1500,.019,.085,.0007)
H-=H.mean(); print('crumple mm std',H.std()*1000,'range',H.min()*1000,H.max()*1000); s=(H/.044+.5); cv2.imwrite(OUT+'crumple.png',(np.clip(s,0,1)*65535).astype(np.uint16))
# plain weave with uneven threads
P=10; T=N//P//2*2; P=N/T; yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
def wob(k,amp):
    r=rng.normal(size=(T,48)).astype(np.float32); r=np.concatenate([r,r[:,:1]],1); t=np.linspace(0,48,N,endpoint=False); i=t.astype(int); f=t-i; f=f*f*(3-2*f); return (r[:,i]*(1-f)+r[:,i+1]*f)*amp
ow,wt=wob(0,.10),1+wob(1,.17)+np.clip(wob(2,.5)-.75,0,None); oh,ht=wob(3,.10),1+wob(4,.17)+np.clip(wob(5,.5)-.75,0,None)
ix=(xx/P).astype(int)%T; iy=(yy/P).astype(int)%T; col=np.arange(N)
u=(xx/P)%1-.5-ow[ix,yy.astype(int)]; v=(yy/P)%1-.5-oh[iy,xx.astype(int)]; a=np.clip(1-(u/(.47*wt[ix,yy.astype(int)]))**2,0,1)**.5; b=np.clip(1-(v/(.47*ht[iy,xx.astype(int)]))**2,0,1)**.5
over=np.cos(np.pi*(yy/P-.5))*np.where(ix%2,1,-1); ova=.5+.5*over; ovb=.5+.5*np.cos(np.pi*(xx/P-.5))*np.where(iy%2,-1,1)
hA=a*(.35+.65*ova); hB=b*(.35+.65*ovb); h=np.maximum(hA,hB); tone=np.where(hA>hB,rng.normal(0,1,T)[ix],rng.normal(0,1,T)[iy])*.10+.5+rng.normal(0,.05,(N,N)); fib=cv2.GaussianBlur(rng.normal(size=(N,N)).astype(np.float32),(0,0),1.1); h=h+fib/fib.std()*.05
cv2.imwrite(OUT+'weave.png',(np.clip(np.stack([np.zeros_like(h),tone,h*.9],-1),0,1)*255).astype(np.uint8)); print('weave',os.path.getsize(OUT+'weave.png')//1024,'KB')
gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8/px; gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8/px; n=np.stack([-gx,-gy,np.ones_like(gx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); L=np.array([.75,.45,.48]); L/=np.linalg.norm(L); cv2.imwrite('/home/claude/work/shots/fin/crumple.jpg',cv2.resize((np.clip(n@L,0,1)*255).astype(np.uint8),(900,900),interpolation=cv2.INTER_AREA))
cv2.imwrite('/home/claude/work/shots/fin/weave.jpg',cv2.resize((np.clip(h,0,1)*255).astype(np.uint8)[:300,:300],(900,900)))
