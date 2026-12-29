# the distances of the night, put in order. the lens and the rain mix near and far in them, but what stands there is known: a pitch, a goal, a ball
import numpy as np,cv2,json
from scipy.interpolate import PchipInterpolator as PI
NEAR,FAR=.1,181.
FOC=PI([0,40,76,100,136],[2.4,1.62,1.45,1.36,1.22])
def rot(q):
    x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y+z*w),2*(x*z-y*w)],[2*(x*y-z*w),1-2*(x*x+z*z),2*(y*z+x*w)],[2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y)]])
def rays(c,W,H):
    t=18/c[7]; x=((np.arange(W)+.5)/W*2-1)*t; y=(1-(np.arange(H)+.5)/H*2)*t*H/W; X,Y=np.meshgrid(x,y); D=np.stack([X,Y,-np.ones_like(X)],-1)@rot(c[3:7]); return (D/np.linalg.norm(D,axis=-1,keepdims=True)).astype('f')
def bar(C,D,a,b):
    # how far each line of sight passes from a straight pipe, and where on the line that is
    a,b=np.array(a,float),np.array(b,float); u=b-a; L=np.linalg.norm(u); u/=L; w=C-a; k=D@u; A=1-k*k; s=np.clip(((w@u)-k*(D@w))/np.maximum(A,1e-6),0,L); P=a+s[...,None]*u-C; l=(P*D).sum(-1); g=np.linalg.norm(P-l[...,None]*D,axis=-1); return l,g
def fixer(cam,ball):
    def fix(f,m):
        H,W=m.shape; c=cam[f]; C=np.array(c[:3]); D=rays(c,W,H); d=(NEAR+(FAR-NEAR)*m).astype('f'); fo=float(FOC(f))
        e=np.array([ball[f],-.6,.1085])-C; b=D@e; off=np.sqrt(np.maximum(e@e-b*b,0)); near_ball=(b>0)&(off<.112*1.42)
        # the pitch: a smooth sheet, each blade does not need a distance of its own
        z=C[2]+D[...,2]*d; g=((z<.16)&(z>-.4)&(d<120)&~near_ball&(D[...,2]<.002)).astype('f'); L=np.log(np.maximum(d,.05)); w=cv2.GaussianBlur(g,(0,0),sigmaX=34,sigmaY=1.6); s=cv2.GaussianBlur(L*g,(0,0),sigmaX=34,sigmaY=1.6)/np.maximum(w,1e-4); d=np.where((g>0)&(w>.15),np.exp(s),d)
        # posts and the bar, with the softness the lens gives them
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)); far_=cv2.dilate(d,k)
        for a,q in (((50,-3.66,0),(50,-3.66,2.44)),((50,-3.66,2.44),(50,3.66,2.44)),((50,3.66,2.44),(50,3.66,0))):
            l,gap=bar(C,D,a,q); r=.06+.0062*np.abs(l-fo)/fo; ok=(l>.2)&~(near_ball&(b<l)); on=ok&(gap<r*.98); ring=ok&~on&(gap<r*1.45)&(d<far_*.86)&(d>l*.7)&(z>.2)
            d=np.where(ring,far_,d); d=np.where(on,l-np.sqrt(np.maximum(.06**2-np.minimum(gap,.06)**2,0)),d)
        return np.clip((d-NEAR)/(FAR-NEAR),0,1).astype('f')
    return fix

def clean_ball(cam,ball,name,load,ok):
    # splashes stood on the ball like thorns. it was shot once more without them, only the ball with a little air around it, and that goes over the frame
    def lay(f,x,m):
        p=name(f)
        if not ok(p): return x,m
        y,my=load(p); H,W=m.shape; c=cam[f]; D=rays(c,W,H); e=np.array([ball[f],-.6,.1085])-np.array(c[:3]); b=D@e; off=np.sqrt(np.maximum(e@e-b*b,0))
        q=np.clip((.1428-off)/.0065,0,1); w=np.where(b>0,q*q*(3-2*q),0).astype('f'); w*=cv2.erode((y.sum(-1)>0).astype('uint8'),np.ones((3,3),'uint8')); x=x+(y-x)*w[...,None]
        return x,(m if my is None else np.where(w>.5,my,m).astype('f'))
    return lay
