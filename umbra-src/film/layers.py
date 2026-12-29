# the flight in three layers: the runner and the water he tore off (with a stencil), the street behind, and how far the runner is.
# what the camera saw = runner + (1 - stencil) * street, exactly, so a true picture stays true and the pictures in between have nothing torn in them
import os,sys,numpy as np,cv2,OpenEXR
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import grade
from between import cam,O,D as DIST,LENS
from scipy.ndimage import distance_transform_edt as edt
def stencil(p):
    for q in OpenEXR.File(p).parts:
        for n,c in q.channels.items():
            if n.endswith('Combined'): return np.clip(c.pixels[...,3].astype(np.float32),0,1)
def split(C,B,a,d=.010):
    """C: picture, B: street alone, a: where the runner is; both developed, 0..1"""
    dark=(1-(C+d)/np.maximum(B,.03)).max(-1); dark=np.where(B.max(-1)>.03,dark,0); al=np.clip(np.maximum(a,dark),0,1).astype(np.float32); al=np.where(al<.012,0,al); F=np.clip(C-(1-al[...,None])*B,0,1); return F.astype(np.float32),al
def far(Z,a,gw=533):
    """distances of the runner, carried on smoothly past his edge, and the water hangs in the plane he turns in"""
    H,W=Z.shape; ok=(a>.92)&(Z<30); ok=cv2.erode(ok.astype(np.uint8),np.ones((3,3),np.uint8)); n,L,st,_=cv2.connectedComponentsWithStats(ok); ok=L==(1+np.argmax(st[1:,4])); q=1/np.clip(Z,1,60).astype(np.float32); q=np.where(ok,cv2.medianBlur(q,5),0).astype(np.float32); dist,ix=edt(~ok,return_indices=True); ext=q[ix[0],ix[1]]; pl=1/DIST; ext=cv2.GaussianBlur(ext,(0,0),3)*(dist>0)+q*(dist<=0); w=np.exp(-(np.maximum(0,dist-9)/26)**2); q=ext*w+pl*(1-w); q=np.where(ok,q,cv2.GaussianBlur(q.astype(np.float32),(0,0),1.5))
    gh=int(round(gw*H/W/2)*2); o=q[np.clip(((np.arange(gh)+.5)*H/gh).astype(int),0,H-1)][:,np.clip(((np.arange(gw)+.5)*W/gw).astype(int),0,W-1)]; return o.astype(np.float32)
Q0,Q1=1/18.,1/9.
def clean(C,B,a,wet):
    """the two pictures of the same street are never quite the same round a lamp: what is only that is not part of the runner. wet: share of water in front of the street"""
    k=np.ones((5,5),np.uint8); edge=np.stack([cv2.dilate(B[...,c],k)-cv2.erode(B[...,c],k) for c in range(3)],-1); t=np.clip((wet-.10)/.35,0,1)[...,None]; tol=.75*edge*(1-t); full=np.clip((wet-.42)/.36,0,1); full=full*full*(3-2*full); dark=(1-(C+.010+tol)/np.maximum(B,.03)).max(-1); dark=np.where(B.max(-1)>.03,dark,0); by=cv2.GaussianBlur(cv2.dilate((a>.05).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),4); dark=np.clip(dark,0,1)*np.clip(np.maximum(by,wet/.05),0,1); al=np.clip(np.maximum(np.maximum(a,full),dark),0,1); # a lamp may only be dimmed by the shoe next to it or by water
    al=np.where(al<.012,0,al).astype(np.float32); R=C-(1-al[...,None])*B; out=(1-np.clip(np.maximum(a*1.02,full),0,1))[...,None]; F=np.clip(R-out*np.minimum(tol,.14)-out*.006,0,1); return F.astype(np.float32),al
def water(ZE,ZP): m=((ZE<ZP*.965)&(ZE<40)).astype(np.float32); return cv2.GaussianBlur(cv2.blur(m,(9,9)),(0,0),2.2)
def flight(src,ids,name='E',crf=22,pcrf=28,key=8,cache='/tmp/film/lay/',scale=1.):
    import encode as X; os.makedirs(cache,exist_ok=True); sm=[]; W=H=None
    for i in ids:
        f=cache+'%03d.npz'%i
        if not os.path.exists(f): C=X.developed('E',grade.clean(src+'E/E_%03d.exr'%i)); B0=X.developed('E',grade.clean(src+'P/P_%03d.exr'%i)); zp=grade.depth(src+'P/P_%03d.exr'%i); up=lambda x,m: x if x.shape[:2]==C.shape[:2] else cv2.resize(x.astype(np.float32),(C.shape[1],C.shape[0]),interpolation=m); B=np.clip(up(B0,cv2.INTER_CUBIC),0,1); a=stencil(src+'K/K_%03d.exr'%i); F,al=clean(C,B,a,water(grade.depth(src+'E/E_%03d.exr'%i),up(zp,cv2.INTER_NEAREST))); q=far(grade.depth(src+'K/K_%03d.exr'%i),a); u=lambda x: (np.clip(x,0,1)*65535+.5).astype(np.uint16); np.savez(f,F=u(F),a=u(al),B=u(B0),q=q)
    L=lambda i: np.load(cache+'%03d.npz'%i); d=d0=L(ids[0]); H,W=d['a'].shape; w,h=int(W*scale)//2*2,int(H*scale)//2*2; sw=240; sh=int(round(sw*h/w/2)*2); rs=lambda x: x if (w,h)==(W,H) else cv2.resize(x,(w,h),interpolation=cv2.INTER_LANCZOS4)
    def fg():
        for i in ids:
            d=L(i); F,a,B=(d[k].astype(np.float32)/65535 for k in 'FaB'); B=B if B.shape==F.shape else np.clip(cv2.resize(B,(F.shape[1],F.shape[0]),interpolation=cv2.INTER_CUBIC),0,1); c=F+(1-a[...,None])*B; sm.append((np.clip(cv2.resize(c,(sw,sh),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)); yield np.vstack([np.clip(rs(F),0,1),np.repeat(np.clip(rs(a),0,1)[...,None],3,2)])
    f=X.av1(fg(),w,h*2,crf,key,name); PH,PW=d0['B'].shape[:2]; p=X.av1((L(i)['B'].astype(np.float32)/65535 for i in ids),PW,PH,pcrf,key,name+'_street'); gh,gw=d['q'].shape; dl=X.av1((np.pad(np.clip((L(i)['q']-Q0)/(Q1-Q0),0,1),((0,0),(0,1)),mode='edge') for i in ids),gw+1,gh,12,key,name+'_far',gray=True); cols=min(16,4096//sw)
    X.pack(name,dict(n=len(ids),ids=list(ids),w=w,h=h,key=key,codec='av01.0.12M.10',sw=sw,sh=sh,cols=cols,near=1/Q1,far=1/Q0,lay=1,sx=.12,pw=PW,ph=PH,dw=gw+1,dh=gh),dict(f=f,p=p,d=dl,s=X.avif(X.strip(sm,cols),52)))
if __name__=='__main__':
    P='/home/claude/film/low/'
    if sys.argv[1]=='pack': ids=[i for i in range(0,90) if all(os.path.exists(P+f'{k}/{k}_{i:03d}.exr') for k in 'EPK')]; print(len(ids),ids); flight(P,ids,*(sys.argv[2:3] or ['E'])); sys.exit()
    from encode import developed
    i=int(sys.argv[1]); C=developed('E',grade.load(P+'E/E_%03d.exr'%i)); B=developed('E',grade.load(P+'P/P_%03d.exr'%i)); a=stencil(P+'K/K_%03d.exr'%i); F,al=clean(C,B,a,water(grade.depth(P+'E/E_%03d.exr'%i),grade.depth(P+'P/P_%03d.exr'%i))); Z=grade.depth(P+'K/K_%03d.exr'%i); q=far(Z,a); e=np.abs(F+(1-al[...,None])*B-C); print('error',e.max(),e.mean(),'q',q.min(),q.max())
    g=lambda x: np.dstack([x]*3); v=np.vstack([np.hstack([C,F+(1-al[...,None])*B]),np.hstack([F,g(al)])]); cv2.imwrite('/tmp/film/layers.jpg',(np.clip(v,0,1)[...,::-1]*255).astype(np.uint8),[1,90])
