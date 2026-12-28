from ptx import *
n=1024 # 2 m, 2 mm per texel: vermiculated relief, worm tracks cut around flat ridges
a=spec(n,1.2,31,lo=8,hi=60); v=spec(n,2.6,33,hi=9)
for i in range(70): a=np.tanh(2.6*(blur(a,6.2)-blur(a,11.5))*6+.18+.05*v)
a=blur(a,1.4); a=warp(a,spec(n,2.2,34,lo=6,hi=60)*2.2,spec(n,2.2,35,lo=6,hi=60)*2.2)
ridge=ss(-.35,.32,a)
np.save('verm_m.npy',ridge.astype(np.float32))
f=spec(n,1.5,36,lo=20); g=spec(n,.6,37,lo=100); m=spec(n,2.4,38,lo=3,hi=80)
peck=spec(n,1.1,39,lo=36,hi=190)
h=ridge*19+ (1-ridge)*(peck*1.7+m*1.2)+ridge*(f*.55+m*.6)+g*.2
h-=ss(1.6,2.4,spec(n,1.6,40,lo=18,hi=300))*6*ridge
np.save('verm_h.npy',h.astype(np.float32))
save('verm_n.png',normal(h,1.)*.5+.5); hh=(h-h.min())/(h.max()-h.min()); save('verm_h.png',hh); print('verm range',h.min(),h.max())
al=np.ones((n,n,3),np.float32)*np.array([.70,.63,.51])*(.80+.2*ridge[...,None]); s=shade(al,h)**(1/2.2); cv2.imwrite('verm_s.jpg',(s[...,::-1]*255).astype(np.uint8),[1,88])
# raw broken rock, 4 m
n=2048
w1,i1=worley(512,46,41,k=2); w1=cv2.resize(w1,(n,n),interpolation=cv2.INTER_CUBIC)*4
r=np.random.default_rng(42); big=spec(n,3.0,43,hi=30); mid=spec(n,2.3,44,lo=6,hi=260); fine=spec(n,1.6,45,lo=60); gr=spec(n,.7,46,lo=260)
def facets(cnt,seed,amp,wob):
    r=np.random.default_rng(seed); p=r.random((cnt,2))*512; g=r.normal(0,1,(cnt,2)); o=r.normal(0,1,cnt)
    from scipy.spatial import cKDTree
    t=cKDTree(p,boxsize=512); yy,xx=np.mgrid[0:512,0:512].astype(np.float32)
    wx=cv2.resize(spec(n,2.6,seed+1,lo=2,hi=40),(512,512))*wob; wy=cv2.resize(spec(n,2.6,seed+2,lo=2,hi=40),(512,512))*wob
    d,i=t.query(np.stack([np.mod(xx+wx+.5,512).ravel(),np.mod(yy+wy+.5,512).ravel()],-1),workers=2); i=i.reshape(512,512)
    dx=((xx-p[i,0]+256)%512)-256; dy=((yy-p[i,1]+256)%512)-256
    f=(dx*g[i,0]+dy*g[i,1])/(512/np.sqrt(cnt))+o[i]*.35; return cv2.resize(f.astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*amp
F=facets(60,50,20,7)+facets(420,60,9,4)+facets(2600,70,3.6,2)
F=blur(F,1.6)
st=spec(n,2.4,47,ax=4.5,ay=.7,lo=3,hi=300); st=warp(st,big*12,mid*9)
h=F+big*9+mid*2.4+st*2.3+fine*.9+gr*.25; np.save('rock_h.npy',h.astype(np.float32))
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
cav=cavity(h,(3,10,34),(.5,.55,.5)); m1=ss(-1.3,1.5,mid*.5+st*.6+big*.4)[...,None]; col=C('#b7a88d')*(1-m1)+C('#d8ccb5')*m1
m3=(ss(.3,2.2,st+spec(n,2.7,48,hi=40)*.6)*.6)[...,None]; col=col*(1-m3)+C('#bd9360')*m3; col*=1+.05*fine[...,None]+.05*gr[...,None]; col*=(.55+.45*cav[...,None])
alb=np.clip(col,0,1)**(1/2.2); save('rock_c.png',alb); save('rock_n.png',normal(h,1.)*.5+.5); hh=(h-q(h,.002))/(q(h,.998)-q(h,.002)); save('rock_h.png',hh); print('rock range',q(h,.002),q(h,.998))
s=shade(alb**2.2,h)**(1/2.2); cv2.imwrite('rock_s.jpg',cv2.resize((s[...,::-1]*255).astype(np.uint8),(1400,1400),interpolation=cv2.INTER_AREA)[:900],[1,86])
