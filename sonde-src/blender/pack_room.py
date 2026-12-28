# bedroom light -> webp per object and light; sqrt-coded with its own maximum
import sys,os,json,numpy as np,cv2; sys.path.insert(0,'/home/claude/work/bl'); from exr import *
from PIL import Image
SRC=sys.argv[1]; NOISE=float(sys.argv[2]) if len(sys.argv)>2 else 1; OUT='/home/claude/work/site/assets/'; META={}; tot=0
L={'room':[('N','lamp'),('M','sky'),('M','sun')],'props':[('N','lamp'),('M','sky'),('M','sun')],'globe':[('N','lamp'),('M','sky'),('M','sun')],'duvetN':[('N','lamp'),('N','sky')],'pillowN':[('N','lamp'),('N','sky')],'sock':[('N','lamp'),('N','sky')],'duvetM':[('M','sky'),('M','sun')],'pillowM':[('M','sky'),('M','sun')],'mug':[('M','sky'),('M','sun')]}
CAP={'lamp':5.0,'sky':1.0,'sun':.8}
for n,g in L.items():
    for j,k in g:
        p=f'{SRC}/{j}_{n}_{k}.exr'
        if not os.path.exists(p): print('missing',p); continue
        a=np.nan_to_num(rgb(load(p),'RGB')); mx=float(min(CAP[k],np.percentile(a,99.9)*1.05)); q=np.sqrt(np.clip(a/mx,0,1)).astype(np.float32)
        s=max(a.shape[0]/1024,.5)
        if NOISE: 
            for _ in range(2): q=cv2.bilateralFilter(q,0,.05*NOISE,2.2*s)
        im=(q*255+.5).astype(np.uint8); f=f'r_{n}_{k}.webp'; Image.fromarray(im).save(OUT+f,quality=88,method=6); META[f'{n}.{k}']=round(mx,4); tot+=os.path.getsize(OUT+f)
json.dump(META,open('/home/claude/work/site/src/lroom.json','w')); print(len(META),'maps',tot//1024,'KB',META)
