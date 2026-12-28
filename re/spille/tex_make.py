import numpy as np,cv2,sys,re
from PIL import Image
rng=np.random.default_rng(7)
def band(n,lo,hi,cm,ani=1.0,seed=0,p=0):
    """periodic noise with wavelengths lo..hi (cm) on a tile of cm centimetres"""
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((n,n)))
    k=np.fft.fftfreq(n,1/n); kx,ky=np.meshgrid(k,k); K=np.sqrt((kx*ani)**2+ky**2)/cm+1e-9; w=1/K
    m=np.exp(-((np.log(w)-np.log(np.sqrt(lo*hi)))/(np.log(hi/lo)/2))**2*1.4)*K**(-p); g=np.real(np.fft.ifft2(f*m)); return (g-g.mean())/g.std()
def slopes(h,cm):
    n=h.shape[0]; d=cm/n; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*d); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*d); return gx,gy
def glaze():
    n=1024; cm=32.
    h=band(n,3.2,10,cm,seed=1)*.034+band(n,.9,2.6,cm,seed=2)*.0016+band(n,.28,.7,cm,seed=3)*.00016
    # a few pinholes and kiln bumps
    yy,xx=np.mgrid[0:n,0:n]; spk=np.zeros((n,n),np.float32)
    for i in range(46):
        x,y=rng.uniform(0,n,2); r=rng.uniform(.8,2.6); s=rng.choice([-1,1],p=[.7,.3]); dx=(xx-x+n/2)%n-n/2; dy=(yy-y+n/2)%n-n/2; h+=s*.004*r*np.exp(-(dx*dx+dy*dy)/(2*(r*1.4)**2))
    for i in range(210):
        x,y=rng.uniform(0,n,2); r=rng.choice([.55,.8,1.1,1.7],p=[.5,.3,.16,.04]); dx=(xx-x+n/2)%n-n/2; dy=(yy-y+n/2)%n-n/2; spk=np.maximum(spk,np.exp(-(dx*dx+dy*dy)/(2*r*r))*rng.uniform(.35,1))
    gx,gy=slopes(h,cm); print('slope std',gx.std(),gy.std())
    k=.10; R=np.clip(.5+gx/k*.5,0,1); G=np.clip(.5+gy/k*.5,0,1)
    pig=band(n,2,7,cm,seed=5)*.5+band(n,.5,1.6,cm,ani=.35,seed=6)*.35+band(n,.12,.4,cm,seed=8)*.22; B=np.clip(.5+pig*.17,0,1)
    im=np.dstack([R,G,B,1-spk]); Image.fromarray((im*255+.5).astype(np.uint8),'RGBA').save('tex/glaze.png')
def gobo():
    # a row of cross windows, 470 x 300 cm of the side wall (z 10..480, 64..364 above the floor); their light draws the Danish cross
    PX=4; W,H=470,300; g=np.zeros((H*PX,W*PX),np.float32)
    def r(z0,y1,z1,y0,v): cv2.rectangle(g,(int((z0-10)*PX),int((364-y1)*PX)),(int((z1-10)*PX),int((364-y0)*PX)),v,-1)
    for z0 in (52,160,268,376): r(z0,270,z0+92,136,1.); r(z0+30,270,z0+37.5,136,0.); r(z0,214,z0+92,201.5,0.)
    s1=cv2.GaussianBlur(g,(0,0),PX*.62); s2=cv2.GaussianBlur(g,(0,0),PX*1.9)
    # foliage outside: soft clumps, tiling
    n=512; lf=band(n,14,46,128,seed=21)*.8+band(n,5,12,128,seed=22)*.55; lf=1/(1+np.exp(-(lf+.15)*2.4)); lf=cv2.GaussianBlur(np.tile(lf,(3,3)).astype(np.float32),(0,0),3)[n:2*n,n:2*n]
    o=np.dstack([s1,s2,np.zeros_like(s1)]); o=cv2.resize(o,(1128,720),interpolation=cv2.INTER_AREA); Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)).save('tex/gobo.png')
    Image.fromarray((np.clip(lf,0,1)*255+.5).astype(np.uint8)).save('tex/leaves.png')
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
