# the paddling pool at noon: in the middle of the water the render found nothing to mirror. the wall and the blue bottom are put back there, broken by the same small waves as round it
import numpy as np,cv2
def noise(u,v,f,seed):
    r=np.random.default_rng(seed); G=r.random((64,64)).astype(np.float32); x,y=u*f+31.7,v*f+17.3; i,j=np.floor(x).astype(int),np.floor(y).astype(int); a,b=x-i,y-j; a=a*a*(3-2*a); b=b*b*(3-2*b); g=lambda p,q: G[q%64,p%64]
    return (g(i,j)*(1-a)+g(i+1,j)*a)*(1-b)+(g(i,j+1)*(1-a)+g(i+1,j+1)*a)*b
def water(c):
    H,W=c.shape[:2]; l=c@np.array([.2126,.7152,.0722],np.float32); y0,y1,x0,x1=[int(v) for v in(H*.62,H*.86,W*.24,W*.54)]; n,lab,st,_=cv2.connectedComponentsWithStats((l[y0:y1,x0:x1]<.012).astype(np.uint8)); i=1+int(np.argmax(st[1:,4])); m=(lab==i).astype(np.uint8)
    q=max(3,W//512)|1; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((q,q*3),np.uint8)); m=cv2.dilate(m,np.ones((3,5),np.uint8)); x,y,w,h=st[i][:4]; a=w/2.; cx=x+a; b=a*.128; cy=y+b   # the ball and the rim hide a part of the ellipse
    Y,X=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32); u,v=(X-cx)/a,(Y-cy)/b; s=.55*noise(u,v,7,3)+.45*noise(u+.3*noise(u,v,5,9),v,17,5); t=noise(u,v,31,8); k=lambda p,q_,r_: np.clip((r_-p)/(q_-p),0,1)[...,None]
    deep,mid,wall=[np.array(z,np.float32) for z in((.027,.135,.600),(.150,.330,.720),(.84,.87,.90))]; o=deep+(mid-deep)*k(.30,.60,s+.10*(t-.5)); o=o+(wall-o)*.92*k(.565,.635,s+.16*(t-.5)); f=cv2.GaussianBlur(m.astype(np.float32),(0,0),W/2560.*1.1)[...,None]
    r=c[y0:y1,x0:x1]; red=(r[...,0]>.18)&(r[...,1]<.16)&(r[...,2]<.16)&(np.abs(X-cx)<a)
    if red.sum()>50: yy,xx=np.nonzero(red); bx,by,br=xx.mean(),yy.max(),np.ptp(xx)/2.; g=np.exp(-((X-bx)/(br*.78))**2-((Y-by-br*.16)/(br*.34))**2)[...,None]*(.35+.65*k(.35,.6,s)); o=o+(np.array((.62,.035,.018),np.float32)-o)*.85*g
    c=c.copy(); c[y0:y1,x0:x1]=r*(1-f)+o*f; return c
if __name__=='__main__':
    import sys; sys.path[:0]=['/home/claude/og/film/lab']; import exr
    c=water(np.nan_to_num(exr.rgb(exr.read('/home/claude/og/film/final3/bay/6.exr'),'Combined')).astype(np.float32)); g=np.clip(c*.8,0,None); im=(np.clip(g*(2.51*g+.03)/(g*(2.43*g+.59)+.14),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]; cv2.imwrite('/tmp/p6.png',cv2.resize(im[868:1204,614:1382],None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC))
