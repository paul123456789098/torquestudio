from ptx import *
import time; t=time.time(); n=2048 # 4 m, 2 mm per texel. heights in texels
big=spec(n,3.2,1,hi=24); mid=spec(n,2.6,2,lo=4,hi=160); fine=spec(n,1.5,3,lo=40); grain=spec(n,.55,4,lo=200)
strata=spec(n,2.6,5,ax=5.5,ay=.62,lo=2,hi=400); strata=warp(strata,big*10,mid*7)
# pits: stretched along the bed, clustered by strata
a=spec(n,1.7,6,ax=1.9,ay=.8,lo=16,hi=420)+.55*strata+.35*mid; th=q(a,.965); pit=ss(th,th+.55,a)
b=spec(n,1.0,7,lo=70,hi=700)+.35*strata; tb=q(b,.985); pin=ss(tb,tb+.45,b)
c=spec(n,2.0,8,ax=2.6,ay=.7,lo=7,hi=170)+.8*strata; tc=q(c,.988); vug=ss(tc,tc+.5,c)
# tooled finish: short chisel strokes, a hand's width long
r=np.random.default_rng(9); K=[]
for i in range(48):
    L=r.uniform(46,92); w=r.uniform(3.0,5.6); an=np.deg2rad(r.normal(74,9)); s=int(L*1.3)|1; yy,xx=np.mgrid[0:s,0:s].astype(np.float32)-s/2; u=xx*np.cos(an)+yy*np.sin(an); v=-xx*np.sin(an)+yy*np.cos(an)
    K.append((np.exp(-(v/w)**2)*(1-ss(L*.34,L*.5,np.abs(u)))*(.55+.45*ss(-L*.5,L*.5,u))).astype(np.float32))
pts=[(x*n/92+r.uniform(-9,9),y*n/40+r.uniform(-14,14)) for y in range(40) for x in range(92)]
tool=stamp(n,pts,lambda p:(p[0],p[1],K[r.integers(48)]*r.uniform(.35,1.)))
tool=warp(tool,mid*2.2,fine*.8)*ss(-1.6,.9,mid+.5*big)
vein=1-np.abs(warp(spec(n,2.7,11,lo=2,hi=90),mid*12,big*10)); vein=ss(.965,1.,vein)*ss(.1,1.2,spec(n,3,12,hi=10))
h=big*3.0+mid*1.5+strata*.75+fine*.42+grain*.17-tool*2.7-pit*7.5-pin*3.2-vug*17+vein*.5
np.save('lime_h.npy',h.astype(np.float32))
cav=cavity(h,(2,6,18,50),(.45,.55,.5,.35)); hole=np.clip(pit*.75+vug+pin*.45,0,1)
# colour: warm ivory with cool and ochre drift
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
base=C('#ddd2bd'); cool=C('#d3cdc1'); och=C('#cfae7c'); lite=C('#ece5d6'); dirt=C('#7c6a52'); rust=C('#b07a44')
m1=ss(-1.4,1.6,big*.7+strata*.5)[...,None]; col=base*(1-m1)+lite*m1
m2=ss(.2,2.2,spec(n,3,21,hi=20)+.4*mid)[...,None]; col=col*(1-m2*.6)+cool*m2*.6
m3=(ss(.5,2.3,strata*.9+spec(n,2.8,22,hi=30)*.6)*.55)[...,None]; col=col*(1-m3)+och*m3
m4=(ss(1.9,3.2,spec(n,2.4,23,lo=3,hi=90)+.5*strata)*.5)[...,None]; col=col*(1-m4)+rust*m4
col=col*(1+.035*fine[...,None]+.05*grain[...,None]); col=col*(1-tool[...,None]*.05)+vein[...,None]*.05
col=col*(1-hole[...,None]*.62)+dirt*hole[...,None]*.30; col*= (.72+.28*cav[...,None])
alb=np.clip(col,0,1)**(1/2.2); N=normal(h,1.0)
save('lime_c.png',alb); save('lime_n.png',N*.5+.5); hh=(h-q(h,.002))/(q(h,.998)-q(h,.002)); save('lime_h.png',hh)
print('range',q(h,.002),q(h,.998),'mean',alb.reshape(-1,3).mean(0),time.time()-t)
s=shade(alb**2.2,h)**(1/2.2); cv2.imwrite('lime_s.jpg',(s[:1100,:1500,::-1]*255).astype(np.uint8),[1,88]); cv2.imwrite('lime_t.jpg',cv2.resize(np.tile((s[...,::-1]*255).astype(np.uint8),(2,3,1)),(1536,1024),interpolation=cv2.INTER_AREA),[1,88])
