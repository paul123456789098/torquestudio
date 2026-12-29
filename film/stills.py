"""a few developed photographs of every shot, for browsers that cannot open the films"""
import cv2,os,post,enc,glob,sys
from PIL import Image
O='../assets/'; tot=0
def sv(p,k,exp,bloom,con,w=880,q=66):
    global tot
    x=post.load(p); y=post.film(post.lens(x,exp,bloom=bloom),con=con); y=cv2.resize(y,(w,w*9//16),interpolation=cv2.INTER_AREA); Image.fromarray((y*255+.5).astype('uint8')).save(O+k+'.webp',quality=q,method=6); tot+=os.path.getsize(O+k+'.webp')
E=enc.LOOK
for i,f in enumerate([18,42,66,90,114,138]): sv(f'exr/exit/f{f:04d}.exr',f's_exit{i}',*[E['exit'][k] for k in('exp','bloom','con')])
sv('exr/drop3/f0096.exr','s_drop',*[E['drop'][k] for k in('exp','bloom','con')])
sv('exr/fall/f0090.exr','s_fall',*[E['fall'][k] for k in('exp','bloom','con')])
import turn as T
for i,n in enumerate(T.X.ORDER):
    fs=sorted(glob.glob(f'exr/turn_{n}/f*.exr')) or sorted(glob.glob(f'exr/turnA_{n}/f*.exr')); sv(fs[min(len(fs)-1,int(len(fs)*.68))],f's_turn{i}',1.9,.07,1.4)
print(round(tot/1e3),'KB')
