# chicory taproot skin, 100 x 120 mm, unrolled and periodic both ways: creases, cork, rootlets, dust. relief first, everything else is read off it
import numpy as np, cv2, sys, os, time
from scipy import fft as F
T0=time.time(); log=lambda *a:print('[%.1f]'%(time.time()-T0),*a,flush=True)
S=float(os.environ.get('S','1')); W,Hh=100.,120.; nx=int(round(3072*S)); ny=int(round(nx*1.2)); px=W/nx; rng=np.random.default_rng(21)
fy=F.fftfreq(ny,px)[:,None].astype(np.float32); fx=F.rfftfreq(nx,px)[None,:].astype(np.float32)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(lx,ly,seed,slope=1.6,lo=0.0):
    """periodic noise, lx / ly = biggest feature in mm across and along, slope = how fast finer features die away"""
    r=np.random.default_rng(seed); w=r.standard_normal((ny,nx),dtype=np.float32); q=np.sqrt((fx*lx)**2+(fy*ly)**2); amp=1/(1+q**2)**(slope*.75); 
    if lo: amp=amp*(1-np.exp(-(q/lo)**2))
    a=F.irfft2(F.rfft2(w,workers=2)*amp,s=(ny,nx),workers=2).astype(np.float32); a-=a.mean(); return a/a.std()
def blur(a,s): # sigma in mm, periodic
    if s/px<.35: return a
    return F.irfft2(F.rfft2(a,workers=2)*np.exp(-2*(np.pi*s)**2*(fx**2+fy**2)),s=(ny,nx),workers=2).astype(np.float32)
SH=4; SC=1<<SH
def poly(im,p,v,th):
    for ox in(-nx,0,nx):
        for oy in(-ny,0,ny):
            q=p+np.array([ox,oy]); 
            if q[:,0].max()<-9 or q[:,0].min()>nx+9 or q[:,1].max()<-9 or q[:,1].min()>ny+9: continue
            cv2.polylines(im,[np.round(q*SC).astype(np.int32)],False,int(v),max(1,int(round(th))),cv2.LINE_AA,SH)
wand=noise(26,16,1,1.9)*1.0; wand2=noise(6,4,2,1.7)*.30
def at(f,x,y): return f[(np.round(y/px).astype(int))%ny,(np.round(x/px).astype(int))%nx]
def creases(n,L,th,vmin=90,follow=1.0,jit=.10,seed=5):
    """lines that run round the root and share the same slow wander, so neighbours never cross"""
    r=np.random.default_rng(seed); im=np.zeros((ny,nx),np.uint8)
    for i in range(n):
        l=np.exp(r.uniform(np.log(L[0]),np.log(L[1]))); m=max(6,int(l/.22)); x=r.uniform(0,W)+np.linspace(0,l,m); y0=r.uniform(0,Hh); tilt=r.normal()*.06; y=y0+tilt*(x-x[0])+follow*(at(wand,x,np.full(m,y0))-at(wand,x[:1],np.full(1,y0)))+at(wand2,x,np.full(m,y0+3.3))+np.cumsum(r.normal(size=m))*jit*.05
        k=np.sin(np.linspace(0,np.pi,m))**.6; seg=max(2,m//14); v0=r.uniform(vmin,255)
        for s in range(0,m-1,seg): e=min(m,s+seg+1); c=k[(s+e)//2] if (s+e)//2<m else 0; poly(im,np.stack([x[s:e],y[s:e]],1)/px,v0*c,max(1,th*r.uniform(.7,1.4)*c/px))
    return im.astype(np.float32)/255
major=creases(95,(14,62),.20,150,seed=5); mid=creases(1100,(2.5,20),.075,90,seed=6); fine=creases(9000,(.5,5.5),.02,60,seed=7); log('creases')
Mj=blur(major,.07); Mjw=blur(major,.45); Md=blur(mid,.03); Mdw=blur(mid,.18); Fi=fine
patch1=sm(-.6,.9,noise(16,13,11)); patch2=sm(-.8,.7,noise(9,12,12))
H=.30*noise(24,20,20,2.2)+.085*noise(7,5,21,1.9); lump=blur(noise(5.5,2.0,22,1.7),.15)*.030
H+=lump*patch1; H+=-.21*Mj*(.25+.75*patch1)+.17*np.clip(Mjw,0,.5)*(1-np.clip(Mj*1.6,0,1)); H+=-.062*Md*(.25+.75*patch2)+.040*Mdw*(1-np.clip(Md*1.5,0,1)); H+=-.006*Fi
fib=noise(.16,5.5,23,1.2); fib2=noise(.07,2.2,24,1.0); H+=0*fib
# cork that lifts in thin scales: sharp lower lips
c0=noise(2.6,1.0,30,1.25); cp=sm(-.2,.9,noise(11,9,31)); flake=sm(.55,.62,c0)*cp; flake2=sm(.75,.80,noise(1.1,.45,32,1.2))*sm(.0,1.,noise(8,10,33)); H+=.030*flake*(1+.5*np.clip(c0-.6,0,1))+.016*flake2
micro=noise(.09,.07,34,.9); H+=0*micro
# lenticels: short corky dashes, darker inside, with a pale lip
len_=np.zeros((ny,nx),np.uint8); r=np.random.default_rng(8)
for i in range(420): l=r.uniform(.5,3.0); x=r.uniform(0,W); y=r.uniform(0,Hh); m=8; xs=x+np.linspace(0,l,m); poly(len_,np.stack([xs,y+.05*np.sin(np.linspace(0,3,m)+i)],1)/px,r.uniform(110,255),max(1,r.uniform(.07,.17)/px))
ln=blur(len_.astype(np.float32)/255,.035); lnw=blur(len_.astype(np.float32)/255,.14); H+=.060*np.clip(lnw*1.6-ln*1.5,-.5,1); log('relief')
# colour, linear light
mix=lambda a,b,t:a+(np.asarray(b,np.float32)-a)*t[...,None]
C=np.empty((ny,nx,3),np.float32); C[:]=(.590,.455,.292); st=noise(15,10,40,1.5); w2=noise(5,6,41,1.4)
C=mix(C,(.430,.292,.165),sm(-.3,1.6,st)*.78); C=mix(C,(.715,.595,.425),sm(.2,1.8,-st+.6*lump/.03)*.78); C*= (1+.055*w2+.030*fib)[...,None]
C=mix(C,(.40,.235,.120),sm(.4,1.6,noise(3.2,2.4,42,1.3))*.30)
C=mix(C,(.66,.545,.385),flake*.42); edge=np.clip(np.roll(flake,int(round(.05/px)),0)-flake,0,1); C*=(1-.42*edge)[...,None]; C=mix(C,(.64,.52,.36),flake2*.30)
C=mix(C,(.150,.086,.044),np.clip(Mj*1.4,0,1)*(.34+.52*patch1)); C=mix(C,(.215,.130,.068),np.clip(Md*1.3,0,1)*(.20+.55*patch2)); C=mix(C,(.30,.19,.10),Fi*.22); C=mix(C,(.22,.13,.07),np.clip(ln*1.3,0,1)*.7); C=mix(C,(.62,.49,.33),np.clip(lnw*1.6-ln*1.4,0,1)*.5)
# soil left behind: a thin film in the hollows, then grains
hol=sm(-.02,.16,blur(H,1.1)-H+.25*Mj+.12*Md); film=np.clip(sm(.55,1.8,noise(13,9,50,1.6)+1.5*hol)*.90,0,1); film*= .45+.55*sm(-.6,.9,noise(.7,.5,51,1.1)); C=mix(C,(.088,.052,.028),film*.78); H+=.016*film*(1+.5*noise(.30,.26,52,1.3)); log('film')
G=np.zeros((ny,nx),np.float32); GC=np.zeros((ny,nx,3),np.float32); GA=np.zeros((ny,nx),np.float32)
pal=np.array([(.050,.030,.017),(.036,.022,.013),(.064,.039,.021),(.085,.052,.029),(.110,.066,.036),(.135,.085,.050),(.30,.25,.19),(.42,.37,.30)],np.float32); pp=np.array([.22,.2,.18,.14,.1,.07,.055,.035])
dens=np.clip(.10+film*1.15+.5*np.clip(Mj,0,1),0,1.2); wx=noise(.30,.30,60,1.1)*.022/px; wy=noise(.30,.30,61,1.1)*.022/px
for rad,n in[(.050,46000),(.068,27000),(.095,11000),(.14,4200),(.21,1500),(.32,420),(.50,90)]:
    n=int(n); x=rng.integers(0,nx,n); y=rng.integers(0,ny,n); k=rng.random(n)<dens[y,x]*(1 if rad<.2 else .75); x,y=x[k],y[k]; R=max(.75,rad/px); K=int(np.ceil(R))+1; yy,xx=np.mgrid[-K:K+1,-K:K+1]; d2=(xx*xx+yy*yy)/(R*R); cap=np.sqrt(np.clip(1-d2,0,1)).astype(np.float32); dsc=np.clip((R+.5-np.hypot(xx,yy)),0,1).astype(np.float32)
    im=np.zeros((ny,nx),np.float32); im[y,x]=1; h=cv2.filter2D(im,-1,cap,borderType=cv2.BORDER_CONSTANT); a=np.clip(cv2.filter2D(im,-1,dsc,borderType=cv2.BORDER_CONSTANT),0,1); c=pal[rng.choice(len(pal),len(x),p=pp/pp.sum())]*rng.uniform(.7,1.35,(len(x),1)); cc=[]
    s=cv2.filter2D(im,-1,dsc,borderType=cv2.BORDER_CONSTANT)+1e-4
    for q in range(3): i3=np.zeros((ny,nx),np.float32); i3[y,x]=c[:,q]; cc.append(cv2.filter2D(i3,-1,dsc,borderType=cv2.BORDER_CONSTANT)/s)
    G=np.maximum(G,np.clip(h,0,1)*rad*.95); GC=GC*(1-a[...,None])+np.stack(cc,-1)*a[...,None]; GA=np.maximum(GA,a)
gx,gy=np.meshgrid(np.arange(nx,dtype=np.float32),np.arange(ny,dtype=np.float32)); mp=lambda a:cv2.remap(a,gx+wx,gy+wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); G,GA,GC=mp(G),mp(GA),mp(GC); H=H+G; gm=np.clip(GA,0,1); C=C*(1-gm[...,None])+GC*gm[...,None]; log('grains')
# rootlets lying against the skin
rt=np.zeros((ny,nx),np.uint8); rc=np.zeros((ny,nx),np.uint8); r=np.random.default_rng(14)
for i in range(84):
    l=np.exp(r.uniform(np.log(3),np.log(22))); m=int(l/.2); a=r.normal(np.pi/2,.75); da=0; x,y=r.uniform(0,W),r.uniform(0,Hh); p=[]
    for k in range(m): da=da*.90+r.normal()*.055; a+=da*.5+(np.pi/2-a)*.016; x+=np.cos(a)*.2; y+=np.sin(a)*.2; p.append((x,y))
    p=np.array(p)/px; w=r.choice([.045,.07,.11,.17],p=[.42,.34,.18,.06]); sg=max(3,m//6)
    for s in range(0,m-1,sg): e=min(m,s+sg+1); t=1-.6*s/m; poly(rt,p[s:e],255,w*2*t/px); poly(rc,p[s:e],int(r.uniform(90,235)) if s==0 else 0,0) if False else None
rm=rt.astype(np.float32)/255; rh=blur(rm,.035); H+=.10*np.sqrt(np.clip(rh,0,1))*(rm>0.02); sh=np.clip(np.roll(blur(rm,.05),(int(round(.07/px)),int(round(.05/px))),(0,1))-rm,0,1); C*=(1-.45*sh)[...,None]; tone=sm(-1,1,noise(12,12,70,1.4)); rcol=np.stack([.40+.16*tone,.30+.14*tone,.185+.105*tone],-1).astype(np.float32); C=C*(1-rm[...,None]*.92)+rcol*rm[...,None]*.92; log('rootlets')
# read the maps off the relief
dx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*px); dy=(np.roll(H,-1,0)-np.roll(H,1,0))/(2*px); k=1.0; l=np.sqrt(1+(k*dx)**2+(k*dy)**2); N=np.stack([-k*dx/l,k*dy/l],-1)
ao=np.ones((ny,nx),np.float32)
for s,a in((.05,3.2),(.14,2.2),(.40,1.25),(1.1,.55)): ao*=1/(1+np.clip(blur(H,s)-H,0,None)*a/s*1.0)
log('ao',ao.min(),ao.mean()); C=np.clip(C,.006,.95)
out='/home/claude/work/tex/'; np.save(out+'skin_H.npy',blur(H-G*0,.22)[::4,::4].astype(np.float32)); srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055)
A=(srgb(C)*255+.5).clip(0,255).astype(np.uint8); Nn=((np.concatenate([N*.5+.5,np.sqrt(ao)[...,None]],-1))*255+.5).clip(0,255).astype(np.uint8); cv2.imwrite(out+'skin_a.png',A[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(out+'skin_n.png',Nn[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1]); print('H',H.min(),H.max(),H.std())
# quick relight to judge it by eye
Lx,Ly,Lz=-.45,.66,.60; nz=np.sqrt(np.clip(1-(N**2).sum(-1),0,1)); nl=np.clip(N[...,0]*Lx+N[...,1]*Ly+nz*Lz,0,1); v=C*(nl[...,None]*np.array([3.2,2.8,2.2])+ao[...,None]*np.array([.42,.42,.46])); v=v/(v+.55)*1.5; cv2.imwrite(out+'skin_prev.jpg',(srgb(np.clip(v,0,1))*255).astype(np.uint8)[int(.3*ny):int(.3*ny)+900,int(.3*nx):int(.3*nx)+1500][...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92]); log('done')
