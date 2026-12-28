import numpy as np,cv2,sys
from PIL import Image
from tex_make import band
def smooth1(x,s): return cv2.GaussianBlur(x.astype(np.float32),(0,0),s,borderType=cv2.BORDER_WRAP)
def bandxy(nx,ny,cx,cy,lx,ly,seed):
    """periodic noise on nx*ny px = cx*cy cm with correlation lengths lx,ly (cm)"""
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((ny,nx))); kx=np.fft.fftfreq(nx,cx/nx); ky=np.fft.fftfreq(ny,cy/ny); KX,KY=np.meshgrid(kx,ky)
    g=np.real(np.fft.ifft2(f*np.exp(-2*(np.pi**2)*((KX*lx*.5)**2+(KY*ly*.5)**2)))); return ((g-g.mean())/g.std()).astype(np.float32)
def lerp(a,b,t): return a+(b-a)*t[...,None]
def teak(nx=4096,ny=1024,cx=128.,cy=32.):
    """grain along x; 32 px/cm. RGB = linear colour (sqrt coded), A = pores / gloss"""
    y,x=np.mgrid[0:ny,0:nx].astype(np.float32); X=x/nx*cx; Y=y/ny*cy
    w1=bandxy(nx,ny,cx,cy,34,7,1); w2=bandxy(nx,ny,cx,cy,11,1.6,2); w3=bandxy(nx,ny,cx,cy,60,16,3)
    ph=Y/cy*2*np.pi; q=(Y*1.0+w1*1.45+w2*.22+w3*1.6)          # warped board coordinate
    rings=q*1.35/ (cy*1.35/round(cy*1.35))                      # whole number of rings on the tile
    f=rings%1.; saw=np.clip(np.where(f<.80,f/.80,(1-f)/.20),0,1)**2.2
    fine=bandxy(nx,ny,cx,cy,16,.10,4)*.5+bandxy(nx,ny,cx,cy,7,.045,5)*.5; mid=bandxy(nx,ny,cx,cy,26,.55,6); tone=bandxy(nx,ny,cx,cy,40,5,7)
    t=np.clip(.36+saw*.42+fine*.10+mid*.10+tone*.09,0,1)
    A=np.array([.50,.262,.108]); B=np.array([.315,.142,.052]); C=np.array([.125,.050,.021]); c=np.where((t<.55)[...,None],lerp(A,B,np.clip(t/.55,0,1)),lerp(B,C,np.clip((t-.55)/.45,0,1)))
    # a few dark mineral streaks
    st=np.clip(bandxy(nx,ny,cx,cy,30,.30,8)-2.05,0,1.2)/1.2; c=c*(1-.55*st[...,None])
    # open pores: short dark dashes along the grain, denser in early wood
    r=np.random.default_rng(9); S=2; P=np.zeros((ny*S,nx),np.float32); n=52000; px=r.uniform(0,nx,n); py=r.uniform(0,ny*S,n); ln=r.gamma(2.2,9.,n)+5; al=r.uniform(.25,1,n)
    for a,b,l,k in zip(px,py,ln,al):
        if saw[int(b/S)%ny,int(a)%nx]>.6 and k>.45: continue
        cv2.line(P,(int(a),int(b)),(int(a+l),int(b+r.normal(0,.5))),float(k),1)
    P=cv2.resize(P,(nx,ny),interpolation=cv2.INTER_AREA); P=np.clip(cv2.GaussianBlur(P,(0,0),.55)*1.5,0,1); c=c*(1-.62*P[...,None])
    ray=np.clip(bandxy(nx,ny,cx,cy,.55,.09,10)-1.1,0,2)*.10; c=c*(1+ray[...,None]*.6)
    out=np.dstack([np.sqrt(np.clip(c,0,1)),1-np.clip(P*.9+st*.2,0,1)]); Image.fromarray((out*255+.5).astype(np.uint8),'RGBA').save('tex/teak.png')
    Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)).resize((2048,512)).save('/tmp/teak.jpg',quality=92)
def smudge(n=1024,cm=48.):
    """R fingerprints and wipe marks (gloss loss), G dust specks, B fine scratches, A soft cloud"""
    r=np.random.default_rng(3); R=np.zeros((n,n),np.float32); yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
    def put(dst,src,cx,cy):
        h,w=src.shape
        ys=(np.arange(h)+int(cy))%n; xs=(np.arange(w)+int(cx))%n; dst[np.ix_(ys,xs)]=np.maximum(dst[np.ix_(ys,xs)],src)
    for i in range(26):   # prints: 1.6 x 2.2 cm loops
        s=int(2.6*n/cm); g=np.mgrid[0:s,0:s].astype(np.float32); u=(g[1]/s-.5)*2; v=(g[0]/s-.5)*2; a=r.uniform(0,np.pi); U=u*np.cos(a)+v*np.sin(a); V=-u*np.sin(a)+v*np.cos(a)
        d=np.sqrt(U*U*2.1+V*V*1.15); rid=.5+.5*np.sin((np.sqrt(U*U*1.6+(V+.25)**2)*15+np.sin(V*3+i)*1.2)*np.pi); m=np.clip(1.05-d,0,1)**.6*(d<1); blot=.55+.45*np.clip(cv2.GaussianBlur(r.standard_normal((s,s)).astype(np.float32),(0,0),5)*8+.4,0,1); put(R,(rid*.75+.25)*m*blot*r.uniform(.35,1),r.uniform(0,n),r.uniform(0,n))
    wipe=np.clip(bandxy(n,n,cm,cm,16,.5,5)*.5+bandxy(n,n,cm,cm,5,.16,6)*.35,-1,2); R=np.clip(R*.8+np.clip(wipe,0,1)*.09,0,1)
    G=np.zeros((n,n),np.float32)
    for i in range(900): x,y=r.integers(0,n,2); cv2.circle(G,(int(x),int(y)),int(r.choice([0,0,0,1])),float(r.uniform(.3,1)),-1)
    for i in range(70): x,y=r.uniform(0,n,2); a=r.uniform(0,6.28); L=r.uniform(5,18); pts=np.array([[x+np.cos(a+k*.12)*L*k/6,y+np.sin(a+k*.12)*L*k/6] for k in range(7)],np.int32); cv2.polylines(G,[pts],False,.55,1,cv2.LINE_AA)
    B=np.zeros((n,n),np.float32)
    for i in range(420): x,y=r.uniform(0,n,2); a=r.normal(.15,.5); L=r.gamma(2,24); cv2.line(B,(int(x),int(y)),(int(x+np.cos(a)*L),int(y+np.sin(a)*L)),float(r.uniform(.15,.8)),1,cv2.LINE_AA)
    A=np.clip(.5+bandxy(n,n,cm,cm,9,7,8)*.22,0,1); G=cv2.GaussianBlur(G,(0,0),.6); Image.fromarray((np.dstack([R,np.clip(G*1.4,0,1),B,A])*255+.5).astype(np.uint8),'RGBA').save('tex/smudge.png')
def brush(n=1024):
    """long brushed streaks along x: R height, G coarse tone. tile 32 x 32 cm"""
    a=bandxy(n,n,32,32,14,.03,1)*.55+bandxy(n,n,32,32,5,.05,2)*.35+bandxy(n,n,32,32,22,.12,3)*.3; b=bandxy(n,n,32,32,26,1.4,4); Image.fromarray((np.clip(np.dstack([.5+a*.2,.5+b*.2,.5+bandxy(n,n,32,32,2.5,.05,5)*.2]),0,1)*255+.5).astype(np.uint8)).save('tex/brush.png')
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
