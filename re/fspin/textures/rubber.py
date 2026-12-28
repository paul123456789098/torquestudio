"""Tileable detail maps shared by Blender and the page. 256 mm of worn slick tread at 4 px/mm, metal smudges, broad noise."""
import numpy as np
from PIL import Image
import numba as nb
N=1024; rng=np.random.default_rng(11)
fx=np.fft.fftfreq(N)[None]; fy=np.fft.fftfreq(N)[:,None]
def band(l0,l1,ax=1.,ay=1.,seed=0,p=1.):
    """tileable noise with wavelengths l0..l1 px, stretched by ax, ay"""
    r=np.random.default_rng(seed); f=np.sqrt((fx*ax)**2+(fy*ay)**2)+1e-9; w=np.exp(-(np.log(f*np.sqrt(l0*l1))/np.log(l1/l0)*1.7)**2)*f**(-p*.0+0)
    x=np.fft.ifft2(np.fft.fft2(r.normal(size=(N,N)))*w).real; return (x/x.std()).astype(np.float32)
def warp(a,dx,dy):
    from scipy.ndimage import map_coordinates
    y,x=np.mgrid[0:N,0:N].astype(np.float32); return map_coordinates(a,[(y+dy)%N,(x+dx)%N],order=1,mode='grid-wrap')
@nb.njit(cache=True)
def splat(h,m,xs,ys,rs,hs,el,an):
    N=h.shape[0]
    for k in range(len(xs)):
        r=rs[k]; R=int(r*1.8*max(1.,el[k]))+2; c=np.cos(an[k]); s=np.sin(an[k])
        for j in range(-R,R+1):
            for i in range(-R,R+1):
                u=(i*c+j*s)/(r*el[k]); v=(-i*s+j*c)/r; q=u*u+v*v
                if q<1.: 
                    a=np.sqrt(1.-q); y=int(ys[k]+j)%N; x=int(xs[k]+i)%N; z=hs[k]*a**.7
                    if z>h[y,x]: h[y,x]=z
                    m[y,x]=max(m[y,x],min(1.,a*1.6))
    return h,m
S=lambda x:x*x*(3-2*x)
ss=lambda x,a,b:S(np.clip((x-a)/(b-a),0,1))
# tread: x = across the tyre, y = direction of travel
g1=band(5,13,.42,1.,1); g2=band(2.2,5,.7,1.,2); g3=band(20,60,.6,1.,3); g4=band(110,420,1.,1.,4); g5=band(50,160,1,1,5)
wv=warp(g1,g3*5,g3*4)
amp=.55+.45*ss(g4,-.8,1.2)
h=(.055*wv*amp+.022*g2+.050*g3)                                 # mm
# tears: short ragged scars across the travel direction
tear=np.clip(warp(band(4,10,.16,1.2,6),g3*7,g3*6)-1.75,0,2)*ss(g4+.5*g5,.0,1.1); h-=.16*np.minimum(tear,1)
# pick-up: soft rubber balls that stuck to the hot tread
n=2600; cx=rng.uniform(0,N,n); cy=rng.uniform(0,N,n); dens=ss(.6*g4+.8*g5,.15,1.4)[cy.astype(int),cx.astype(int)]; k=rng.random(n)<dens*.8+.03; cx,cy=cx[k],cy[k]; n=len(cx)
b=np.zeros((N,N),np.float32); m=np.zeros((N,N),np.float32); rr=np.exp(rng.normal(.75,.48,n)); splat(b,m,cx,cy,rr.clip(1.2,8),(rr*.105).clip(.10,.62),rng.uniform(1,2.4,n),rng.uniform(0,np.pi,n)); h+=b
h=h-h.min(); h=h/np.percentile(h,99.9); H=np.clip(h,0,1)
print('height span mm approx',.0)
dust=np.clip(.46+.10*g4+.10*g5+.10*g3+.09*g1+.06*g2+.22*m-.30*np.minimum(tear,1),0,1)                                     # where grey track dust sits
gloss=np.clip(.5+.13*g5-.10*g4+.09*g3-.07*g1+.05*g2+.20*m,0,1)                                                              # low = rough
Image.fromarray((H*255+.5).astype(np.uint8)).save('rub_h.png'); Image.fromarray((dust*255+.5).astype(np.uint8)).save('rub_d.png'); Image.fromarray((gloss*255+.5).astype(np.uint8)).save('rub_g.png')
# metal: smudges, wiped streaks, hairline scratches (as roughness offsets) in one channel, scratches alone in another
import cairocffi as cairo
def strokes(n,Lm,Ls,w0,w1,a0,a1,bd,seed):
    r=np.random.default_rng(seed); sf=cairo.ImageSurface(cairo.FORMAT_A8,N,N); c=cairo.Context(sf); c.set_antialias(cairo.ANTIALIAS_BEST); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(n):
        x,y=r.uniform(0,N,2); L=np.exp(r.normal(Lm,Ls)); a=r.uniform(0,2*np.pi); bend=r.normal(0,bd)*L; c.set_line_width(np.exp(r.uniform(np.log(w0),np.log(w1)))); c.set_source_rgba(1,1,1,r.uniform(a0,a1))
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                X,Y=x+ox,y+oy
                if -300<X<N+300 and -300<Y<N+300:
                    c.move_to(X,Y); c.curve_to(X+np.cos(a)*L*.33-np.sin(a)*bend,Y+np.sin(a)*L*.33+np.cos(a)*bend,X+np.cos(a)*L*.66-np.sin(a)*bend,Y+np.sin(a)*L*.66+np.cos(a)*bend,X+np.cos(a)*L,Y+np.sin(a)*L); c.stroke()
    return np.frombuffer(sf.get_data(),np.uint8).reshape(N,sf.get_stride())[:,:N].astype(np.float32)/255.
from scipy.ndimage import gaussian_filter
wipe=gaussian_filter(strokes(420,5.0,.5,10,46,.03,.10,.12,5),2.2,mode='wrap'); wipe=(wipe-wipe.mean())/wipe.std()
fine=strokes(5200,3.6,.6,.7,1.6,.04,.16,.06,6); fine=(fine-fine.mean())/fine.std()
sm=.5+.10*band(90,380,1,1,21)+.10*wipe+.05*fine+.05*band(8,30,1,1,23)+.03*band(2.2,5,1,1,24)
sc=strokes(620,3.6,.8,.5,1.0,.12,.8,.18,7)
Image.fromarray((np.clip(sm,0,1)*255).astype(np.uint8)).save('met_s.png'); Image.fromarray((sc*255).astype(np.uint8)).save('met_c.png')
Image.fromarray((np.clip(.5+.17*band(150,600,1,1,31)+.11*band(40,140,1,1,32)+.07*band(10,40,1,1,33)+.04*band(3,10,1,1,34),0,1)*255).astype(np.uint8)).resize((512,512),Image.LANCZOS).save('noise.png')
