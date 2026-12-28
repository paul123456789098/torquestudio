# people of the queue: same head size, black and white, one sheet. eyes: where the glasses sit, for the scanner
import cv2, numpy as np, os, json
from PIL import Image
# name, head top, chin, head centre x (in a 260 px wide contact sheet), mirrored, glasses box (x0,y0,x1,y1 in the same units)
P=[('a05',78,152,135,0,(120,106,168,124)),('a35',66,180,135,0,(110,116,190,154)),('subject-04-second-cast',82,178,130,0,(118,120,180,138)),('a09',90,188,132,0,(98,126,168,156)),('a11',98,208,132,0,(110,142,188,172)),('parapet-04-second-cast',87,196,135,0,(100,128,184,154)),('a48',65,178,135,0,(96,112,186,142)),('a19',76,180,85,0,(76,114,138,146)),('subject-02-second-angle',91,226,140,1,(80,150,184,172)),('kastel-01-campaign',78,162,140,0,(120,92,186,136)),('a02',97,192,130,0,(98,138,168,160)),('vitrine-04-second-cast',115,199,138,0,(118,150,172,170))]
HD=352; CW,CH=1024,800; COLS=4; out=np.zeros((CH*3,CW*COLS,2),'f4'); meta=[]
for i,(n,t,c,cx,mi,gb) in enumerate(P):
    p=[x for x in (f'src/photos/{n}.jpg',f'src/lib/{n}.jpg') if os.path.exists(x)][0]; a=cv2.imread(p).astype('f4'); m=cv2.imread(f'crowd_m/{n}.png',0).astype('f4')/255; H,W=m.shape; k=W/260.; s=HD/((c-t)*k)
    g=cv2.cvtColor(a/255.,cv2.COLOR_BGR2GRAY)
    # tone: same black, same skin
    pm=m>.9; lo,hi=np.percentile(g[pm],[1.5,98.5]); g=np.clip((g-lo)/(hi-lo),0,1); md=np.median(g[pm]); g=g**np.clip(np.log(.30)/np.log(max(md,.02)),.72,1.25) if md>.02 else g
    # edge: colour from inside, a hair tighter
    core=cv2.erode((m>.96).astype('uint8'),np.ones((7,7))).astype('f4'); gw=cv2.GaussianBlur(core,(0,0),4); F=cv2.GaussianBlur(g*core,(0,0),4)/np.maximum(gw,1e-4); e=np.clip(1-cv2.GaussianBlur(core,(0,0),1.2),0,1)*np.clip(gw*30,0,1); g=g*(1-e*.8)+F*e*.8; m=np.clip((m-.18)/.74,0,1); g=np.where(m>.01,g,F)
    # largest body only, no crumbs
    nn,cc,st,_=cv2.connectedComponentsWithStats((m>.35).astype('uint8')); kbig=1+np.argmax(st[1:,4]); m=m*cv2.dilate((cc==kbig).astype('uint8'),np.ones((9,9)))
    if mi: g,m=g[:,::-1],m[:,::-1]; cx=260-cx; gb=(260-gb[2],gb[1],260-gb[0],gb[3])
    M=np.array([[s,0,CW/2-cx*k*s],[0,s,22-t*k*s]],'f4'); f=lambda x:cv2.warpAffine(x,M,(CW,CH),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderValue=0)
    q=cv2.GaussianBlur(g,(0,0),max(.01,.42/s)) if s<.9 else g; G=f(q.astype('f4')); A=np.clip(f(m.astype('f4')),0,1); bot=22+(H-t*k)*s; r,cl=i//COLS,i%COLS; A[int(min(bot,CH))-2:]=0
    G=np.where(A>.004,G,0); out[r*CH:(r+1)*CH,cl*CW:(cl+1)*CW]=np.dstack([G,A]); xs=np.where(A.max(0)>.05)[0]; meta.append(dict(n=n,bot=round(min(bot,CH)),x0=int(xs[0]),x1=int(xs[-1]),g=[round(float(v),4) for v in ((CW/2+(gb[0]-cx)*k*s)/CW,(22+(gb[1]-t)*k*s)/CH,(CW/2+(gb[2]-cx)*k*s)/CW,(22+(gb[3]-t)*k*s)/CH)])); print(meta[-1],'scale',round(s,2))
g=(np.clip(out[...,0],0,1)*255).round().astype('uint8'); a=(out[...,1]*255).round().astype('uint8'); Image.fromarray(np.dstack([g,g,g,a])).save('assets/crowd.webp',quality=80,method=6,alpha_quality=88,exact=False); json.dump(meta,open('assets/crowd.json','w')); print(os.path.getsize('assets/crowd.webp'),g.shape)
w=(g*(a/255.)+246*(1-a/255.)).astype('uint8'); cv2.imwrite('prev/mm.jpg',cv2.resize(w,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))
