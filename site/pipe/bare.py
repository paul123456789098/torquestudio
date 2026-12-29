# the distance map of the pour without the balls: the page knows the place of each of them, the map only has to know the stadium
import numpy as np,cv2,json
from night import rot
F='/home/claude/work/film/'; Z=np.load(F+'simB.npz'); P=Z['BPF'].astype('f')*.002; F0=226; R=.46
def fill(q,ok):
    # what is missing is taken from around, coarse to fine
    S=[(q*ok,ok.astype('f'))]
    while min(S[-1][0].shape)>4: a,w=S[-1]; h,k=(a.shape[0]+1)//2,(a.shape[1]+1)//2; S.append((cv2.resize(a,(k,h),interpolation=cv2.INTER_AREA),cv2.resize(w,(k,h),interpolation=cv2.INTER_AREA)))
    y=S[-1][0]/np.maximum(S[-1][1],1e-6)
    for a,w in S[-2::-1]: u=cv2.resize(y,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR); y=np.where(w>.02,a/np.maximum(w,1e-6),u)
    return y
def balls(cam,f0,f,W,H,grow=1.10,pad=5):
    # where the balls stand in a frame, with their way during the open shutter
    c=cam[f-f0]; C=np.array(c[:3]); Q=rot(c[3:7]); t=18/c[7]; at=lambda g:P[min(max(g-F0,0),len(P)-1)]
    p0,p1=at(f),at(f+1); ok=(p0[:,2]>-10); jump=np.linalg.norm(p1-p0,axis=1)>7; p1=np.where(jump[:,None],p0,p1); mask=np.zeros((H,W),'uint8')
    for s in (0,.25,.5):
        d=((p0+(p1-p0)*s)[ok]-C)@Q.T; z=-d[:,2]; k=z>.7; x=(d[k,0]/z[k]/t*.5+.5)*W; y=(.5-d[k,1]/z[k]/t*W/H*.5)*H; r=R/np.maximum(z[k]-R*.8,.2)/t*W/2
        for i in range(len(x)):
            e=r[i]*grow+pad
            if -e<x[i]<W+e and -e<y[i]<H+e: cv2.circle(mask,(int(x[i]*8),int(y[i]*8)),int(e*8),1,-1,cv2.LINE_8,3)
    return mask
def shade(xb,xk,mask,s=9):
    # the balls take a part of the sky away from the seats under them. the clean picture gets the same shade, read between the balls
    h,w=xk.shape[:2]; b=cv2.resize(xb,(w,h),interpolation=cv2.INTER_AREA); ok=(mask==0).astype('f'); g=cv2.GaussianBlur(ok,(0,0),s); o=[]
    for j in range(3): r=np.clip(np.log((cv2.GaussianBlur(b[...,j]*ok,(0,0),s)+2e-4)/(cv2.GaussianBlur(xk[...,j]*ok,(0,0),s)+2e-4)),-1.3,.7).astype('f'); o.append(fill(r+4,g>.06)-4)
    G=np.stack(o,-1); return xk*np.exp(cv2.GaussianBlur(G,(0,0),4))
def bare(cam,f0,a=232,b=440,near=.5,far=206.):
    def fix(f,m):
        if not a<=f<=b: return m
        mask=balls(cam,f0,f,m.shape[1],m.shape[0]); dist=near+(far-near)*m; q=1/np.sqrt(np.maximum(dist,.3)); g=fill(q.astype('f'),mask==0); q=np.where(mask>0,g,q); return np.clip((1/(q*q)-near)/(far-near),0,1).astype('f')
    return fix
