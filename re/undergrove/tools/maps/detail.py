# two small tiles that carry what is finer than a tenth of a millimetre.
# det: skin of the root, 11 mm: wrinkles, threads, scales, dust. rg slope, b colour. fib: threads for the cut face, unrolled: r slope across, g colour, b wet cells
import numpy as np, cv2, os; from scipy import fft as F
def field(n,P):
    px=P/n; fy=F.fftfreq(n,px)[:,None].astype(np.float32); fx=F.rfftfreq(n,px)[None,:].astype(np.float32)
    def noise(lx,ly,seed,slope=1.6,hi=0):
        r=np.random.default_rng(seed); w=r.standard_normal((n,n),dtype=np.float32); q=np.sqrt((fx*lx)**2+(fy*ly)**2); a=1/(1+q**2)**(slope*.75)
        if hi: a=a*(1-np.exp(-(q/hi)**2))
        o=F.irfft2(F.rfft2(w)*a,s=(n,n)).astype(np.float32); o-=o.mean(); return o/o.std()
    blur=lambda a,s:F.irfft2(F.rfft2(a)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),s=(n,n)).astype(np.float32); return px,noise,blur
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); O='/home/claude/work/tex/'
n=1024; P=11.; px,noise,blur=field(n,P); rng=np.random.default_rng(3); SC=16
def lines(k,L,th,seed,wander=.10,vert=False):
    r=np.random.default_rng(seed); im=np.zeros((n,n),np.uint8); wd=noise(3,2,seed+90,1.9)
    for i in range(k):
        l=np.exp(r.uniform(np.log(L[0]),np.log(L[1]))); m=max(5,int(l/.09)); t=np.linspace(0,l,m); x0,y0=r.uniform(0,P,2); w=wd[(int(y0/px))%n,((x0+t)/px).astype(int)%n]*wander; a,b=x0+t,y0+w-w[0]+np.cumsum(r.normal(size=m))*.006; p=np.stack([b,a] if vert else [a,b],1)/px; v=r.uniform(90,255); g=np.sin(np.linspace(0,np.pi,m))**.5
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                q=np.round((p+[ox,oy])*SC).astype(np.int32)
                if q[:,0].max()<0 or q[:,0].min()>n*SC or q[:,1].max()<0 or q[:,1].min()>n*SC: continue
                for s in range(0,m-1,2): cv2.polylines(im,[q[s:s+3]],False,int(v*g[min(m-1,s+1)]),max(1,int(round(th*r.uniform(.8,1.25)/px))),cv2.LINE_AA,4)
    return im.astype(np.float32)/255
a=blur(lines(260,(1.2,7),.030,1,.22),.012); aw=blur(a,.05); b=blur(lines(1500,(.3,2.2),.014,2,.12),.006); c=blur(lines(420,(.6,3.2),.013,4,.05,True),.007)
f1=noise(.085,3.2,10,1.1,.35); f2=noise(.035,1.1,11,1.0,.35); iso=noise(.05,.045,12,.8,.3); fl=noise(.75,.32,13,1.2); flake=sm(.80,.86,fl)*sm(-.6,.6,noise(2.6,2.2,14)); wrk=noise(.55,.13,15,1.3,.35)
H=-.026*a+.020*aw-.0085*b-.0050*c+.0010*f1+.0004*f2+.0013*iso+.0115*flake+.0052*wrk
col=1+.022*f1+.012*f2+.045*iso-.34*np.clip(a*1.3,0,1)-.20*b-.16*c+.13*flake+.030*wrk; ed=np.clip(np.roll(flake,3,0)-flake,0,1); col-=.26*ed
G=np.zeros((n,n),np.float32); cl=np.zeros((n,n),np.float32); al=np.zeros((n,n),np.float32); den=sm(.2,2.2,noise(2.4,2.0,16)+.9*np.clip(aw*2,0,1))
for rad,k in[(.011,9000),(.016,7000),(.024,4200),(.034,1900),(.048,640)]:
    x=rng.integers(0,n,k); y=rng.integers(0,n,k); q=rng.random(k)<den[y,x]*.80+.03; x,y=x[q],y[q]; R=rad/px; K=int(np.ceil(R))+1; yy,xx=np.mgrid[-K:K+1,-K:K+1]; d2=(xx*xx+yy*yy)/(R*R); cap=np.sqrt(np.clip(1-d2,0,1)).astype(np.float32); dsc=np.clip(R+.5-np.hypot(xx,yy),0,1).astype(np.float32); T=rng.choice([.22,.30,.42,.6,1.35,1.7],len(x),p=[.26,.26,.2,.14,.08,.06])
    im=np.zeros((n,n),np.float32); iv=im.copy(); im[y,x]=1; iv[y,x]=T; pad=lambda z:np.pad(z,K,'wrap'); f=lambda z,k_:cv2.filter2D(pad(z),-1,k_)[K:-K,K:-K]; h=np.clip(f(im,cap),0,1); s=f(im,dsc); m=np.clip(s,0,1); G=np.maximum(G,h*rad*.85); cl=cl*(1-m)+f(iv,dsc)/(s+1e-4)*m; al=np.maximum(al,m)
H+=G; col=col*(1-al)+cl*al
dx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*px); dy=(np.roll(H,-1,0)-np.roll(H,1,0))/(2*px); l=np.sqrt(1+dx**2+dy**2); ao=1/(1+np.clip(blur(H,.03)-H,0,None)*3.2/.03)/(1+np.clip(blur(H,.10)-H,0,None)*1.8/.10); print('slope',np.abs(dx).mean(),np.percentile(np.abs(dx),99),'ao',ao.mean(),'col',col.mean(),col.std())
D=np.stack([-dx/l*.5+.5,dy/l*.5+.5,np.clip(col*ao/ao.mean()/col.mean()*.5,0,1)],-1); cv2.imwrite(O+'det.png',(D*255+.5).clip(0,255).astype(np.uint8)[...,::-1])
# threads of the cut face: x across the threads (one tile = 6 mm of arc), y along them (12 mm)
m=512; r=np.random.default_rng(5); ft=F.rfftfreq(m,1/m)[None,:]; fr=F.fftfreq(m,1/m)[:,None]
def th(c,l,seed,s=1.0,hp=1.4): w=np.random.default_rng(seed).standard_normal((m,m)); a=F.irfft2(F.rfft2(w)*(1-np.exp(-(ft/c*hp)**2))/(1+(ft/c)**4+(fr/l)**2)**s,s=(m,m)); return a/a.std()
t1=th(14,2.2,1); t2=th(38,5,2); t3=th(95,12,3,.9); T=.55*t1+.75*t2+.55*t3; T/=T.std(); sl=np.roll(T,-1,1)-np.roll(T,1,1); sl/=np.percentile(np.abs(sl),99.7); iso=F.irfft2(F.rfft2(np.random.default_rng(8).standard_normal((m,m)))*np.exp(-((np.sqrt(ft**2+fr**2)-46)/26)**2),s=(m,m)); iso/=iso.std()
E=np.stack([sl*.5+.5,np.clip(.5+T*.13,0,1),np.clip(.5+iso*.15,0,1)],-1); cv2.imwrite(O+'fib.png',(E*255+.5).clip(0,255).astype(np.uint8)[...,::-1])
nz=np.sqrt(np.clip(1-(D[...,0]*2-1)**2-(D[...,1]*2-1)**2,0,1)); nl=np.clip(-.5*(D[...,0]*2-1)+.6*(D[...,1]*2-1)+.62*nz,0,1); v=np.array([.50,.372,.228])*(D[...,2:3]*2)*(nl[...,None]*1.6+.22); v=np.clip(v/(v+.8)*1.8,0,1)**(1/2.2); cv2.imwrite(O+'det_prev.jpg',np.concatenate([(v*255).astype(np.uint8)[...,::-1],cv2.resize((E*255).astype(np.uint8)[...,::-1],(1024,1024))],1),[cv2.IMWRITE_JPEG_QUALITY,92])
