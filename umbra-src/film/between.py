# the flight stands still while the camera goes round it, so the pictures between two real ones can be worked out from distance alone
import numpy as np, cv2, math, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import grade
O=np.array([1.32,0,2.44]); D,ZC,LENS=12.7,1.9,66.
def cam(i,n=90):
    a=2*math.pi*i/n-math.radians(62); p=np.array([O[0]+math.cos(a)*D,O[1]+math.sin(a)*D,ZC]); z=p-O; z/=np.linalg.norm(z); x=np.cross([0,0,1],z); x/=np.linalg.norm(x); return p,np.stack([x,np.cross(z,x),z],1)
def move(im,Z,i,j,far=430.):
    """picture i with its distances, seen from camera j: colours, distances, where something landed"""
    H,W=Z.shape; f=LENS/36*W; Y,X=np.mgrid[0:H,0:W].astype(np.float32); Z=np.minimum(Z,far); p,R=cam(i); q,S=cam(j); c=np.stack([(X-W/2+.5)/f*Z,-(Y-H/2+.5)/f*Z,-Z],-1); w=(c@R.T)+p; d=(w-q)@S; zz=-d[...,2]; u=d[...,0]/zz*f+W/2-.5; v=-d[...,1]/zz*f+H/2-.5
    x0=np.floor(u).astype(int); y0=np.floor(v).astype(int); fx=u-x0; fy=v-y0; out=np.zeros((H*W,3),np.float64); wt=np.zeros(H*W); zb=np.full(H*W,1e9)
    k=[(a,b,((1-fx) if a==0 else fx)*((1-fy) if b==0 else fy)) for a in (0,1) for b in (0,1)]
    for a,b,g in k: xx,yy=x0+a,y0+b; ok=(xx>=0)&(xx<W)&(yy>=0)&(yy<H)&(g>.06)&(zz>.1); np.minimum.at(zb,(yy[ok]*W+xx[ok]),zz[ok])
    for a,b,g in k:
        xx,yy=x0+a,y0+b; ok=(xx>=0)&(xx<W)&(yy>=0)&(yy<H)&(zz>.1); n=yy[ok]*W+xx[ok]; near=zz[ok]<zb[n]*1.02+.03; n=n[near]; gg=(g[ok]*(1+0*zz[ok]))[near]; wt+=np.bincount(n,gg,H*W); c3=im[ok][near]
        for t in range(3): out[:,t]+=np.bincount(n,gg*c3[:,t],H*W)
    return (out/np.maximum(wt,1e-6)[:,None]).reshape(H,W,3).astype(np.float32),np.where(zb<1e8,zb,far).reshape(H,W).astype(np.float32),wt.reshape(H,W).astype(np.float32)
def between(A,ZA,B,ZB,i,j,k):
    """picture at k (0..1) between i and j; colours are the developed ones"""
    t=i+(j-i)*k; a,za,wa=move(A,ZA,i,t); b,zb,wb=move(B,ZB,j,t); wa=np.minimum(wa,1.)*(1-k); wb=np.minimum(wb,1.)*k; wa=wa*np.where((za>zb*1.04+.06)&(wb>.15*k),.03,1.); wb=wb*np.where((zb>za*1.04+.06)&(wa>.15*(1-k)),.03,1.); s=wa+wb; c=(a*wa[...,None]+b*wb[...,None])/np.maximum(s,1e-5)[...,None]; hole=(s<.02).astype(np.uint8)
    if hole.any(): c=cv2.inpaint((np.clip(c,0,1)*255).astype(np.uint8),hole,3,cv2.INPAINT_TELEA).astype(np.float32)/255*hole[...,None]+c*(1-hole[...,None])
    return c
if __name__=='__main__':
    import time; from encode import developed; P='/home/claude/film/low/E/E_%03d.exr'; g=[grade.load(P%i) for i in (0,2,4)]; z=[grade.depth(P%i) for i in (0,2,4)]; H,W=z[0].shape; f=LENS/36*W; p,R=cam(0)
    for y in (650,690): r=np.array([0,-(y-H/2+.5)/f,-1.]); w=R@r; t=-p[2]/w[2]; print('road at row',y,'planar',round(t,3),'radial',round(t*np.linalg.norm(r),3),'pass',np.median(z[0][y,20:200]))
    c=[developed('E',x) for x in g]; t=time.time(); m=between(c[0],z[0],c[2],z[2],0,4,.5); print('sec',round(time.time()-t,1),'error',np.abs(m-c[1]).mean(),'blend',np.abs(.5*c[0]+.5*c[2]-c[1]).mean()); cv2.imwrite('/tmp/film/dev/x.jpg',(np.vstack([c[1],m])[...,::-1]*255).clip(0,255).astype(np.uint8),[1,92])
