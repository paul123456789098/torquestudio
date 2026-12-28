# Tileable painted plaster (normal xy + height) and a soft foliage/window gobo.
import numpy as np, cv2, sys
rng=np.random.default_rng(7); N=1024; out=sys.argv[1]
fx=np.fft.fftfreq(N)[:,None]; fy=np.fft.fftfreq(N)[None,:]; R=np.hypot(fx,fy)+1e-9
def band(lo,hi,p=0.0,aniso=None):
    w=rng.standard_normal((N,N)); F=np.fft.fft2(w); r=R
    if aniso: r=np.hypot(fx*aniso[0],fy*aniso[1])+1e-9
    m=np.exp(-(r/hi)**2)*(1-np.exp(-(r/lo)**2))*r**(-p); o=np.real(np.fft.ifft2(F*m)); return o/o.std()
def wrapblur(a,s): 
    k=int(s*3)*2+1; p=k; b=np.pad(a,p,mode='wrap'); return cv2.GaussianBlur(b,(k,k),s)[p:-p,p:-p]
h=np.zeros((N,N),np.float32)
# trowel strokes: long shallow facets with one raised lip
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
for i in range(420):
    cx,cy=rng.random(2)*N; a=rng.normal(0.35,0.9); L=rng.uniform(70,240); W=rng.uniform(14,46); amp=rng.normal(0,1)
    dx=(xx-cx+N/2)%N-N/2; dy=(yy-cy+N/2)%N-N/2; bend=rng.normal(0,.0016)
    u=dx*np.cos(a)+dy*np.sin(a); v=-dx*np.sin(a)+dy*np.cos(a)+bend*u*u
    e=1/(1+np.exp(-(1-np.abs(u)/L)*9)); f=1/(1+np.exp(-(1-np.abs(v)/W)*7)); lip=np.exp(-((v-W)/2.6)**2)
    h+=(e*(f*(amp*.55+v/W*.4)+lip*.38*abs(amp))).astype(np.float32)
h=(h-h.mean())/h.std()
low=band(.002,.012,1.0); mid=band(.02,.09,.6); fine=band(.12,.34,.0); pit=band(.05,.2)
pit=np.clip(pit-2.35,0,None); pit=wrapblur(pit.astype(np.float32),1.1)
H=h*1.15+low*.9+mid*.34+fine*.17-pit*2.4
H=wrapblur(H.astype(np.float32),.7)
gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.5; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.5
s=1.0/np.percentile(np.hypot(gx,gy),99.6)
nx=np.clip(gx*s,-1,1); ny=np.clip(gy*s,-1,1); hh=np.clip((H-H.mean())/H.std()*.16+.5,0,1)
img=np.dstack([(hh*255),(ny*.5+.5)*255,(nx*.5+.5)*255]).round().astype(np.uint8)
cv2.imwrite(out+'/plaster.webp',img,[cv2.IMWRITE_WEBP_QUALITY,88]); print('plaster',1/s)
# foliage: olive sprigs seen through an old window, two depths
S=1024
def leaves(n,sc,blur,seed):
    r=np.random.default_rng(seed); im=np.zeros((S,S),np.uint8)
    def leaf(x,y,a,l):
        t=np.linspace(0,1,14); w=l*.13*np.sin(np.pi*t**.85); px=x+np.cos(a)*l*t; py=y+np.sin(a)*l*t; nx=-np.sin(a); ny=np.cos(a)
        poly=np.concatenate([np.stack([px+nx*w,py+ny*w],1),np.stack([px-nx*w,py-ny*w],1)[::-1]])
        for ox in(-S,0,S):
            for oy in(-S,0,S): cv2.fillPoly(im,[np.round((poly+[ox,oy])*16).astype(np.int32)],255,cv2.LINE_AA,4)
    for i in range(n):
        x,y=r.random(2)*S; a=r.uniform(-.5,.9)+(np.pi if r.random()<.25 else 0); L=r.uniform(.6,1.3)*sc*5; k=0
        for j in range(int(r.uniform(9,17))):
            t=j/14; bx=x+np.cos(a+t*.5)*L*t; by=y+np.sin(a+t*.5)*L*t
            for sgn in(1,-1): leaf(bx,by,a+sgn*r.uniform(.5,.95)+t*.5,sc*r.uniform(.75,1.25))
    f=im.astype(np.float32)/255; return wrapblur(f,blur)
A=leaves(16,92,9,3); B=leaves(12,150,22,5)
cv2.imwrite(out+'/leaves.webp',np.dstack([np.zeros((S,S)),B*255,A*255]).round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,80])
