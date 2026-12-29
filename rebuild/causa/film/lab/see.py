import OpenEXR,numpy as np,cv2,sys,os
def load(p):
    f=OpenEXR.File(p); ch={}
    for part in f.parts:
        for k,c in part.channels.items():
            if c.pixels.ndim==3:
                for i in range(c.pixels.shape[2]): ch[k+'.'+'RGBA'[i] if c.pixels.shape[2]>1 else k]=c.pixels[...,i]
            else: ch[k]=c.pixels
    q=p[:-4]+'.npz'
    if os.path.exists(q): # a part of the picture that was taken again
        d=np.load(q); V='ViewLayer.'
        for c in range(int(d['n'])):
            a,b,x,y=d['s%d'%c]; m=d['a%d'%c].astype(np.float32); hard=m>.5
            for i,e in enumerate('RGB'): v=np.array(ch[V+'Combined.'+e]); v[a:b,x:y]=v[a:b,x:y]*(1-m)+d['c%d'%c][...,i]*m; ch[V+'Combined.'+e]=v
            for e,l in (('Depth.Z','z'),('Object Index.X','i')): v=np.array(ch[V+e]); v[a:b,x:y]=np.where(hard,d['%s%d'%(l,c)],v[a:b,x:y]); ch[V+e]=v
    return ch
def tm(c): # same curve as the page, roughly
    A=np.array([[.856627153315983,.0951212405381588,.0482516061458583],[.137318972929847,.761241990602591,.101439036467562],[.11189821299995,.0767994186031903,.811302368396859]]); B=np.linalg.inv(A)
    x=np.maximum(c@A.T,1e-7); x=np.clip((np.log2(x)+12.47393)/16.5,0,1); x2=x*x;x4=x2*x2; y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; y=np.maximum(y@B.T,0)**2.2
    S=.76; m=c.min(-1,keepdims=True); of=np.where(m<.08,m-6.25*m*m,.04); n=c-of; p=n.max(-1,keepdims=True); D=.24; q=1-D*D/(p+D-S); n=np.where(p<S,n,n*q/np.maximum(p,1e-6)); 
    o=n*.6+y*.4; l=(o@np.array([.2126,.7152,.0722]))[...,None]; o=np.clip(l+(o-l)*1.05,0,None); return np.clip(np.where(o<.0031308,o*12.92,1.055*o**(1/2.4)-.055),0,1)
if __name__=='__main__':
    ch=load(sys.argv[1]); print(sorted(ch)[:12]); g=lambda e:[ch[k] for k in ch if k.endswith(e)][0]
    ks=[k for k in ch if 'Combined' in k]; print(ks); rgb=np.stack([ch[[k for k in ks if k.endswith('.'+c)][0]] for c in 'RGB'],-1).astype(np.float32); a=ch[[k for k in ks if k.endswith('.A')][0]][...,None]
    H=rgb.shape[0]; y=np.linspace(1,0,H)[:,None,None]; bg=np.array([.90,.79,.67])*(1-y)+np.array([.62,.68,.80])*y; hz=int(H*210/360); bg=np.broadcast_to(bg,rgb.shape).copy(); bg[hz:]=np.array([.55,.60,.62]); z=ch[[k for k in ch if k.endswith('Depth.Z') or k.endswith('Depth.V')][0]][...,None]; f=1-np.exp(-np.maximum(z-45,0)*.0042); rgb=rgb*(1-f)+np.array([.86,.80,.72])*1.0*f*a; im=rgb+bg*(1-a); o=(tm(im)[...,::-1]*255).astype(np.uint8); 
    s=float(sys.argv[3]) if len(sys.argv)>3 else 1; cv2.imwrite(sys.argv[2],cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC),[1,92])
