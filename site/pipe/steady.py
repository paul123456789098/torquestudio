# the stand behind the race does not move. so all frames of the reel are one long exposure of it: the raw, not yet cleaned picture of each frame
# is moved to where the camera stood in the frame at hand and they are added up. what is left of the noise is real and small, nothing is invented
import sys,os,json,numpy as np,cv2; from night import rot
def layers(p):
    import OpenEXR
    ch={}
    with OpenEXR.File(p) as f:
        for q in f.parts: ch.update({k:v.pixels for k,v in q.channels.items()})
    g=lambda n:next(np.nan_to_num(np.asarray(ch[c]).astype('f'),nan=0,posinf=50) for c in ch if n in c)
    return g('Combined')[...,:3],g('Noisy')[...,:3],g('Mist').reshape(g('Combined').shape[:2])
def steady(paths,cam,f0,near,far,where,span=22.,k=3,log=print):
    fr=sorted(paths); L={}
    for f in fr: q=layers(paths[f]); L[f]=(q[0].astype('f2'),q[1].astype('f2'),q[2])
    H,W=L[fr[0]][2].shape; sky=near+(far-near)*.995; E=np.ones((k,k),'uint8')
    Dm={f:cv2.erode(np.where(L[f][2]>.995,900.,near+(far-near)*L[f][2]).astype('f'),E) for f in fr}; C={f:(np.array(cam[f-f0][:3],'f'),rot(cam[f-f0][3:7]).astype('f'),18/cam[f-f0][7]) for f in fr}
    xx,yy=np.meshgrid((np.arange(W,dtype='f')+.5)/W*2-1,1-(np.arange(H,dtype='f')+.5)/H*2); out={}
    for f in fr:
        c,Q,t=C[f]; r=np.stack([xx*t,yy*t*H/W,-np.ones_like(xx)],-1); r/=np.linalg.norm(r,axis=-1,keepdims=True); r=r@Q  # Q rows are the axes of the camera in the world
        P=c+r*Dm[f][...,None]; acc=np.zeros((H,W,3),'f'); ad=np.zeros((H,W,3),'f'); v2=np.zeros((H,W),'f'); ws=np.zeros((H,W),'f'); w2=np.zeros((H,W),'f'); LW=np.array([.27,.67,.06],'f')
        for g in fr:
            w=np.exp(-.5*((g-f)/span)**2)
            if w<.05 or (abs(g-f)>12 and (g-f)%4): continue
            c2,Q2,t2=C[g]; d=(P-c2); l=d@Q2.T; z=np.maximum(-l[...,2],1e-3); u=((l[...,0]/z/t2)*.5+.5)*W-.5; v=(.5-(l[...,1]/z/t2*W/H)*.5)*H-.5; e=np.linalg.norm(d,axis=-1)
            s=cv2.remap(Dm[g],u,v,cv2.INTER_NEAREST,borderValue=-1); ok=(np.abs(s-e)<.045*e+.02)&(s>0); ok=ok.astype('f')*w; n=cv2.remap(L[g][1].astype('f'),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=cv2.remap(L[g][0].astype('f'),u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); ql=cv2.remap(L[g][0].astype('f'),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=np.clip(q,ql*.72,ql*1.35+.002); n=np.maximum(n,0); n=np.minimum(n,8*q+.5); acc+=n*ok[...,None]; ad+=q*ok[...,None]; v2+=(n@LW)**2*ok; ws+=ok; w2+=ok*ok
        i_=np.maximum(ws,1e-6)[...,None]; a=acc/i_; b=ad/i_; ne=(ws*ws)/np.maximum(w2,1e-9); V=np.maximum(v2/i_[...,0]-(a@LW)**2,0); from long import detail; a=detail(a,b,V,ne,k=1.4); M=where(P,Dm[f]).astype('f')*(ws>1e-3)*np.clip((ne-2.5)/3,0,1); out[f]=(L[f][0],a.astype('f2'),M.astype('f2'),ne.astype('f2')); log(f,'exposures',round(float(np.median(out[f][3][M>0])),1),flush=True)
    return out
def race(P,D):
    # everything outside the running track
    r=np.where(np.abs(P[...,0])<42.2,np.abs(P[...,1]),np.hypot(np.abs(P[...,0])-42.2,P[...,1])); return ((r>46.7)|(P[...,2]>.7))&(D>11.5)&(D<890)
def film_of(U,cam,frames,near,far,where,span=40.,log=print):
    o=steady({f:U+f'_{f:04d}.exr' for f in frames},cam['cam'],cam['f0'],near,far,where,span=span,log=log); r={}
    for f in list(o):
        a,b,m,n=(x.astype('f') for x in o.pop(f))

        e=cv2.erode(m,np.ones((3,3),'uint8')); e=cv2.GaussianBlur(e,(0,0),1.1)*(m>0); lo=cv2.erode(a,np.ones((3,3),'uint8'))*.45; r[f]=np.maximum(a+(b-a)*e[...,None],lo).astype('f2')
    return r
