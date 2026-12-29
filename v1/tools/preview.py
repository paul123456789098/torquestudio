import numpy as np, sys, os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
def look(prog,az=0,el=8,center=(0,0,0),span=17,px=620,layers=None,asp=1.0,light=(-.55,.75,.6)):
    """orthographic sphere-traced clay preview; optional layer height for terraced look"""
    a,e=np.radians(az),np.radians(el)
    f=np.array([-np.sin(a)*np.cos(e),-np.sin(e),-np.cos(a)*np.cos(e)]); r=np.array([np.cos(a),0,-np.sin(a)]); u=np.cross(r,f)
    W=int(px*asp);H=px; X,Y=np.meshgrid((np.arange(W)+.5-W/2)*span/px,-(np.arange(H)+.5-H/2)*span/px)
    O=np.array(center)[None]+X.ravel()[:,None]*r+Y.ravel()[:,None]*u-f*span
    def ev(P):
        n=len(P); m=n//2
        with ThreadPoolExecutor(2) as ex:
            a=ex.submit(prog.eval,P[:m,0],P[:m,1],P[:m,2]); b=prog.eval(P[m:,0],P[m:,1],P[m:,2]); return np.concatenate([a.result(),b])
    t=np.zeros(len(O)); act=np.arange(len(O)); hit=np.zeros(len(O),bool)
    for i in range(90):
        d=ev(O[act]+f*t[act][:,None]); h=d<.012; hit[act[h]]=True; t[act]+=np.maximum(d*.8,.006); act=act[(~h)&(t[act]<span*2)]
        if len(act)==0: break
    img=np.ones((len(O),3))*np.array([.955,.965,.98]); I=np.where(hit)[0]; P=O[I]+f*t[I][:,None]
    eps=.03; g=np.stack([ev(P+np.eye(3)[k]*eps)-ev(P-np.eye(3)[k]*eps) for k in range(3)],1); N=g/np.linalg.norm(g,axis=1,keepdims=True)
    ao=np.ones(len(P)); 
    for h in (.15,.4,.9,1.8): ao*=np.clip(.35+.65*ev(P+N*h)/h,0,1)**.55
    Ld=np.array(light)/np.linalg.norm(light); sh=np.ones(len(P)); tt=np.full(len(P),.15)
    for i in range(22): d=ev(P+N*.05+Ld*tt[:,None]); sh=np.minimum(sh,np.clip(5*d/tt+.2,0,1)); tt+=np.clip(d,.08,.8)
    dif=np.clip(N@Ld,0,1)*sh; amb=.45+.35*N[:,1]; rim=np.clip(1+(N@f),0,1)**3
    c=np.array([.93,.89,.82])[None]*(dif*.75+amb*.62*ao)[:,None]+rim[:,None]*np.array([.12,.2,.26])*ao[:,None]
    img[I]=c; im=(np.clip(img,0,1)**(1/1.25)*255).astype(np.uint8).reshape(H,W,3); return Image.fromarray(im)
def sheet(prog,views,path,**kw):
    ims=[look(prog,az=a,el=e,**kw) for a,e in views]; W=sum(i.width for i in ims); s=Image.new('RGB',(W,ims[0].height)); x=0
    for i in ims: s.paste(i,(x,0)); x+=i.width
    s.save(path,quality=88)
