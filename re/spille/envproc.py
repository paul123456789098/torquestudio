# half-sphere panorama -> prefiltered levels (GGX), coverage in alpha, SH for the diffuse part
import sys,numpy as np,cv2,json
from exrio import load
from numba import njit,prange
@njit(parallel=True,fastmath=True)
def pref(src,cov_only,rough,size,ns,lods,offs,dims,seed):
    # src: concatenated mip pyramid (n,3)
    out=np.zeros((size,size,4),np.float32); a=rough*rough
    for j in prange(size):
        for i in range(size):
            az=((i+.5)/size-.5)*np.pi; el=(.5-(j+.5)/size)*np.pi
            n0=np.sin(-az)*np.cos(el); n1=np.sin(el); n2=np.cos(az)*np.cos(el)
            # tangent frame
            if abs(n1)<.99: u0,u1,u2=0.,1.,0.
            else: u0,u1,u2=1.,0.,0.
            t0=u1*n2-u2*n1; t1=u2*n0-u0*n2; t2=u0*n1-u1*n0; l=1/np.sqrt(t0*t0+t1*t1+t2*t2); t0*=l;t1*=l;t2*=l
            b0=n1*t2-n2*t1; b1=n2*t0-n0*t2; b2=n0*t1-n1*t0
            r=g=b=0.; w=0.; c=0.
            for k in range(ns):
                e1=(k+.5)/ns; e2=(k*0.6180339887+((i*7+j*13)%64)/64.)%1.
                ct=np.sqrt((1-e1)/(1+(a*a-1)*e1)); st=np.sqrt(max(0.,1-ct*ct)); ph=2*np.pi*e2
                hx=st*np.cos(ph); hy=st*np.sin(ph)
                h0=hx*t0+hy*b0+ct*n0; h1=hx*t1+hy*b1+ct*n1; h2=hx*t2+hy*b2+ct*n2
                d=n0*h0+n1*h1+n2*h2; l0=2*d*h0-n0; l1=2*d*h1-n1; l2=2*d*h2-n2
                nl=l0*n0+l1*n1+l2*n2
                if nl<=0: continue
                w+=nl
                if l2<=0: continue
                c+=nl
                D=a*a/(np.pi*((ct*ct*(a*a-1)+1)**2)); pdf=D*.25+1e-6
                sa=1/(ns*pdf); texel=(np.pi/dims[0])**2
                lod=.5*np.log2(max(1.,sa/texel))+.5; L=int(min(max(lod,0),len(dims)-1)); S=dims[L]
                aa=np.arctan2(-l0,l2)/np.pi+.5; vv=.5-np.arcsin(max(-1.,min(1.,l1)))/np.pi
                fx=aa*S-.5; fy=vv*S-.5; x0=int(np.floor(fx)); y0=int(np.floor(fy)); tx=fx-x0; ty=fy-y0
                x1=min(S-1,max(0,x0+1)); y1=min(S-1,max(0,y0+1)); x0=min(S-1,max(0,x0)); y0=min(S-1,max(0,y0)); o=offs[L]
                for ch in range(3):
                    v=(src[o+y0*S+x0,ch]*(1-tx)+src[o+y0*S+x1,ch]*tx)*(1-ty)+(src[o+y1*S+x0,ch]*(1-tx)+src[o+y1*S+x1,ch]*tx)*ty
                    if ch==0: r+=v*nl
                    elif ch==1: g+=v*nl
                    else: b+=v*nl
            out[j,i,0]=r/w; out[j,i,1]=g/w; out[j,i,2]=b/w; out[j,i,3]=c/w
    return out
def sh9(im):
    S=im.shape[0]; j,i=np.mgrid[0:S,0:S]; az=((i+.5)/S-.5)*np.pi; el=(.5-(j+.5)/S)*np.pi
    x=np.sin(-az)*np.cos(el); y=np.sin(el); z=np.cos(az)*np.cos(el); dw=np.cos(el)*(np.pi/S)**2
    B=[.282095*np.ones_like(x),.488603*y,.488603*z,.488603*x,1.092548*x*y,1.092548*y*z,.315392*(3*z*z-1),1.092548*x*z,.546274*(x*x-y*y)]
    return [[float((im[...,c]*b*dw).sum()) for c in range(3)] for b in B]
if __name__=='__main__':
    U='/mnt/user-data/uploads/claude-blend/out/re_spille/'; meta={}
    for nm in sys.argv[1:]:
        im=load(U+f'pano_{nm}.exr'); print(nm,im.shape,'max',im.max(),'mean',im.mean((0,1)),'p99.9',np.percentile(im,99.9))
        S=2048; im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA) if im.shape[0]!=S else im
        clampv=float(np.percentile(im,99.97)); im=np.minimum(im,max(clampv,24.))
        pyr=[im]; 
        while pyr[-1].shape[0]>8: pyr.append(cv2.resize(pyr[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        dims=np.array([p.shape[0] for p in pyr]); offs=np.concatenate([[0],np.cumsum(dims**2)[:-1]]); src=np.concatenate([p.reshape(-1,3) for p in pyr]).astype(np.float32)
        rl=[0,.12,.22,.36,.52,.74,1.0]; levels=[np.dstack([im,np.ones((S,S),np.float32)])]
        for k in range(1,7): levels.append(pref(src,0,rl[k],S>>k,400 if k<3 else 900,0,offs,dims,0)); print('level',k,levels[-1].shape,levels[-1][...,3].min())
        R=float(max(l[...,:3].max() for l in levels)); meta[nm]={'range':R,'sh':sh9(im)}
        # atlas: level0 at (0,0) 2048x2048, others stacked below: x offset runs along y=2048
        A=np.zeros((S+S//2,S,4),np.float32); A[:S]=levels[0]; x=0
        for k in range(1,7): s=S>>k; A[S:S+s,x:x+s]=levels[k]; x+=s
        enc=np.clip(A[...,:3]/R,0,1)**(1/3.); enc=np.round(enc*255).astype(np.uint8)
        cv2.imwrite(f'env_{nm}.png',enc[...,::-1]); cv2.imwrite(f'env_{nm}_a.png',np.round(A[S:,:,3]*255).astype(np.uint8))
    json.dump(meta,open('env_'+'_'.join(sys.argv[1:])+'.json','w')); print(json.dumps(meta)[:600])
