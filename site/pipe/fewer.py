# fewer balls: the streams that fly by the lens and most of the far ones are taken out of the filmed frames. in the first scene the place behind them is known from one long exposure, in the climb it is read from the neighbouring frames
import sys,json,base64,numpy as np,cv2
from night import rot
SITE='/home/claude/work/site'; _d=json.load(open(SITE+'/src/balls.json')); _H=np.frombuffer(base64.b64decode(_d['b']),'<i2').reshape(-1,_d['k'],3)/_d['q']; K,HK,N,R=_d['k'],_d['hk'],_d['n'],.46
KEEP=(3,4,8)
def clock(f): return f/80 if f<=0 else f/80+11.5*min(1,f/64)**2.5
def at(f,n):
    if f>=74: return None
    k,i=divmod(n,K); x=(clock(f)+_d['hph'][i]+k*_d['per'])*_d['fps']; j=int(x)
    if j<1 or j>=N-1: return None
    t=x-j; return _H[j,i]*(1-t)+_H[j+1,i]*t
_R={}
def small_rays(cam,W,H,k=4):
    q=(tuple(cam),W,H)
    if q not in _R:
        if len(_R)>40: _R.pop(next(iter(_R)))
        w,h=W//k,H//k; t=18/cam[7]; x=((np.arange(w,dtype='f')+.5)/w*2-1)*t; y=(1-(np.arange(h,dtype='f')+.5)/h*2)*t*H/W; X,Y=np.meshgrid(x,y); D=np.stack([X,Y,-np.ones_like(X)],-1); _R[q]=D/np.linalg.norm(D,axis=-1,keepdims=True)
    return _R[q]
def discs(f,cam,W,H,lanes,grow=1.,pad=0.,blur=.5,sub=5,zone=False):
    # where the balls of some streams are in a frame, with their way during the open shutter. 8 bit, soft by a pixel. the near ones are measured ray by ray, far off the axis a ball is no circle
    C=np.array(cam[:3]); Q=rot(cam[3:7]).T; t=18/cam[7]; m=np.zeros((H,W),'uint8'); near=None; px=2*t/W
    for n in range(K*HK):
        if n%K not in lanes: continue
        a=at(f,n); b=at(f+1,n)
        if a is None: continue
        if b is None or abs(b[2]-a[2])>4: b=a
        for s in np.linspace(0,blur,sub):
            e=(a+(b-a)*s-C)@Q; z=-e[2]; l=float(np.linalg.norm(e))
            if z<-.6 or l<.5: continue
            if l<9:
                D=small_rays(cam,W,H); bb=D@e.astype('f'); g=np.sqrt(np.maximum(l*l-bb*bb,0)); w=(R*grow+pad*px*l); k=np.where(bb>0,np.clip((w-g)/(px*4*l)+.5,0,1),0); near=k if near is None else np.maximum(near,k); continue
            if z<.55: continue
            x=(.5+.5*e[0]/z/t)*W; y=(.5-.5*e[1]/z/t*W/H)*H; r=R/np.sqrt(max(z*z-R*R,.05))/t*W/2*np.sqrt(1+(e[0]/z)**2+(e[1]/z)**2)**.5; r=r*grow+pad
            if -r<x<W+r and -r<y<H+r: cv2.circle(m,(int(x*16),int(y*16)),int(r*16),255,-1,cv2.LINE_AA,4)
    if near is not None and near.max()>0: m=np.maximum(m,(cv2.resize(near,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype('uint8'))
    return m
import os,film as F
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'
_C=None
def cams():
    global _C
    if _C is None: _C=json.load(open('/home/claude/work/film/out/cam_b.json'))['cam']
    return _C
def rays(cam,W,H):
    t=18/cam[7]; x=((np.arange(W,dtype='f')+.5)/W*2-1)*t; y=(1-(np.arange(H,dtype='f')+.5)/H*2)*t*H/W; X,Y=np.meshgrid(x,y); D=np.stack([X,Y,-np.ones_like(X)],-1)@rot(cam[3:7]).astype('f'); return D/np.linalg.norm(D,axis=-1,keepdims=True)
def to_px(P,cam,W,H):
    e=(P-np.array(cam[:3],'f'))@rot(cam[3:7]).T.astype('f'); t=18/cam[7]; z=np.maximum(-e[...,2],1e-3); return ((.5+.5*e[...,0]/z/t)*W-.5).astype('f'),((.5-.5*e[...,1]/z/t*W/H)*H-.5).astype('f'),np.linalg.norm(e,axis=-1)
def mid(f,n,blur=.5):
    a=at(f,n)
    if a is None: return None
    b=at(f+1,n); b=a if b is None or abs(b[2]-a[2])>4 else b; return a+(b-a)*blur/2
def mend(f,x,cam,rest,keep,get,cam_of,W,H,step):
    # a ball that stays, but had one of the others before it: its light is taken from the nearest frame in which it stood free, point by point of the ball
    hid=discs(f,cam,W,H,rest,1.05,2); 
    for n in range(K*HK):
        if n%K not in keep: continue
        c=mid(f,n)
        if c is None: continue
        me=np.zeros((H,W),'uint8'); e=(c-np.array(cam[:3]))@rot(cam[3:7]).T; z=-e[2]; t=18/cam[7]
        if z<.6: continue
        px=(.5+.5*e[0]/z/t)*W; py=(.5-.5*e[1]/z/t*W/H)*H; r=R/z/t*W/2*1.25+3
        if not(-r<px<W+r and -r<py<H+r): continue
        x0,x1,y0,y1=int(max(0,px-r)),int(min(W,px+r+1)),int(max(0,py-r)),int(min(H,py+r+1))
        if x1-x0<3 or y1-y0<3: continue
        # is the one before it nearer
        cv2.circle(me,(int(px*16),int(py*16)),int(r/1.25*16),255,-1,cv2.LINE_AA,4); near=False; q=np.zeros((H,W),'uint8')
        for k in range(K*HK):
            if k%K not in rest: continue
            p=mid(f,k)
            if p is None: continue
            l=(p-np.array(cam[:3]))@rot(cam[3:7]).T
            if -l[2]<.55 or -l[2]>z: continue
            u=(.5+.5*l[0]/-l[2]/t)*W; v=(.5-.5*l[1]/-l[2]/t*W/H)*H; s=R/-l[2]/t*W/2*1.12+4
            if (u-px)**2+(v-py)**2<(s+r)**2: cv2.circle(q,(int(u*16),int(v*16)),int(s*16),255,-1,cv2.LINE_AA,4); near=True
        if not near: continue
        bad=(q[y0:y1,x0:x1]/255.)*(me[y0:y1,x0:x1]>0)
        if bad.sum()<4: continue
        D=rays(cam,W,H)[y0:y1,x0:x1] if False else None
        yy,xx=np.mgrid[y0:y1,x0:x1].astype('f'); d=np.stack([((xx+.5)/W*2-1)*t,(1-(yy+.5)/H*2)*t*H/W,-np.ones_like(xx)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); d=d@rot(cam[3:7]).astype('f'); w=(c-np.array(cam[:3])).astype('f'); b=d@w; u=d*b[...,None]-w; g=np.linalg.norm(u,axis=-1); s=np.sqrt(np.maximum(R*R-g*g,0)); P=np.where((g<R*.985)[...,None],d*(b-s)[...,None]-w,u/np.maximum(g,1e-5)[...,None]*R*.985)
        left=bad.copy(); acc=np.zeros(bad.shape+(3,),'f'); 
        for dg in (step,-step,2*step,-2*step,3*step,-3*step,4*step,-4*step,5*step,-5*step):
            g_=f+dg; cg=mid(g_,n)
            if cg is None: continue
            y=get(g_)
            if y is None: continue
            cm=cam_of(g_); uu,vv,_=to_px(P+cg.astype('f'),cm,W,H); free=cv2.remap(discs(g_,cm,W,H,rest,1.08,3),uu,vv,cv2.INTER_LINEAR,borderValue=255)/255.; s_=cv2.remap(y,uu,vv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=left*(1-free); acc+=s_*k[...,None]; left-=k
            if left.max()<.05: break
        ok=np.clip(bad-left,0,1); a=(ok*np.clip(me[y0:y1,x0:x1]/255.,0,1))[...,None]; z_=x[y0:y1,x0:x1]; x[y0:y1,x0:x1]=z_*(1-a)+acc/np.maximum(ok,1e-3)[...,None]*a
    return x
_P={}
def plate(W=2560,H=1400):
    if (W,H) not in _P:
        from steady import layers
        a,n,m=layers(U+'AP_-120.exr'); n=np.minimum(n,4*a+.3); p=np.maximum(a+(n-a)*.35,0); _P[W,H]=(cv2.resize(p,(W,H),interpolation=cv2.INTER_AREA),cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST))
    return _P[W,H]
_L={}
def raw(p):
    if p not in _L:
        if not os.path.exists(p): return None
        if len(_L)>16: _L.pop(next(iter(_L)))
        _L[p]=F.load(p)
    return _L[p]
def lay_A(f,x,m,keep=KEEP):
    # the loop: the place itself is one long exposure, only the balls that stay and the shade under them come from the frame
    H,W=m.shape; cam=cams()[0]; rest=[i for i in range(K) if i not in keep]; p,mp=plate(W,H); G=lambda g:(lambda q:None if q is None else q[0])(raw(U+f'A9_{(g+120)%120-120:04d}.exr'))
    x=mend(f,x.copy(),cam,rest,keep,G,lambda g:cam,W,H,4); out_=cv2.GaussianBlur(discs(f,cam,W,H,rest,1.06,3)/255.,(0,0),1.2); kb=discs(f,cam,W,H,keep,1.0,1)/255.; kz=cv2.GaussianBlur(discs(f,cam,W,H,keep,2.4,6)/255.,(0,0),9)*(1-out_); w=np.maximum(kz,kb).astype('f'); k=discs(f,cam,W,H,keep,1.03,1)>127; return p*(1-w[...,None])+x*w[...,None],np.where(k,m,mp).astype('f')
def ball_depth(f,m,cam,keep,near=.5,far=206.):
    # the balls that stay are where the physics says, whatever flew before them
    H,W=m.shape; t=18/cam[7]; m=m.copy(); L=[]
    for n in range(K*HK):
        if n%K in keep:
            c=mid(f,n)
            if c is not None: e=(c-np.array(cam[:3]))@rot(cam[3:7]).T; L.append((-e[2],e))
    for z,e in sorted(L,key=lambda q:-q[0]):
        if z<.6: continue
        px=(.5+.5*e[0]/z/t)*W; py=(.5-.5*e[1]/z/t*W/H)*H; r=R/z/t*W/2*1.2+2; x0,x1,y0,y1=int(max(0,px-r)),int(min(W,px+r+1)),int(max(0,py-r)),int(min(H,py+r+1))
        if x1<=x0 or y1<=y0: continue
        yy,xx=np.mgrid[y0:y1,x0:x1].astype('f'); d=np.stack([((xx+.5)/W*2-1)*t,(1-(yy+.5)/H*2)*t*H/W,-np.ones_like(xx)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); b=d@e.astype('f'); g2=float(e@e)-b*b; hit=g2<(R*1.01)**2; dist=b-np.sqrt(np.maximum(R*R-g2,0)); old=near+(far-near)*m[y0:y1,x0:x1]; hit&=dist<old+.6; m[y0:y1,x0:x1]=np.where(hit,(dist-near)/(far-near),m[y0:y1,x0:x1])
    return m
_D={}
def px_remap(img,u,v,mode,border=0):
    n=len(u); pad=(-n)%4096; uu=np.pad(u.astype('f'),(0,pad),constant_values=-9).reshape(-1,4096); vv=np.pad(v.astype('f'),(0,pad),constant_values=-9).reshape(-1,4096); q=cv2.remap(img,uu,vv,mode,borderValue=border); return q.reshape((-1,)+img.shape[2:])[:n]
def land_on(C,D,d0,src,W2,H2,far=206.,it=7):
    # where a line of sight meets the surface another frame has seen. src: its camera, its distances, its balls. gives the distance and how sure it is
    cm,dm,mk=src; C2=np.array(cm[:3],'f'); t2=18/cm[7]; Q2=rot(cm[3:7]).astype('f'); d=d0.copy()
    for i in range(it+1):
        sky=d>far*.97; P=C+D*np.where(sky,900.,d)[:,None]; u,v,e=to_px(P,cm,W2,H2)
        if i==it: break
        s=px_remap(dm,u,v,cv2.INTER_NEAREST,0.); r=np.stack([((u+.5)/W2*2-1)*t2,(1-(v+.5)/H2*2)*t2*H2/W2,-np.ones_like(u)],-1); r/=np.linalg.norm(r,axis=-1,keepdims=True); q=C2+(r@Q2)*s[:,None]; nd=((q-C)*D).sum(-1); d=np.where(s>far*.97,far,np.where(s>0,np.clip(nd,.4,far),d))
    s=px_remap(dm,u,v,cv2.INTER_NEAREST,0.); sky=d>far*.97; err=np.where(sky,np.where(s>far*.97,0.,9.),np.abs(s-e)/np.maximum(e,1)); inside=(u>1)&(u<W2-2)&(v>1)&(v<H2-2); free=px_remap(mk,u,v,cv2.INTER_LINEAR,255.)<30; return d,inside&free&(err<.02)&(s>0)
def bare_depth(f,near=.5,far=206.):
    # the distances of a frame of the climb without any ball: every line of sight behind a ball is followed until it meets a surface that a neighbour has seen
    if f in _D: return _D[f]
    if len(_D)>26: _D.pop(next(iter(_D)))
    x,m=raw(U+f'B9_{f:04d}.exr'); H,W=m.shape; cam=cams()[f]; mk=discs(f,cam,W,H,range(K),1.08,4)>40; d=np.where(m>.995,far,near+(far-near)*m).astype('f'); from bare import fill; q=1/np.sqrt(np.maximum(d,.3)); q=np.where(mk,fill(q.astype('f'),~mk),q); d0=np.minimum(1/np.maximum(q*q,1e-6),far).astype('f'); ys,xs=np.where(mk); out=np.where(mk,d0,d)
    if len(ys):
        C=np.array(cam[:3],'f'); D=rays(cam,W,H)[ys,xs]; best=np.full(len(ys),1e9,'f'); S=[]
        if f<=40: p,mp=plate(2560,1400); S.append(((cams()[0],np.where(mp>.995,far,near+(far-near)*mp).astype('f'),np.zeros((1400,2560),'f')),2560,1400))
        for dg in (4,-4,8,-8,14,-14,20,-20):
            g=f+dg
            if 0<=g<=80 and os.path.exists(U+f'B9_{g:04d}.exr'): y,mg=raw(U+f'B9_{g:04d}.exr'); S.append(((cams()[g],np.where(mg>.995,far,near+(far-near)*mg).astype('f'),discs(g,cams()[g],W,H,range(K),1.10,4).astype('f')),W,H))
        todo=np.ones(len(ys),bool)
        for src,w2,h2 in S:
            i=np.where(todo)[0]
            if len(i)==0: break
            b=np.full(len(i),1e9,'f')
            for init in (d0[ys[i],xs[i]],np.full(len(i),far,'f'),d0[ys[i],xs[i]]*.6):
                r,ok=land_on(C,D[i],init.astype('f'),src,w2,h2,far); b=np.where(ok&(r<b),r,b)
            g=b<1e8; best[i[g]]=b[g]; todo[i[g]]=False
        k=best<1e8; out[ys[k],xs[k]]=best[k]; f_=np.zeros_like(mk); f_[ys[~k],xs[~k]]=True
        if f_.any(): q=1/np.sqrt(np.maximum(out,.3)); q=np.where(f_,fill(q.astype('f'),~f_),q); out=np.where(f_,np.minimum(1/np.maximum(q*q,1e-6),far),out)
    _D[f]=out.astype('f'); return _D[f]
def lay_B1(f,x,m,keep=KEEP,near=.5,far=206.):
    H,W=m.shape; cam=cams()[f]; rest=[i for i in range(K) if i not in keep]
    if f>=74: return x,m
    G=lambda g:(lambda q:None if q is None else q[0])(raw(U+f'B9_{g:04d}.exr') if 0<=g<=80 else None); x=mend(f,x.copy(),cam,rest,keep,G,lambda g:cams()[g],W,H,2)
    out_=discs(f,cam,W,H,rest,1.12,5)/255.; d=bare_depth(f); need=out_>.02; ys,xs=np.where(need)
    if len(ys)==0: return x,m
    D=rays(cam,W,H)[ys,xs]; P=np.array(cam[:3],'f')+D*d[ys,xs][:,None]; sky=d[ys,xs]>far*.98; acc=np.zeros((len(ys),3),'f'); ws=np.zeros(len(ys),'f')
    if sky.any(): from more_sky import sky_dir; q=D[sky].astype('f8'); n_=len(q); q=np.concatenate([q,np.tile([[0,0,1.]],((-n_)%4096,1))]); acc[sky]=sky_dir(q.reshape(-1,4096,3)).reshape(-1,3)[:n_]*.58; ws[sky]=1
    # one moment for one place: the nearest in which it stood free. a mean of many would be soft
    for dg in (2,-2,4,-4,6,-6,8,-8,10,-10,12,-12,16,-16,20,-20,24,-24):
        g=f+dg
        if not 0<=g<=80 or not os.path.exists(U+f'B9_{g:04d}.exr'): continue
        y=G(g); cm=cams()[g]; Q=np.where(sky[:,None],np.array(cm[:3],'f')+D*900,P); u,v,e=to_px(Q,cm,W,H); a=discs(g,cm,W,H,range(K),1.16,7); u2,v2=u.reshape(1,-1),v.reshape(1,-1); inside=(u>1)&(u<W-2)&(v>1)&(v<H-2)
        n=u2.shape[1]; pad=(-n)%4096; uu=np.pad(u2[0],(0,pad),constant_values=-9).reshape(-1,4096); vv=np.pad(v2[0],(0,pad),constant_values=-9).reshape(-1,4096)
        fr=1-cv2.remap(a,uu,vv,cv2.INTER_LINEAR,borderValue=255).ravel()[:n]/255.; dg_=cv2.remap(bare_depth(g),uu,vv,cv2.INTER_NEAREST,borderValue=0).ravel()[:n]; s=cv2.remap(y,uu,vv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:n]
        ok=np.where(sky,dg_>far*.9,np.abs(dg_-e)<.05*e+.3)&inside; w=((fr>.97)&ok&(ws<.5)).astype('f'); s=np.clip(cv2.remap(y,uu,vv,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).reshape(-1,3)[:n],s*.7,s*1.4+.002); acc+=s*w[:,None]; ws+=w
    if f<=34:
        p,mp=plate(2560,1400); cm=cams()[0]; Q=np.where(sky[:,None],np.array(cm[:3],'f')+D*900,P); u,v,e=to_px(Q,cm,2560,1400); n=len(u); pad=(-n)%4096; uu=np.pad(u,(0,pad),constant_values=-9).reshape(-1,4096); vv=np.pad(v,(0,pad),constant_values=-9).reshape(-1,4096); dg_=cv2.remap(np.where(mp>.995,far,near+(far-near)*mp).astype('f'),uu,vv,cv2.INTER_NEAREST,borderValue=0).ravel()[:n]; s=cv2.remap(p,uu,vv,cv2.INTER_LINEAR).reshape(-1,3)[:n]; ok=np.where(sky,dg_>far*.9,np.abs(dg_-e)<.05*e+.3)&(u>1)&(u<2558)&(v>1)&(v<1398); w=(ok&(ws<.5)).astype('f'); acc+=s*w[:,None]; ws+=w
    y=x.copy(); good=ws>1e-3; z=acc/np.maximum(ws,1e-6)[:,None]; c=np.zeros((H,W,3),'f'); h=np.zeros((H,W),'f'); c[ys[good],xs[good]]=z[good]; h[ys[good],xs[good]]=1; left=need&(h<.5)
    if left.any():
        from bare import fill
        k=(~need)|(h>.5); base=np.where(need[...,None],c,x)
        for j in range(3): c[...,j]=np.where(left,fill(np.log(np.maximum(base[...,j],1e-4)).astype('f')+10,k)-10,np.log(np.maximum(c[...,j],1e-4))); c[...,j]=np.exp(c[...,j])
    kb=discs(f,cam,W,H,keep,1.0,1)/255.; w=np.clip(cv2.GaussianBlur(out_.astype('f'),(0,0),1.0)*1.25,0,1)*(1-kb); w=np.where(need,w,0)[...,None]; y=x*(1-w)+c*w; dm=np.where(need,(d-near)/(far-near),m); return y,ball_depth(f,np.clip(dm,0,1).astype('f'),cam,keep)
