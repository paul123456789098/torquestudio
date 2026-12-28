from ptx import *
import time; t=time.time()
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
def mix(c,d,m): m=m[...,None]; return c*(1-m)+d*m
# the coin: blue quartzite, honed. unique, 2.8 m across
n=1536; A=-.52
big=spec(n,3.3,301,hi=8); mid=spec(n,2.5,302,lo=3,hi=90); gr=spec(n,.3,303,lo=280); fine=spec(n,1.2,304,lo=70)
def st(seed,ax,ay,beta,lo,hi,w=22): return warp(spec(n,beta,seed,ax=ax,ay=ay,lo=lo,hi=hi,ang=A),big*w,mid*7+big*w*.6)
s1=st(320,7,.8,2.6,2,90); s2=st(321,14,.7,1.9,8,420,20); s3=st(322,30,.6,1.3,30,760,18)
v=1-np.abs(st(323,6,.8,2.5,3,60)); vein=ss(.955,1.,v)*ss(-.2,1.2,s1); v2=1-np.abs(st(324,10,.7,2.2,5,160)); vf=ss(.965,1.,v2)*ss(.1,1.3,s2+.4*s1); v3=1-np.abs(st(325,7,.8,2.4,4,70)); seam=ss(.988,1.,v3)*ss(.9,1.8,spec(n,3,326,hi=7)+.4*s1)
a0=C('#a6caf6'); d0=C('#7fabe6'); l0=C('#c9defa'); t0=C('#93c0e6'); w0=C('#f1f5fb'); r0=C('#b9936c')
col=mix(np.ones((n,n,3),np.float32)*a0,d0,ss(-.2,2.0,s1*.8+s2*.55)*.62); col=mix(col,l0,ss(.0,2.1,-s1*.75+s2*.5-s3*.25)*.70); col=mix(col,t0,ss(.6,2.4,s2-.4*s1)*.45); col=mix(col,w0,np.clip(vein*.62+vf*.32,0,.8)); col=mix(col,r0,seam*.40)
_,ix=worley(n//2,26000,311); r=np.random.default_rng(312); cr=blur(cv2.resize(r.normal(0,1,26000)[ix].astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC),.8)
col*=(1+.030*cr+.045*gr+.020*fine+.022*s3)[...,None]
p=spec(n,1.5,313,ax=3,ay=.8,lo=24,hi=480,ang=A)+.35*s2; tp=q(p,.9955); pt=ss(tp,tp+.45,p); col=mix(col,C('#5f80ae'),pt*.28)
h=big*1.1+mid*.16+cr*.07+gr*.07+fine*.06+s3*.05-pt*1.2-seam*.4; save('azul_c.png',np.clip(col,0,1)**(1/2.2)); save('azul_n.png',normal(h,1.)*.5+.5)
s=shade(np.clip(col,0,1),h)**(1/2.2); cv2.imwrite('azul_s.jpg',cv2.resize((s[...,::-1]*255).astype(np.uint8),(1000,1000),interpolation=cv2.INTER_AREA),[1,90]); print(time.time()-t)
