# every picture of the page from its original, with nothing lost: web/lossless/ is laid over web/data/ by  node build.mjs one lossless
import os, shutil; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import sys, numpy as np, cv2
sys.path.insert(0,ROOT+'/tools'); from packback import backdrop; import originals; originals.need()
D=ROOT+'/web/data/'; L=ROOT+'/web/lossless/'; os.makedirs(L+'tex',exist_ok=True); T=0; B=ROOT+'/bakes/'
def psnr(a,b): d=a.astype(np.float64)-b; m=(d*d).mean(); return 99 if m==0 else 10*np.log10(65025/m)
def put(n,a):      # and how far the packed one is from it
    global T; a=cv2.merge([a]*3) if a.ndim==2 else a; o=cv2.imread(L+n) if os.path.exists(L+n) else None
    if o is None or o.shape!=a.shape or (o!=a).any(): cv2.imwrite(L+n,a,[cv2.IMWRITE_WEBP_QUALITY,101])
    q=cv2.imread(L+n); assert (q==a).all(),n
    p=cv2.imread(D+n); s=os.path.getsize(L+n); T+=s; print(f"{n:24} {a.shape[1]}x{a.shape[0]}  {os.path.getsize(D+n)/1024:7.0f} KB -> {s/1024:7.0f} KB   packed one is {psnr(p,a):.1f} dB from it")
for n in ('cloth_h','wear_s','wear_m','wear_d','leather_h','veneer_h','foil_h','powder_h','suede_h','chip_h'): put(f'tex/{n}.webp',cv2.imread(f'{ROOT}/tex/tiles/{n}.png',0))
put('tex/wood_alb.webp',cv2.imread(ROOT+'/tex/wood_alb.png')); put('tex/wood_lean.webp',cv2.resize(cv2.imread(ROOT+'/tex/wood_aux.png')[...,1],(1024,1024),interpolation=cv2.INTER_AREA))
E=np.load(B+'E_rig.npz')['a'].astype(np.float32); E=np.stack([cv2.medianBlur(E[...,c],3) for c in range(3)],-1); E=cv2.bilateralFilter(E,5,.25,1.6); put('tex/E_rig.webp',(np.sqrt(np.clip(E/4,0,1))[...,::-1]*255+.5).astype(np.uint8))
import OpenEXR; a=OpenEXR.File(B+'env3.exr').channels(); a=(a['RGB'].pixels if 'RGB' in a else a['RGBA'].pixels[...,:3]).astype(np.float32)[::-1]; put('tex/env.webp',np.clip(np.clip(a/6.,0,1)**(1/2.6)*255+.5,0,255).astype(np.uint8)[...,::-1]); put('tex/back.webp',backdrop())
for n in ('top','stat','ground','ground1b','ground2','ground_m','ground1b_m'): put(f'tex/{n}.webp',cv2.imread(f'{B}page/{n}.png'))
for n in ('poster','poster_m'): put(n+'.webp',cv2.imread(f'{B}page/{n}.png'))
print('together',T//1024,'KB')
