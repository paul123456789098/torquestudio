# one repeat of a 2 by 2 twill, 8 x 8 mm: height of the tows and which way the fibres run
import numpy as np, cv2
from scipy.ndimage import gaussian_filter, gaussian_filter1d
n=1536; P=8.; w=2.; y,x=np.mgrid[0:n,0:n]*P/n; i,j=np.floor(x/w).astype(int),np.floor(y/w).astype(int); r=np.random.default_rng(3)
def prof(t): return np.sqrt(np.clip(1-(np.abs(2*t-1)*.985)**3.2,0,1))
def wave(s): # over two, under two: 0..1
    p=(s%4)/4; return .5+.5*np.tanh(3.2*np.cos(2*np.pi*(p-.25)))/np.tanh(3.2)
fx,fy=(x/w)%1,(y/w)%1; warp=prof(fy)*.55+wave(x/w+j)*1.; weft=prof(fx)*.55+(1-wave(y/w+i))*1.
# warp j is on top in column i when (i+j)%4 < 2
top=((i+j)%4)<2; h=np.where(top,warp,weft)
def lines(shape,ax,s): a=r.standard_normal(shape); a=gaussian_filter1d(a,s,axis=ax,mode='wrap'); a=gaussian_filter1d(a,.7,axis=1-ax,mode='wrap'); return a/a.std()
fw,ff=lines((n,n),1,160),lines((n,n),0,160); h=h+np.where(top,fw,ff)*.028; h=(h-h.min())/(h.max()-h.min()); m=gaussian_filter(top.astype(float),.8,mode='wrap')
cv2.imwrite('../out/weave_h.png',(h*65535).astype(np.uint16)); cv2.imwrite('../out/weave_d.png',(m*255).astype(np.uint8)); g=np.where(top,fw,ff); g=np.clip(.5+g*.16,0,1); cv2.imwrite('../out/weave_f.png',(g*255).astype(np.uint8)); cv2.imwrite('/tmp/film/dev/x.jpg',cv2.resize((h*255).astype(np.uint8),(900,900),interpolation=cv2.INTER_AREA))
# how steeply every fibre climbs or dives where it goes over and under
sl=lambda s: np.gradient(wave(s),axis=1 if s is X_ else 0) if False else None
def dwave(s): p=(s%4)/4; c=np.cos(2*np.pi*(p-.25)); return -np.sin(2*np.pi*(p-.25))*(1-np.tanh(3.2*c)**2)
gx,gy=dwave(x/w+j),-dwave(y/w+i); g=np.where(top,gx,gy); g=g/np.abs(g).max(); cv2.imwrite('../out/weave_s.png',(np.clip(.5+.5*gaussian_filter(g,.8,mode='wrap'),0,1)*65535).astype(np.uint16))
