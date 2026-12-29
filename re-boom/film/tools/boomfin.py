# all frames of the blast: fire over pieces, log pictures, and how everything moves from frame to frame
import sys,os,time,json;sys.path.insert(0,'/home/claude/work/film');sys.path.insert(0,'/home/claude/work/film/fluid')
import numpy as np,cv2
from boomcomp import comp
from grade import film
os.chdir('/home/claude/work/film')
from pack import enc,avif
a=dict(x.split('=') for x in sys.argv[1:]);FR=range(*[int(v) for v in a.get('fr','0:43').split(':')]);N=int(a.get('n',43));Q=int(a.get('q',70));PH=a.get('set')=='p';SH='pboom' if PH else 'boom';BC='fin/pbc' if PH else 'fin/bc';WB='web/dist/p_boom' if PH else 'web/dist/boom';os.makedirs(BC,exist_ok=True)
for i in FR:
    t=time.time()
    e=lambda k:f'/home/claude/work/film/fin/{SH}_{k:03d}.exr'
    os.chdir('/home/claude/work/film/fluid')
    if os.path.exists(e(i)): y,_,_=comp(i,e(i),shot=SH)
    elif os.path.exists(e(i-1)) and os.path.exists(e(i+1)): y,_,_=comp(i,(e(i-1),e(i+1)),shot=SH)   # quiet frames: solids half way between two renders, the fire is its own
    else: print('no',i);continue
    os.chdir('/home/claude/work/film');y=np.ascontiguousarray(y,np.float32);b=avif(enc(y),f'{WB}_{i:02d}.avif',Q,'4:4:4',5);g=(film(y,1.2,grain=0)*255).clip(0,255).astype(np.uint8);cv2.imwrite(f'{BC}/{i:03d}.png',g[...,::-1]);print(i,y.shape,round(b/1024),'KB',round(time.time()-t,1),'s',flush=True)
os.chdir('/home/claude/work/film')
if all(os.path.exists(f'{BC}/{i:03d}.png') for i in range(N)): import subprocess;subprocess.run(['python3','boomflow.py']+(['p'] if PH else []),check=True)
