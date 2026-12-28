# bedroom light -> lossless webp per object and light. lamp: logarithm up to 3; sky and sun: square root with its own maximum. Dithered, so eight bits stay smooth
import sys,os,json,subprocess,numpy as np,cv2; sys.path.insert(0,'/home/claude/work/bl'); from exr import *
from PIL import Image
SRC=sys.argv[1]; ALT=sys.argv[2] if len(sys.argv)>2 else None; OUT='/home/claude/work/site/assets/'; META={}; tot=0
L={'room':[('N','lamp','lamp'),('N','sky','skyn'),('M','sky','sky'),('M','sun','sun')],'props':[('N','lamp','lamp'),('N','sky','skyn'),('M','sky','sky'),('M','sun','sun')],'globe':[('N','lamp','lamp'),('M','sky','sky'),('M','sun','sun')],'duvetN':[('N','lamp','lamp'),('N','sky','sky')],'pillowN':[('N','lamp','lamp'),('N','sky','sky')],'sock':[('N','lamp','lamp'),('N','sky','sky')],'duvetM':[('M','sky','sky'),('M','sun','sun')],'pillowM':[('M','sky','sky'),('M','sun','sun')],'mug':[('M','sky','sky'),('M','sun','sun')]}
CAP={'sky':1.0,'skyn':1.0,'sun':.8}; LOG=6.50779
def dither(q):
    h,w=q.shape[:2]; q.astype(np.float32).tofile('/tmp/d.in'); subprocess.check_call(['/home/claude/work/bl/dith','/tmp/d.in',str(w),str(h),'/tmp/d.out']); return np.fromfile('/tmp/d.out',np.uint8).reshape(h,w,3)
for n,g in L.items():
    for j,k,name in g:
        p=f'{SRC}/{j}_{n}_{k}.exr'
        if not os.path.exists(p) and ALT: p=f'{ALT}/{j}_{n}_{k}.exr'
        if not os.path.exists(p): print('missing',p); continue
        a=np.maximum(np.nan_to_num(rgb(load(p),'RGB')),0)
        if name=='lamp': mx=3.0; q=np.log2(1+30*np.minimum(a,3.0))/LOG
        else: mx=float(min(CAP[name],np.percentile(a,99.9)*1.05)); q=np.sqrt(np.clip(a/mx,0,1))
        im=dither(q); f=f'r_{n}_{name}.webp'; Image.fromarray(im).save(OUT+f,lossless=True,quality=90,method=6); META[f'{n}.{name}']=round(mx,4); b=os.path.getsize(OUT+f); tot+=b; print(f,im.shape[0],b//1024,'KB')
json.dump(META,open('/home/claude/work/site/src/lroom.json','w')); print(len(META),'maps',tot//1024,'KB')
