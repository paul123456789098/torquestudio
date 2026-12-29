# how everything moves from one frame of the blast to the next: a sheet of small pictures, each with its own range
import numpy as np,cv2,json,os
from PIL import Image
import sys
os.chdir('/home/claude/work/film');N=43;PH=len(sys.argv)>1 and sys.argv[1]=='p';BC='fin/pbc' if PH else 'fin/bc';WB='web/dist/p_boom' if PH else 'web/dist/boom'
G=[cv2.cvtColor(cv2.imread(f'{BC}/{i:03d}.png'),cv2.COLOR_BGR2GRAY) for i in range(N)];H,W=G[0].shape;s=(600 if PH else 1200)/W;g=[cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for x in G]
d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);d.setUseSpatialPropagation(True);C=7;R=int(np.ceil((N-1)/C));w,h=(150,320) if PH else (300,164);F=[];rg=[];K=[]
for i in range(N-1):
    f=d.calc(g[i],g[i+1],None);b=d.calc(g[i+1],g[i],None)
    # where there and back do not agree the motion is a guess: take it from around
    hh,ww=f.shape[:2];X,Y=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32));bk=cv2.remap(b,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);e=np.linalg.norm(f+bk,axis=2);c=np.exp(-(e/3.)**2).astype(np.float32)+1e-3
    f=np.stack([cv2.medianBlur(f[...,k].astype(np.float32),5) for k in(0,1)],2);S=0;D=0
    for q in(3.,9.,27.): S=S+cv2.GaussianBlur(f*c[...,None],(0,0),q)/q;D=D+cv2.GaussianBlur(c,(0,0),q)/q
    q=cv2.GaussianBlur(cv2.erode(np.clip((c-.05)*1.4,0,1),np.ones((9,9),np.uint8)),(0,0),7.);K.append(np.clip(cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA),0,1));a=np.clip(c*1.2,0,1)[...,None];f=f*a+(S/D[...,None])*(1-a);f=cv2.GaussianBlur(f,(0,0),2.);f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA);r=[float(np.percentile(np.abs(f[...,k]),99.8))+1e-3 for k in(0,1)];F.append(f);rg.append(r)
im=np.full((R*h,C*w,3),128,np.uint8)
for i in range(N-1): im[(i//C)*h:(i//C+1)*h,(i%C)*w:(i%C+1)*w,:2]=np.clip(np.round(F[i]/np.array(rg[i])*127+128),0,255);im[(i//C)*h:(i//C+1)*h,(i%C)*w:(i%C+1)*w,2]=K[i]*255   # blue: how far the measured motion can be trusted
Image.fromarray(im).save(f'{WB}_flow.avif',quality=92,subsampling='4:4:4',speed=4);j=json.load(open('out/pboom.json' if PH else 'out/boom.json'));j.update(n=N,asp=W/H,zn=1.,cells=[C,R],size=[W,H],range=[[round(r[0]/(W*s),5),round(r[1]/(H*s),5)] for r in rg]);json.dump(j,open(f'{WB}.json','w'))
print([ [round(v) for v in r] for r in rg],os.path.getsize(f'{WB}_flow.avif')//1024,'KB')
