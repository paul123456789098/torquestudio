# the two pictures of the front panel for the page
import sys,os,numpy as np,cv2,post
from PIL import Image
src=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 3024; O='/home/claude/work/assets/'
# marks that look like knots in wood are taken off the metal: in these places the light goes on evenly from all around. places in a picture 2304 wide
KNOTS=[(1246,838,66,46),(1416,858,60,56),(1306,792,40,20),(1416,790,56,20),(696,848,46,40),(902,1006,26,22),(1136,984,22,20),(1470,1112,30,24)]
def wipe(x):
    h,w=x.shape[:2]; k=w/2304.; L=np.log2(x@np.array([.25,.65,.1],'f4')+.0015).astype('f4'); Y,X=np.mgrid[0:h,0:w].astype('f4'); D=np.zeros((h,w),'f4')
    for cx,cy,rx,ry in KNOTS:
        cx,cy,rx,ry=cx*k,cy*k,rx*k,ry*k; x0,x1,y0,y1=[int(max(0,v)) for v in (cx-rx*3,cx+rx*3,cy-ry*3,cy+ry*3)]; l=L[y0:y1,x0:x1]; r=np.sqrt(((X[y0:y1,x0:x1]-cx)/rx)**2+((Y[y0:y1,x0:x1]-cy)/ry)**2); ring=np.median(l[(r>1.)&(r<1.5)]); ok=(np.abs(l-ring)<.75)&(r>.98); q=lambda s: (cv2.GaussianBlur((l*ok).astype('f4'),(0,0),s)+1e-6*ring)/(cv2.GaussianBlur(ok.astype('f4'),(0,0),s)+1e-6)
        b=q(rx*.34); near=(np.abs(l-ring)<1.1).astype('f4'); near=cv2.GaussianBlur(cv2.erode(near,np.ones((5,5))),(0,0),1.2); m=np.clip((1.12-r)/.34,0,1); m=m*m*(3-2*m)*near; D[y0:y1,x0:x1]+=(b-l)*m*(1-0)
    return x*np.exp2(D)[...,None]
def dev(p,exp,con,bloom):
    x=wipe(np.maximum(post.load(p),0))*exp; h,w=x.shape[:2]; u=w/1920.; br=np.minimum(x,40.); g=post.blur(br,6*u)*.45+post.blur(br,22*u)*.30+post.blur(br,80*u)*.25; y=x*(1-bloom)+g*bloom
    # the film is darker towards its corners: the picture above it goes on from there
    yy,xx=np.mgrid[0:h,0:w].astype('f4'); X=(xx-w/2)/(w/2); Y=np.minimum((540-(yy/u-729))/960.,1.)*1.; Y=np.where(yy/u-729<0,540/960.,(540-(yy/u-729))/960.); v=1/(1+.42*(X*X*.55+Y*Y))**2; y=y*v[...,None]
    return post.film(y,con=con)
a=dev(f'{src}/f0000.exr',2.1,1.5,.08); b=dev(f'{src}/f0001.exr',2.1,1.5,.05); print(a.shape,'panel',a[200:900:50,800].mean(),'letters',b[200:900:50,800].mean())
def sv(x,n,w,q): h=round(w*929/1920); y=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA if w<x.shape[1] else cv2.INTER_CUBIC); Image.fromarray((y*255+.5).clip(0,255).astype('uint8')).save(O+n,quality=q,method=6); print(n,w,h,os.path.getsize(O+n))
sv(a,'hood0.webp',W,86); sv(b,'hood1.webp',480,80)
