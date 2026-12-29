# what the lens, the film and the lab do to the light: halation, mist, falloff, curve, colour, grain
import numpy as np,cv2,OpenEXR,sys
def load(p,part='RGB'):
    f=OpenEXR.File(p);c=f.channels();k=list(c.keys())
    for n in('RGBA','RGB','Combined.RGBA','ViewLayer.Combined.RGBA'):
        if n in c: return c[n].pixels[...,:3].astype(np.float32)
    return np.stack([c[x].pixels for x in('R','G','B')],2).astype(np.float32)
def agx(c):
    A=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]],np.float32);I=np.array([[1.19687900512017,-.0980208811401368,-.0990297440797205],[-.0528968517574562,1.15190312990417,-.0989611768448433],[-.0529716355144438,-.0980434501171241,1.15107367264116]],np.float32)
    c=c@A.T;c=np.clip((np.log2(np.maximum(c,1e-10))+12.47393)/(4.026069+12.47393),0,1);x2=c*c;x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232
    l=(c@np.array([.2126,.7152,.0722],np.float32))[...,None];return c,l,I
def film(x,ev=1.,seed=1,grain=.055,con=1.24,sat=1.22,hal=1.,mist=1.,vig=.30,ca=.0011):
    H,W=x.shape[:2];x=np.nan_to_num(np.minimum(x,3000.))*ev;L=x.max(2,keepdims=True);b=lambda im,s:cv2.GaussianBlur(im,(0,0),s*H/827.)
    hot=x*np.clip((L-1.1)/(L+1e-5),0,1);hot=np.minimum(hot,120.)
    small=lambda im,k:cv2.resize(im,(max(2,W//k),max(2,H//k)),interpolation=cv2.INTER_AREA);up=lambda im:cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    h1=b(hot,2.6);h2=up(cv2.GaussianBlur(small(hot,4),(0,0),11*H/827/4));h3=up(cv2.GaussianBlur(small(hot,8),(0,0),48*H/827/8));h4=up(cv2.GaussianBlur(small(hot,16),(0,0),150*H/827/16))
    x=x+hal*(h1*np.array([.050,.016,.008],np.float32)+h2*np.array([.052,.012,.006],np.float32))+mist*(h2*.018+h3*.030+h4*.026)
    if ca:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=W/2,H/2
        for i,k in((0,1+ca),(2,1-ca)): x[...,i]=cv2.remap(x[...,i],(xx-cx)*k+cx,(yy-cy)*k+cy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r2=((xx/W-.5)**2*(W/H)**2+(yy/H-.5)**2)/(.25*(W/H)**2+.25);x=x*(1-vig*r2**1.15)[...,None]
    c,l,I=agx(x);c=np.maximum(c,0)**con;l=(c@np.array([.2126,.7152,.0722],np.float32))[...,None];c=l+(c-l)*sat;c=np.clip(c@I.T,0,1)
    hs=cv2.cvtColor(c.astype(np.float32),cv2.COLOR_RGB2HSV);h=hs[...,0];h2=np.where(h>180,h-360,h);sh=np.interp(h2,[-30,-12,0,8,16,24,32],[0,0,-7,-11,-11,-6,0]);w=np.clip((hs[...,1]-.45)/.25,0,1);hs[...,0]=(h2+sh*w)%360;c=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)
    # print: shadows lean to violet, highlights stay warm
    l=(c@np.array([.2126,.7152,.0722],np.float32))[...,None];c=c+(1-l)**5*np.array([.010,.0,.022],np.float32)+l**2*np.array([.012,.004,-.014],np.float32)
    if grain:
        R=np.random.default_rng(seed);g=R.normal(size=(H,W,3)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.62*max(1,H/1100));g/=g.std();g=g*.62+g.mean(2,keepdims=True)*.9;c=c+g*grain*(.35+.65*np.sqrt(np.clip(l,0,1)))*(1-l*.55)*.55
    return np.clip(c,0,1)
if __name__=='__main__':
    x=load(sys.argv[1]);ev=float(sys.argv[3]) if len(sys.argv)>3 else 1.;print(x.shape,'mean',x.mean(),'p99',np.percentile(x,99));cv2.imwrite(sys.argv[2],(film(x,ev)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
