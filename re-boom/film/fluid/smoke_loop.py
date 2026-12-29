# a loop of the fuse smoke seen from the front: light of the fire and thickness, square roots
import numpy as np,time,sys,cv2
from pyro import *
FIRE=np.array([1.15,.42,.076]);N=(168,96,232);V=.0092;S=Sim(N,V,(0,0,0.));rg=np.random.default_rng(2);c=S.cell(FIRE+np.array([0,0,.03]));dt=1/48
gust=[noise3(N,5,rg,2) for _ in range(3)];t0=time.time();PRE=130;NF=72;BL=10;W,H=224,328;box=(-1.12,.36,0.,2.10);fr=[]
cam=Cam((FIRE[0]+(box[0]+box[1])/2,-60,(box[2]+box[3])/2),(FIRE[0]+(box[0]+box[1])/2,0,(box[2]+box[3])/2),2*math.degrees(math.atan((box[3]-box[2])/2/60.4)),W,H)
for f in range(PRE+(NF+BL)*2):
    t=f*dt;q=[float(v) for v in c+np.array([math.sin(t*9.1)+math.sin(t*15.7+1),math.sin(t*11.3+2)+math.sin(t*7.9),0])*.9]
    r=np.sqrt((S.x-q[0])**2+(S.y-q[1])**2+(S.z-q[2])**2);src=np.clip(1.25-r/3.4,0,1);puff=.65+.35*math.sin(t*23.)+.3*rg.random()
    S.d=np.maximum(S.d,src*puff);S.t=np.maximum(S.t,src*puff);S.w+=src*46*puff*dt*8
    S.w+=dt*(S.t*760.+S.d*70.);S.u+=dt*.8*(-26.*np.clip(S.z/90,0,1)-S.u*np.clip(1-S.d*4,0,1));S.v+=dt*.8*(4.*0-S.v*np.clip(1-S.d*4,0,1));S.w+=dt*.8*np.maximum(38.-S.w,0)
    m=np.clip(S.d*3,0,1);S.u+=dt*gust[0]*95*m;S.v+=dt*gust[1]*95*m;S.confine(9.,dt,m.astype(F));S.project(src*puff*1.92);S.advect(dt,('d','t'));S.t*=1-dt*.85;S.d*=1-dt*.22;S.d[S.d<2e-4]=0
    if f>=PRE and (f-PRE)%2==0:
        o=march(S,cam,[(FIRE+np.array([0,0,.06]),(1.,0.,0.),.10)],(0,0,0,0,0,0),11.,step=.7,g=.35,seed=f);fr.append(o[...,[0,3]])
    if f%40==0: print(f,round(time.time()-t0),flush=True)
a=np.array(fr)
for i in range(BL): k=(i+.5)/BL;a[i]=a[i]*k+a[NF+i]*(1-k)
a=a[:NF];np.save('loop.npy',a.astype(np.float16));print(a.shape,a[...,0].max(),np.percentile(a[...,0],99.5),a[...,1].max())
s=16.;v=np.sqrt(np.clip(np.stack([a[...,0]/s,a[...,1]],3),0,1));im=np.concatenate([v[...,0],v[...,1]],2);print(im.shape)
import subprocess;p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','gray','-s',f'{W*2}x{H}','-r','24','-i','-','-pix_fmt','yuv420p','-c:v','libsvtav1','-crf','34','-preset','4','-g','72','../web/dist/smoke.mp4'],stdin=subprocess.PIPE);p.stdin.write((im*255+.5).astype(np.uint8).tobytes());p.stdin.close();p.wait();import os;print('smoke',os.path.getsize('../web/dist/smoke.mp4'))
cv2.imwrite('/home/claude/work/shots/loop.png',(np.hstack([im[i] for i in(0,24,48,71)])*255).astype(np.uint8))
