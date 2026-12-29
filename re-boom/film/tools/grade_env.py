import os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np,cv2,sys
W=int(sys.argv[1]);U0=float(sys.argv[2])
full=cv2.imread('dl/bund_8k.hdr',cv2.IMREAD_ANYDEPTH|cv2.IMREAD_COLOR)
if W!=full.shape[1]: full=cv2.resize(full,(W,W//2),interpolation=cv2.INTER_AREA)
def grade(a,y0):
    mx=a.max(2);mn=a.min(2);d=mx-mn+1e-9;r,g,b=a[...,0],a[...,1],a[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60.;s=d/(mx+1e-9);L=.2126*r+.7152*g+.0722*b
    hx=[0,30,60,100,140,170,195,215,240,255,268,282,300,330,360]
    hv=[-6,-14,-34,-90,-190,84,60,42,18,8,2,0,17,13,-6]      # quiet colours: everything leans to violet
    hy=[-6,-14,-34,-90,-190,84,60,42,18,8,74,63,46,16,-6]    # neon: coral red instead of magenta
    nz=np.clip((s-.42)/.2,0,1)*np.clip((L-.12)/.3,0,1);hn=(h+np.interp(h,hx,hv)*(1-nz)+np.interp(h,hx,hy)*nz)%360;c=np.clip(s*np.interp(h,[0,40,60,120,160,200,240,300,360],[1.05,.95,.86,.55,.6,.9,1.05,1.05,1.05]),0,1)
    x=1-np.abs((hn/60)%2-1);z=np.zeros_like(x);e=np.ones_like(x);i=(hn//60).astype(int)%6
    R=np.choose(i,[e,x,z,z,x,e]);G=np.choose(i,[x,e,e,x,z,z]);B=np.choose(i,[z,z,x,e,e,x])
    o=np.stack([1-c+c*R,1-c+c*G,1-c+c*B],2);Lo=o@np.array([.2126,.7152,.0722],np.float32)
    keep=(L/(Lo+1e-6))[...,None]*o;pk=(mx/(o.max(2)+1e-6))[...,None]*o;t=np.clip(c*1.1,0,1)[...,None];o=keep*(1-t)+np.minimum(keep,pk*1.35)*t
    v=((np.arange(a.shape[0])+y0+.5)/(W//2))[:,None];sky=np.clip((.505-v)/.06,0,1)*np.clip(1-L/.9,0,1);tint=np.array([.86,.62,1.32],np.float32);o=o*(1-sky[...,None])+o*tint*sky[...,None]*.82
    Lq=o@np.array([.2126,.7152,.0722],np.float32);gn=.30+.70*np.clip((np.log10(Lq+1e-5)+1.05)/1.0,0,1);gn=np.where(v<.505,gn,.45+.55*gn);o=o*gn[...,None]
    mq=o.max(2);sq=1-o.min(2)/(mq+1e-6);lim=np.where(mq>2.6,2.6+(np.maximum(mq,2.6)-2.6)**.55,mq);w8=np.clip((sq-.55)/.25,0,1);o=o*((lim*w8+mq*(1-w8))/(mq+1e-6))[...,None]
    u=(np.arange(W)+.5)/W;du=np.abs((u-U0+.5)%1-.5);back=np.clip((du-.17)/.10,0,1)[None,:,None];return (o*(1-back*.80)).astype(np.float32)
o=np.empty(full.shape,np.float32)
for y in range(0,W//2,256): o[y:y+256]=grade(full[y:y+256][...,::-1].astype(np.float32),y)
del full
o=np.minimum(o,4000.).astype(np.float32);cv2.imwrite(sys.argv[3],o[...,::-1]);print(o.shape,o.mean(),os.path.getsize(sys.argv[3])/1e6)
p=np.clip((o*1.5)/(1+o*1.5),0,1)**(1/2.2)*255;H=W//2;cv2.imwrite('/home/claude/work/shots/env_g.jpg',cv2.resize(p[...,::-1],(2048,1024),interpolation=cv2.INTER_AREA).astype(np.uint8));cc=p[int(H*.36):int(H*.56),int(W*.36):int(W*.76)];cv2.imwrite('/home/claude/work/shots/env_c.jpg',cv2.resize(cc[...,::-1],(2200,int(2200*cc.shape[0]/cc.shape[1])),interpolation=cv2.INTER_AREA).astype(np.uint8))
