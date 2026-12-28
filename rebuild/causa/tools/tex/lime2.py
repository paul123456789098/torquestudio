from ptx import *
import time; t=time.time(); n=2048 # 4 m, 2 mm per texel: honed travertine-like limestone
big=spec(n,3.2,1,hi=18); mid=spec(n,2.6,2,lo=4,hi=160); fine=spec(n,1.3,3,lo=90); grain=spec(n,.45,4,lo=260)
strata=spec(n,2.4,5,ax=8.5,ay=.7,lo=2,hi=420); strata=warp(strata,big*8,mid*4); str2=spec(n,1.7,55,ax=16,ay=.8,lo=10,hi=700); str2=warp(str2,big*6,mid*5+big*7)
zone=ss(-.3,1.7,strata*.8+spec(n,2.9,56,hi=9)*.6) # where the bed is open
a=spec(n,1.6,6,ax=2.6,ay=.8,lo=14,hi=520)+.75*str2+.8*zone; th=q(a,.972); pit=ss(th,th+.45,a)
b=spec(n,.9,7,lo=90,hi=800)+.6*zone; tb=q(b,.988); pin=ss(tb,tb+.4,b)
c=spec(n,2.0,8,ax=3.4,ay=.75,lo=7,hi=210)+1.3*zone+.3*str2; tc=q(c,.9915); vug=ss(tc,tc+.42,c)
# drag marks of a toothed scraper: long, faint, in patches
def comb(seed,ang,p):
    g=spec(n,1.0,seed,ax=22,ay=.55,lo=40,hi=900,ang=ang); return g*ss(p,p+1.2,spec(n,3,seed+1,hi=11))
cmb=comb(60,1.42,-.4)+comb(62,.55,.3)*.8+comb(64,-1.1,.7)*.7
dent=stamp(n,list(range(520)),(lambda r:(lambda i:(r.random()*n,r.random()*n,(lambda s:(np.exp(-((np.mgrid[0:s*6+1,0:s*6+1][0]-s*3)**2*1.6+(np.mgrid[0:s*6+1,0:s*6+1][1]-s*3)**2)/(2.*s*s)))*r.uniform(.3,1))(int(r.integers(2,6))).astype(np.float32))))(np.random.default_rng(66)))
h=big*2.2+mid*.42+strata*.32+cmb*.20+fine*.16+grain*.13-pit*5.2-pin*2.2-vug*16-dent*1.5
np.save('lime_h.npy',h.astype(np.float32)); cav=cavity(h,(2,6,16),(.45,.55,.5)); hole=np.clip(pit*.6+vug+pin*.35,0,1)
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
base=C('#dcd2c0'); lite=C('#ebe5d9'); cool=C('#cfcac0'); och=C('#d3b589'); dirt=C('#8a7860'); rust=C('#b98a58')
def mix(c,d,m): m=m[...,None]; return c*(1-m)+d*m
col=mix(np.ones((n,n,3),np.float32)*base,lite,ss(-1.2,1.7,big*.6+str2*.55)*.9); col=mix(col,cool,ss(.1,2.,spec(n,3,21,hi=22)+.5*mid)*.55); col=mix(col,och,ss(.5,2.4,strata*.7+str2*.5+spec(n,2.8,22,hi=30)*.5)*.48); col=mix(col,rust,ss(2.0,3.1,str2+.4*spec(n,2.4,23,lo=3,hi=90))*.35)
clot=ss(.7,2.3,spec(n,1.6,70,lo=16,hi=130)+.3*mid); col=col*(1+clot[...,None]*.055-.03) # pale clots and fossils
col*=(1+.022*fine+.050*grain+.018*cmb)[...,None]; col=mix(col,dirt,np.clip(hole*.72+pin*.2,0,.8)); col*=(.80+.20*cav[...,None])
alb=np.clip(col,0,1)**(1/2.2); save('lime_c.png',alb); save('lime_n.png',normal(h,1.)*.5+.5); print('range',q(h,.002),q(h,.998),alb.reshape(-1,3).mean(0),time.time()-t)
s=shade(alb**2.2,h)**(1/2.2); cv2.imwrite('lime_s.jpg',(s[:760,:1500,::-1]*255).astype(np.uint8),[1,88]); cv2.imwrite('lime_t.jpg',cv2.resize(np.tile((s[...,::-1]*255).astype(np.uint8),(1,2,1)),(1400,700),interpolation=cv2.INTER_AREA),[1,88])
