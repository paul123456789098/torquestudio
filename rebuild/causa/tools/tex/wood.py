from ptx import *
C=lambda s: np.array([int(s[i:i+2],16)/255 for i in (1,3,5)],np.float32)**2.2
n=2048 # painted timber: 4 m along x, 2 mm per texel, square so it tiles both ways
big=spec(n,3.0,101,ax=7,ay=.7,hi=60); g1=spec(n,1.9,102,ax=26,ay=.55,lo=6,hi=700); g1=warp(g1,big*0,big*9); g2=spec(n,1.2,103,ax=40,ay=.5,lo=60); mid=spec(n,2.4,104,lo=3,hi=120); gr=spec(n,.6,105,lo=240)
rings=np.sin((np.mgrid[0:n,0:n][0]/n*2*np.pi*11+big*2.2+mid*.35).astype(np.float32)); 
# checks: long splits that follow the grain
ck=spec(n,1.6,106,ax=22,ay=.8,lo=10,hi=300)+.5*g1; tc=q(ck,.991); split=ss(tc,tc+.5,ck)
fib=g1*.75+g2*.45+rings*.5
brush=spec(n,1.4,107,ax=30,ay=.9,lo=30,hi=600)
wear=ss(1.35,2.5,spec(n,2.0,108,ax=3.2,ay=1.,lo=4,hi=200)+.55*fib+.35*big); flake=ss(.45,.62,wear)
h=fib*1.0+brush*.35+mid*.6-split*11-flake*1.7+gr*.12*flake; np.save('wood_h.npy',h.astype(np.float32))
paint=C('#dc6f33')*(1-ss(-1.2,1.6,mid*.6+big*.5)[...,None]*.16)+C('#ee8a4a')*(ss(.2,2.0,spec(n,2.8,109,hi=30))[...,None]*.13); paint=paint*(1+.045*brush[...,None]+.05*np.clip(fib,-2,2)[...,None]); paint*=np.where(True,1-.18*ss(-.6,-2.2,fib),1)[...,None]
wood=C('#8d6d50')*(1+.16*fib[...,None]); wood=wood*(1-ss(.2,1.8,g2)[...,None]*.18)
col=paint*(1-flake[...,None])+wood*flake[...,None]; col=col*(1-split[...,None]*.8); col*=(.78+.22*cavity(h,(2,6),(.5,.5))[...,None])
alb=np.clip(col,0,1)**(1/2.2); rough=np.clip(.36+.09*brush+.05*mid+.42*flake+.3*split,.2,.95)
save('wood_c.png',alb); save('wood_n.png',normal(h,.8)*.5+.5); save('wood_r.png',rough)
s=shade(alb**2.2,h)**(1/2.2); cv2.imwrite('wood_s.jpg',(s[:560,:1500,::-1]*255).astype(np.uint8),[1,88])
# gilding over stone: square leaves, laps, tears, worn arrises
n=1024 # 2 m
L=n//24; yy,xx=np.mgrid[0:n,0:n]; r=np.random.default_rng(7); wx=spec(n,2.4,201,lo=3,hi=60)*2.2; wy=spec(n,2.4,202,lo=3,hi=60)*2.2
u=np.mod(xx+wx,n); v=np.mod(yy+wy,n); iu=(u//(n/24)).astype(int)%24; iv=(v//(n/24)).astype(int)%24; fu=(u/(n/24))%1; fv=(v/(n/24))%1
tone=r.random((24,24))[iv,iu].astype(np.float32); tilt=(r.normal(0,1,(24,24))[iv,iu]*(fu-.5)+r.normal(0,1,(24,24))[iv,iu]*(fv-.5)).astype(np.float32)
lap=np.exp(-((np.minimum(fu,1-fu)*(n/24))/1.7)**2)+np.exp(-((np.minimum(fv,1-fv)*(n/24))/1.7)**2); lap=np.clip(lap,0,1).astype(np.float32)
m=spec(n,2.2,203,lo=3,hi=200); f=spec(n,1.4,204,lo=30); cr=1-np.abs(spec(n,2.0,205,lo=6,hi=160)); crack=ss(.972,1.,cr)*ss(-.2,1.,spec(n,3,206,hi=14))
torn=ss(1.75,2.05,spec(n,1.9,207,lo=5,hi=300)+.35*m+.5*lap*spec(n,1.6,208,lo=20,hi=200)); bare=np.clip(torn+crack*.9,0,1)
h=m*1.3+f*.35+tilt*1.0+lap*1.0-bare*1.6; np.save('gilt_h.npy',h.astype(np.float32))
g=C('#d2a44a')*(1-tone[...,None]*.22)+C('#f0cf83')*(tone[...,None]*.16); g=g*(1+.05*f[...,None]); st=C('#b0573a')*.7+C('#c9b48d')*.3; st=st*(1+.1*f[...,None]); b2=ss(2.3,2.6,spec(n,1.9,207,lo=5,hi=300)+.35*m)[...,None]; st=st*(1-b2)+C('#cdbd9d')*b2
col=g*(1-bare[...,None])+st*bare[...,None]; save('gilt_c.png',np.clip(col,0,1)**(1/2.2)); save('gilt_n.png',normal(h,.9)*.5+.5); rr=np.clip(.30+.10*tone+.06*m+.18*lap,.16,.7)*(1-bare)+.85*bare; save('gilt_r.png',rr); save('gilt_m.png',1-bare)
s=shade(np.clip(col,0,1),h)**(1/2.2); cv2.imwrite('gilt_s.jpg',(s[...,::-1]*255).astype(np.uint8)[:560],[1,88])
# calm sea: tileable wave field
n=1024
def sea(seed,w,lo,hi):
    r=np.random.default_rng(seed); W=np.fft.fft2(r.standard_normal((n,n))); fy=np.fft.fftfreq(n)[:,None]*n; fx=np.fft.fftfreq(n)[None,:]*n; k=np.sqrt(fx*fx+fy*fy); k0=np.where(k==0,1,k); d=np.abs(fx*np.cos(w)+fy*np.sin(w))/k0
    P=np.exp(-(lo/k0)**2)*k0**-3.7*np.exp(-(k0/hi)**2)*(.18+d**4); P[0,0]=0; o=np.fft.ifft2(W*np.sqrt(P)).real; return (o/o.std()).astype(np.float32)
h=sea(301,.35,5,220)*2.2+sea(302,1.3,14,300)*.8+sea(303,2.2,40,380)*.28; save('sea_n.png',normal(h,1.)*.5+.5); hh=(h-h.min())/(h.max()-h.min()); save('sea_h.png',hh)
print('ok')
