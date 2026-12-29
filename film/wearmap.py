# what use has done to the painted front: lost paint (red), a film of dust and wiping (green), hairlines in the coat (blue)
import numpy as np,cv2,os; from PIL import Image
W,H=2560,448; S=W/940.; R=np.random.default_rng(41)
def fbm(w,h,cell,oct=5,seed=0,ax=1.):
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4'); a=1.; s=0.
    for k in range(oct):
        c=cell/2**k; n=r.random((max(2,int(h/c*ax)+3),max(2,int(w/c)+3))).astype('f4'); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); s+=a; a*=.55
    return o/s
def hair(img,n,l0,l1,w0,w1,v0,v1,spread,seed):
    r=np.random.default_rng(seed); K=4
    for _ in range(n):
        x,y=r.random()*W,r.random()*H; L=np.exp(r.uniform(np.log(l0),np.log(l1)))*S; th=r.normal()*spread+(np.pi/2 if r.random()<.12 else 0); c=r.normal()*.004/S; m=int(max(8,L/3)); t=np.linspace(0,L,m); a=th+c*t; px=x+np.cumsum(np.cos(a))*(L/m); py=y+np.cumsum(np.sin(a))*(L/m); w=r.uniform(w0,w1)*S; v=r.uniform(v0,v1); g=np.zeros((H*1,W*1),'f4'); x0,x1=int(max(0,px.min()-6)),int(min(W,px.max()+6)); y0,y1=int(max(0,py.min()-6)),int(min(H,py.max()+6))
        if x1-x0<3 or y1-y0<3: continue
        q=np.zeros(((y1-y0)*K,(x1-x0)*K),np.uint8); P=np.round(np.stack([(px-x0)*K,(py-y0)*K],1)).astype(int); 
        for i in range(m-1):
            f=min(1,min(i,m-1-i)/max(1,m*.18)); cv2.line(q,tuple(int(z) for z in P[i]),tuple(int(z) for z in P[i+1]),int(255*(.25+.75*f)),max(1,int(round(w*K*(.5+.5*f)))),cv2.LINE_AA)
        q=cv2.resize(q,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype('f4')/255*v; img[y0:y1,x0:x1]=np.maximum(img[y0:y1,x0:x1],q)
n1=fbm(W,H,60*S/2.7,6,1); n2=fbm(W,H,9*S,5,2); n3=fbm(W,H,2.2*S,4,3); n4=fbm(W,H,.8*S,2,4)
# knocks: small, ragged, in loose groups
loss=np.zeros((H,W),'f4'); grp=[(R.random()*W,R.random()*H) for _ in range(13)]
for i in range(210):
    if R.random()<.84: g=grp[R.integers(len(grp))]; x,y=g[0]+R.normal()*17*S,g[1]+R.normal()*5*S
    else: x,y=R.random()*W,R.random()*H
    r=min(2.6,.20*np.exp(abs(R.normal())*.95))*S; k=int(r*3.6+7); X0,Y0=int(x)-k,int(y)-k
    if X0<0 or Y0<0 or X0+2*k>=W or Y0+2*k>=H: continue
    yy,xx=np.mgrid[-k:k,-k:k].astype('f4'); an=R.random()*3.14; e=R.uniform(.28,.8); u=xx*np.cos(an)+yy*np.sin(an); v=(-xx*np.sin(an)+yy*np.cos(an))/e; d=np.hypot(u,v)+(n3[Y0:Y0+2*k,X0:X0+2*k]-.5)*r*4.2+(n4[Y0:Y0+2*k,X0:X0+2*k]-.5)*(r*2.6+2.4); loss[Y0:Y0+2*k,X0:X0+2*k]=np.maximum(loss[Y0:Y0+2*k,X0:X0+2*k],np.clip((r-d)/1.1+.5,0,1))
long=np.zeros((H,W),'f4'); hair(long,46,10,210,.13,.36,.5,1.,.15,5); long*=np.clip((n3-.40)*9,0,1)*np.clip((n2-.36)*7,0,1); loss=np.maximum(loss,long)
# dust that was wiped sideways, a few hands
wipe=cv2.GaussianBlur(fbm(W,H,26*S,5,7,ax=5.),(0,0),1.2); film=np.clip((n1-.42)*2.2,0,1)*.6+np.clip((wipe-.44)*3.2,0,1)*.5+np.clip((n2-.5)*2,0,1)*.16; film=np.clip(film,0,1); film=film/np.percentile(film,99.5)
fine=np.zeros((H,W),'f4'); hair(fine,420,3,70,.06,.16,.18,.8,.5,9); fine*=np.clip((n2-.30)*4,0,1)
o=np.stack([loss,np.clip(film,0,1),fine],-1); Image.fromarray((o*255+.5).clip(0,255).astype('uint8')).save('/home/claude/work/assets/wear.webp',quality=72,method=6); print(os.path.getsize('/home/claude/work/assets/wear.webp')); Image.fromarray((o*255).astype('uint8')).resize((1536,269)).save('/tmp/rv/g/wear.jpg',quality=90)
