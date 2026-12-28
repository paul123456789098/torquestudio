"""the footprint: what touches the road. r = lines that touch, g = pressure, b = whole pieces of rubber"""
import numpy as np, cv2, sole as M
from types import SimpleNamespace
W,Hh=3072,1344; x=np.linspace(0,310,W); y=np.linspace(-67.8,67.8,Hh); X,Y=np.meshgrid(x,y,indexing='ij')
g=M.grid(.45); 
import scipy.ndimage as nd
D=nd.map_coordinates(g.D,[(X-g.x[0])/g.h,(Y-g.y[0])/g.h],order=1,mode='nearest')
fr,hr=M.rubber_plan(X,Y,D); R=np.minimum(fr,hr); f=M.pressure(X,Y); hx=x[1]-x[0]; hy=y[1]-y[0]; gx,gy=np.gradient(f,hx,hy); gm=np.hypot(gx,gy)+2e-4
lv=f*17.0; ph=lv-np.round(lv); dist=np.abs(ph)/(gm*17.0); s=M.sstep; rid=1-s(.62,.92,dist); slip=1-s(-3.4,-2.6,R); lug=rid*slip+(1-slip); inside=1-s(-.5,.1,R)
r=lug*inside; im=np.stack([inside,np.clip(f/1.25,0,1)*(inside*.0+1),r],2)  # bgr for cv2
im=(np.clip(im,0,1)*255).astype(np.uint8).transpose(1,0,2)[::-1]           # up = medial
im=cv2.resize(im,(2048,896),interpolation=cv2.INTER_AREA); cv2.imwrite('../tex/print.png',im); cv2.imwrite('../tex/print.webp',im,[cv2.IMWRITE_WEBP_QUALITY,86]); cv2.imwrite('../out/print.jpg',im[:,:,2])
import os; print(os.path.getsize('../tex/print.webp')>>10,'KB', 'contact cm2 %.1f'%(r.mean()*31.0*13.56),'rubber cm2 %.1f'%(inside.mean()*31.0*13.56))
# light that spreads inside the plate around the lines: x -155..465, y -135.6..135.6 mm; r 3 mm, g 11 mm, b 32 mm
W2,H2=1240,542; big=np.zeros((H2,W2),np.float32); s=cv2.resize(np.clip(r*(.62+.6*f/1.25),0,1.3).T[::-1].astype(np.float32),(620,271),interpolation=cv2.INTER_AREA); big[135:135+271,310:930]=s
ch=[cv2.GaussianBlur(big,(0,0),k*2.0,borderType=cv2.BORDER_CONSTANT) for k in (3,11,32)]; ch=[c/c.max() for c in ch]; rng=np.random.default_rng(1); G=np.stack(ch[::-1],2); G=cv2.resize(G,(512,224),interpolation=cv2.INTER_AREA); G=np.sqrt(G); G=np.clip(G*255+rng.random(G.shape)-.5,0,255).astype(np.uint8); cv2.imwrite('../tex/glow.webp',G,[cv2.IMWRITE_WEBP_QUALITY,101]); print('glow',os.path.getsize('../tex/glow.webp')>>10,'KB')
