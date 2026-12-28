# fills -> webp: colour with a cut-out, light of three directions, slope + sky, height
import sys,os,cv2,numpy as np
from PIL import Image
D=sys.argv[1]; O=sys.argv[2] if len(sys.argv)>2 else '/home/claude/torquestudio/re/undergrove/assets'; W=int(sys.argv[3]) if len(sys.argv)>3 else 768; ids=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '1,2,3,4,5').split(',')]
H=int(round(W*142/58)); tot=0
def rd(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535
def sv(n,a,q,s=(W,H)):
    global tot; a=cv2.resize(a,s,interpolation=cv2.INTER_AREA); a=(a.clip(0,1)*255+.5).astype(np.uint8); a=a[...,[2,1,0,3]] if a.shape[2]==4 else a[...,::-1]; p=f'{O}/{n}.avif'; Image.fromarray(a).save(p,'AVIF',quality=q,subsampling='4:2:0' if a.shape[2]==4 else '4:4:4',speed=4,max_threads=2); k=os.path.getsize(p)//1024; tot+=k; return k
def srgb(c): return np.where(c<.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
for i in ids:
    a=rd(f'{D}/fill{i}_alb.png'); m=a[...,3]; al=a[...,:3]/np.maximum(m,1e-3)[...,None]
    # let the colour run out past the silhouette so nothing dark bleeds in
    k=(m>.5).astype(np.uint8); fil=al.copy(); w=k.astype(np.float32)[...,None]; b=al*w
    for r in(3,7,15,31): bb=cv2.blur(b,(r,r)); ww=cv2.blur(w,(r,r)); ww=ww[...,None] if ww.ndim==2 else ww; g=bb/np.maximum(ww,1e-4); e=(k==0)&(ww[...,0]>1e-3); fil[e]=g[e]; k=(k|e).astype(np.uint8); b=fil*k[...,None]; w=k.astype(np.float32)[...,None]
    al=fil/.45*1.0*.45; dirs=rd(f'{D}/fill{i}_dir.png')[...,:3]/.45; sky=rd(f'{D}/fill{i}_sky.png')[...,0]/.45; n=rd(f'{D}/fill{i}_nrm.png')[...,:3]; h=rd(f'{D}/fill{i}_hgt.png')
    hh=h[...,0]/np.maximum(h[...,3],1e-3); hh=np.where(h[...,3]>.5,hh,0); hh=cv2.erode(hh,np.ones((3,3)))
    s=[sv(f'fill{i}_a',np.concatenate([srgb(al*1.6),m[...,None]],-1),64), sv(f'fill{i}_l',np.sqrt(dirs/1.3),60), sv(f'fill{i}_n',np.stack([np.sqrt(sky/1.1),n[...,1],n[...,2]],-1),58,(W*3//4,H*3//4)), sv(f'fill{i}_h',np.repeat(cv2.GaussianBlur(hh,(0,0),2.0)[...,None],3,-1),80,(216,528))]; print(i,s)
print('total KB',tot)
