# fair-faced concrete out of photo scans: a tile of 4.096 m, 2 mm a point. the marks of the photograph stay as they are, only its stipple is held back, so the wall is alive and has no grain
import numpy as np, cv2, math, io, os
from PIL import Image
S='/home/claude/og/film/scans/'; O='/home/claude/og/film/tex/out3/'; N=2048; PPM=500.; LK=.60; SK=.20
def lin(fn,ch=None):
    a=cv2.imread(S+fn+'.jpg').astype(np.float32)/255.; return (a@np.array([.0722,.7152,.2126],np.float32))**2.2 if ch is None else a[...,ch]
def gb(a,s):
    if s<=0: return a
    if s<24: p=int(s*4)|1; return cv2.GaussianBlur(np.pad(a,p,'wrap'),(0,0),s)[p:-p,p:-p]
    q=2**int(math.log2(s/8)); n=N//q; b=gb(cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA),s/q); b=np.pad(b,2,'wrap'); return cv2.resize(b,((n+4)*q,(n+4)*q),interpolation=cv2.INTER_CUBIC)[2*q:-2*q,2*q:-2*q]
def med(a,k):
    lo,hi=np.percentile(a,.02),np.percentile(a,99.98); u=np.clip((a-lo)/(hi-lo)*255,0,255).astype(np.uint8); return cv2.medianBlur(np.pad(u,k,'wrap'),k)[k:-k,k:-k].astype(np.float32)/255*(hi-lo)+lo
def noise(s,seed,sy=None):
    r=np.random.default_rng(seed); sy=sy or s; a=r.standard_normal((max(4,int(round(N/sy))),max(4,int(round(N/s))))).astype(np.float32); a=np.pad(a,3,'wrap'); fy,fx=N/(a.shape[0]-6),N/(a.shape[1]-6); b=cv2.resize(a,None,fx=fx,fy=fy,interpolation=cv2.INTER_CUBIC); y,x=int(round(3*fy)),int(round(3*fx)); b=b[y:y+N,x:x+N]; return (b-b.mean())/b.std()
ss=lambda a,b,x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def nor(fn):
    a=cv2.imread(S+fn+'.jpg')[...,::-1].astype(np.float32)/255*2-1; z=np.maximum(a[...,2],.25); return -a[...,0]/z,a[...,1]/z   # slopes of the height along the columns and the rows
def holes(L,H,seed=5,per=30.):
    """bubbles that stayed against the form"""
    r=np.random.default_rng(seed); A=(N/PPM)**2; den=np.exp(.95*noise(240,seed+1)+.55*noise(70,seed+2)).ravel(); den/=den.sum(); n=int(A*per); pick=r.choice(den.size,n,p=den); ys=pick//N+r.random(n); xs=pick%N+r.random(n); rad=np.minimum(.0010*(1-r.random(n))**(-1/2.25),.0068)*PPM
    for cx,cy,q in zip(xs,ys,rad):
        a=r.uniform(.8,1.28); rx,ry=q*a,q/a; R=int(max(rx,ry)*1.9)+3; yy,xx=np.mgrid[int(cy)-R:int(cy)+R+1,int(cx)-R:int(cx)+R+1]; u,v=(xx+.5-cx)/rx,(yy+.5-cy)/ry; w=1+.16*np.sin(3*np.arctan2(v,u)+cx)+.08*np.sin(5*np.arctan2(v,u)+cy); d=np.hypot(u,v)*w; e=.55/max(.6,min(rx,ry)); k=np.clip((1-d)/e+.5,0,1); cov=min(1.,rx*ry*2.2); iy,ix=yy%N,xx%N
        L[iy,ix]+=np.log(1-k*cov*(.40+.16*r.random())); H[iy,ix]-=k*np.sqrt(np.clip(1-d*d*.8,0,1))*min(q/PPM*1000,3.)*.8*cov
def cracks(L,seed=9,n=5):
    r=np.random.default_rng(seed); M=np.zeros((N,N),np.float32)
    for i in range(n):
        x,y=r.uniform(0,N,2); a=r.uniform(0,6.28); l=int(r.uniform(260,900)); w=r.uniform(.5,1.)
        for k in range(l): a+=r.normal(0,.085)+(r.random()<.012)*r.normal(0,.7); x+=math.cos(a); y+=math.sin(a); M[int(y)%N,int(x)%N]=max(M[int(y)%N,int(x)%N],w*min(1,k/60,(l-k)/60))
    L-=.15*np.clip(gb(M,.75)*2.2,0,1)*np.clip(.6+.5*noise(60,seed+3),0,1)
def wall():
    P=np.log(np.maximum(lin('painted_plaster_wall_diff'),1e-3)); P-=P.mean(); m5=med(P,5); m9=med(P,9); m9=.5*(m9+gb(m9,1.2)); L=1.10*m9+.42*(m5-m9)+.11*np.maximum(P-m5,-.35)
    G=np.log(np.maximum(lin('grey_plaster_03_diff_2k'),1e-3)); G=np.clip(G-G.mean(),-.5,.5); g9=med(G,9); L+=.16*np.roll(gb(g9,1.)-gb(g9,120),(700,300),(0,1))   # soft stains of a second wall
    f=noise(330,21)+.45*noise(110,22)+.22*noise(40,23)+.08*noise(14,24); L+=.018*ss(.85,.95,f)+.022*np.exp(-((f-.86)/.045)**2)*np.clip(.5+.5*noise(90,24),0,1.4)    # where cement water has stood: a paler film with an edge
    L-=gb(L,300); L-=L.mean()
    x,y=nor('painted_plaster_wall_nor'); x,y=(gb(q-q.mean(),1.35) for q in(x,y)); u,v=nor('plastered_wall_02_nor_gl_2k'); u,v=(np.roll(gb(q-np.median(q),2.6),(511,200),(0,1)) for q in(u,v)); u=np.clip(u-gb(u,40),-.05,.05); v=np.clip(v-gb(v,40),-.05,.05)
    H=np.zeros((N,N),np.float32); cracks(L); holes(L,H); gy,gx=np.gradient(np.pad(H,2,'wrap')); gy,gx=(q[2:-2,2:-2]/1000.*PPM for q in(gy,gx))
    U=.42*noise(300,41)+.26*noise(120,42)+.14*noise(52,43); wy,wx=np.gradient(np.pad(U,2,'wrap')); wy,wx=(q[2:-2,2:-2]/1000.*PPM for q in(wy,wx))
    return L,x*1.05+u*.40+gx*.6+wx,y*1.05+v*.40+gy*.6+wy
def pack(L,x,y,q=62,speed=4):
    """tone on top, the two slopes below at half the size; slopes are bent so that the small ones are exact"""
    c=lambda a: np.clip(np.round(a),0,255).astype(np.uint8); hf=lambda a: cv2.resize(a,(N//2,N//2),interpolation=cv2.INTER_AREA); o=np.zeros((N+N//2,N),np.uint8); o[:N]=c(127.5+127.5*np.clip(L/LK,-1,1)); s=lambda a: c(127.5+127.5*np.sign(a)*np.sqrt(np.clip(np.abs(a)/SK,0,1))); o[N:,:N//2]=s(hf(x)); o[N:,N//2:]=s(hf(-y))   # the second slope runs upwards
    b=io.BytesIO(); Image.fromarray(o).save(b,'AVIF',quality=q,speed=speed,subsampling='4:0:0'); return b.getvalue(),o
def light(L,x,y,el=18.,az=60.,amb=.25):
    e,a=math.radians(el),math.radians(az); s=np.array([math.cos(e)*math.cos(a),-math.cos(e)*math.sin(a),math.sin(e)]); n=np.stack([-x,-y,np.ones_like(x)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return np.exp(L)*(amb+(1-amb)*np.clip(n@s,0,None)/s[2])
if __name__=='__main__':
    L,x,y=wall(); np.savez(O+'field.npz',L=L.astype(np.float32),x=x.astype(np.float32),y=y.astype(np.float32)); print('tone std %.3f  min %.2f max %.2f  slopes %.4f %.4f'%(L.std(),L.min(),L.max(),x.std(),y.std()))
    for q in(50,58,66): b,o=pack(L,x,y,q); print('avif',q,len(b)//1024,'KB')
    b,o=pack(L,x,y,58); open(O+'field.avif','wb').write(b); g=lambda a: (np.clip(a*.42,0,1)**(1/2.2)*255).astype(np.uint8); cv2.imwrite('/tmp/f0.png',np.hstack([g(np.exp(L)[:1050,:1050]),g(light(L,x,y)[:1050,:1050])])); cv2.imwrite('/tmp/f1.png',cv2.resize(np.hstack([g(np.exp(L)),g(light(L,x,y))]),(2048,1024),interpolation=cv2.INTER_AREA))
