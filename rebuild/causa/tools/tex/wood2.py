from ptx import *
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
def mix(c,d,m): m=m[...,None]; return c*(1-m)+d*m
n=2048 # painted timber, 4 m along x
big=spec(n,3.0,101,ax=5,ay=.7,hi=40); mid=spec(n,2.4,104,lo=3,hi=120); gr=spec(n,.6,105,lo=240); fine=spec(n,1.2,111,lo=70)
g1=warp(spec(n,2.0,102,ax=24,ay=.6,lo=4,hi=360),big*0,big*14); g2=warp(spec(n,1.3,103,ax=44,ay=.5,lo=60,hi=900),big*0,big*14)
ck=spec(n,1.6,106,ax=30,ay=.8,lo=10,hi=260)+.4*g1; tc=q(ck,.9965); split=ss(tc,tc+.35,ck)
brush=spec(n,1.2,107,ax=34,ay=.9,lo=60,hi=900)
wear=spec(n,2.0,108,ax=2.6,ay=1.,lo=4,hi=220)+.45*g1+.35*big; tw=q(wear,.965); flake=ss(tw,tw+.12,wear); rim=np.clip(blur(flake,3)-flake,0,1)
chalk=ss(-.4,1.9,spec(n,2.7,112,hi=26)+.35*mid)
h=g1*.42+g2*.20+brush*.12+mid*.35-split*9-flake*1.6+gr*.10*flake+fine*.05
paint=mix(np.ones((n,n,3),np.float32)*C('#d86a30'),C('#e98a52'),chalk*.42); paint=mix(paint,C('#c2561f'),ss(.3,2.2,-mid*.6+spec(n,2.9,113,hi=20))*.35); paint*=(1+.022*brush+.018*np.clip(g1,-2,2)+.015*fine)[...,None]; paint=mix(paint,C('#a8481b'),ss(1.2,2.6,-g1)*.22)
wood=C('#9a7c60')*(1+.10*g1+.09*g2)[...,None]; col=mix(paint,wood,flake); col=mix(col,C('#3b2a1e'),split*.8); col*=(1-.25*rim)[...,None]; col*=(.86+.14*cavity(h,(2,6),(.5,.5))[...,None])
save('wood_c.png',np.clip(col,0,1)**(1/2.2)); save('wood_n.png',normal(h,1.)*.5+.5); s1=shade(np.clip(col,0,1),h)**(1/2.2)
n=1024 # gold leaf on stone, 2 m: a skin that follows the stone, not a relief of its own
N=22; yy,xx=np.mgrid[0:n,0:n]; r=np.random.default_rng(7); wx=spec(n,2.6,201,lo=2,hi=40)*2.6; wy=spec(n,2.6,202,lo=2,hi=40)*2.6
u=np.mod(xx+wx,n)*N/n; v=np.mod(yy+wy,n)*N/n; iu=u.astype(int)%N; iv=v.astype(int)%N; fu=u%1; fv=v%1
tone=r.random((N,N))[iv,iu].astype(np.float32); tx=(r.normal(0,1,(N,N))[iv,iu]).astype(np.float32); ty=(r.normal(0,1,(N,N))[iv,iu]).astype(np.float32)
e=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv))*(n/N); lap=ss(2.2,.4,e).astype(np.float32)
m=spec(n,2.6,203,lo=2,hi=90); f=spec(n,1.3,204,lo=40,hi=400); g=spec(n,.4,209,lo=200); wr=1-np.abs(spec(n,2.0,205,lo=8,hi=130)); wr=ss(.93,1.,wr)*ss(-.3,1.2,spec(n,3,206,hi=12))
tr=spec(n,1.9,207,lo=6,hi=300)+.35*m+.8*lap*spec(n,1.4,208,lo=30,hi=260); tt=q(tr,.958); torn=ss(tt,tt+.10,tr); t2=q(tr,.988); deep=ss(t2,t2+.10,tr)
h=m*1.1+f*.16+g*.05+wr*.35-torn*.45-deep*.9; 
gold=mix(np.ones((n,n,3),np.float32)*C('#d3a64b'),C('#e9c579'),tone*.5); gold=mix(gold,C('#b98a35'),ss(.1,2.2,spec(n,2.8,210,hi=20)+.5*f)*.35); gold*=(1+.02*f)[...,None]
bole=mix(np.ones((n,n,3),np.float32)*C('#a4573a'),C('#c9b590'),deep); col=mix(gold,bole,torn); save('gilt_c.png',np.clip(col,0,1)**(1/2.2))
Nn=normal(h,1.); Nn[...,0]+=tx*.018*(1-torn); Nn[...,1]+=ty*.018*(1-torn); Nn/=np.linalg.norm(Nn,axis=-1,keepdims=True); save('gilt_n.png',Nn*.5+.5)
s2=shade(np.clip(col,0,1),h)**(1/2.2); cv2.imwrite('prev.jpg',np.hstack([(s1[:640,:1200,::-1]*255).astype(np.uint8),(s2[:640,:640,::-1]*255).astype(np.uint8)]),[1,90])
