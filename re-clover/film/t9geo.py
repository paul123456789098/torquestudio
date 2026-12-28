# things on the studio table: prints, a paper bag, a contract with a key, a parcel. units: cm, page rem -> U cm
import numpy as np, json, math
from scipy import ndimage as nd
from noise import fbm,facets
U=.6; WR=94.5; HR=128.; rng=np.random.default_rng(5)
O={}; META={}
def put(name,v,f,**kw): O[name+'_v']=v.astype(np.float32); O[name+'_f']=f.astype(np.int32); [O.__setitem__(f'{name}_{k}',np.asarray(a,np.float32)) for k,a in kw.items()]
def sheet(w,h,n,m,top,t):
    """a slab with a given top relief: closed box, uv for the print"""
    u=np.linspace(0,1,m); v=np.linspace(0,1,n); A,B=np.meshgrid(u,v,indexing='xy'); X=(A-.5)*w; Y=(B-.5)*h; Z=top(A,B); i=np.arange(n*m).reshape(n,m); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); V=np.stack([X,Y,Z],-1).reshape(-1,3); V2=np.stack([X,Y,np.maximum(Z-t,.001)],-1).reshape(-1,3); k=n*m; F=[q,q[:,::-1]+k]
    for r in (i[0,:],i[:,-1],i[-1,::-1],i[::-1,0]): F.append(np.stack([r[:-1],r[:-1]+k,r[1:]+k,r[1:]],-1))
    return np.vstack([V,V2]),np.vstack(F),np.concatenate([np.stack([A,B],-1).reshape(-1,2)]*2),np.concatenate([np.ones(k),np.zeros(k)])
# prints: photo paper remembers the roll
for i in range(5):
    w,h=16.2*U,18.9*U; c=rng.uniform(.10,.34); s=rng.uniform(-.5,.5); a=rng.uniform(.0,.12); fn=lambda A,B,c=c,s=s,a=a: .035+c*(2*(A-.5))**2*(.55+.45*np.cos((B-.5)*2.2+s))+a*(A*B)**3*2.2
    v,f,uv,tp=sheet(w,h,64,56,fn,.028); put(f'print{i}',v,f,uv=uv,top=tp); META[f'print{i}']=dict(x=3+8.1+i*18.075,y=24+9.45,r=float([-1.3,.9,-.5,1.5,-1.0][i]))
# the bag: two walls of paper, creases of the folded bottom, waves of a sheet that was carried
w,h=34*U,30*U
def bag(A,B):
    X,Y=(A-.5)*w,(B-.5)*h; Z=.16+.055*fbm(X,Y,.10,4,.5,811,0)+.020*fbm(X,Y,.35,4,.55,821,0); cr=lambda d,s:np.exp(-(d/s)**2); yb=-.5*h+5.4; Z=Z+.050*cr(Y-yb,.05)-.035*cr(Y-yb-.14,.10)+.030*cr(np.abs(X)-(w/2-2.9),.05)*(1)-.02*cr(np.abs(X)-(w/2-2.9)+.12,.09); dg=np.abs(X)-(w/2-2.9)-(yb-Y); Z=Z+.024*cr(dg,.05)*(Y<yb); Z=Z+.05*(Y<yb)*(1-np.exp(-(yb-Y)/.4)); e=np.minimum(np.minimum(X+w/2,w/2-X),np.minimum(Y+h/2,h/2-Y)); f1,_,_=facets(X+.5*fbm(X,Y,.5,3,.5,871,0),Y+.5*fbm(X,Y,.5,3,.5,881,0),.22,891,1.); return Z+.045*nd.gaussian_filter(f1,2.2)-.10*np.exp(-e/.10)+.012*np.where(Y>h/2-2.6,1,0)
v,f,uv,tp=sheet(w,h,520,600,bag,.12); put('bag',v,f,uv=uv,top=tp); META['bag']=dict(x=3+17,y=88+15,r=-1.6)
# its cord: two loops of twisted paper
def cord(P,r=.17,tw=2.3,n=20):
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N_=np.cross(T,[0,0,1.]); N_/=np.linalg.norm(N_,axis=1,keepdims=True)+1e-9; B=np.cross(T,N_); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); a=np.linspace(0,2*np.pi,n,endpoint=False); rr=r*(1-.22*np.abs(np.sin(1.5*(a[None]+s[:,None]*tw*2)))); V=P[:,None]+rr[...,None]*(np.cos(a)[None,:,None]*N_[:,None]+np.sin(a)[None,:,None]*B[:,None]); k=len(P); I=np.arange(k*n).reshape(k,n); J=np.roll(I,-1,1); return V.reshape(-1,3),np.stack([I[:-1],J[:-1],J[1:],I[1:]],-1).reshape(-1,4)
for j,(sx,hh,off) in enumerate(((1.,5.2,0),(1.,4.3,.55))):
    t=np.linspace(-1,1,420); x=3.3*np.sign(t)*np.abs(t)**.62+off; y=h/2-1.7+hh*(1-np.abs(t)**2.6)+.12*np.sin(t*7+j); z=.42+.20*(1-t*t)+.34*j*(1-t*t)+.05*np.sin(t*9+2*j); v,f=cord(np.stack([x,y,z],1)); put(f'cord{j}',v,f)
    META[f'cord{j}']=META['bag']
# contract: heavy paper, one corner lifted, a blind-embossed clover
w,h=24*U,32*U
def deed(A,B):
    X,Y=(A-.5)*w,(B-.5)*h; Z=.03+.020*fbm(X,Y,.12,3,.5,831,0)+.9*np.clip((A+B-1.55)/.45,0,1)**2.2+.05*np.exp(-((B-.50)/.006)**2); cx,cy=X+w/2-2.4,Y+h/2-2.5; r=np.hypot(cx,cy); th=np.arctan2(cy,cx); lf=.95*np.abs(np.cos(2*(th)))**.55*(1-.16*np.exp(-((np.mod(th+np.pi/4,np.pi/2)-np.pi/4)/.16)**2)); Z=Z+.030*(1/(1+np.exp((r-lf)/.02)))+.026*np.exp(-((r-1.32)/.05)**2); return Z
v,f,uv,tp=sheet(w,h,900,690,deed,.022); put('deed',v,f,uv=uv,top=tp); META['deed']=dict(x=40+12,y=86+16,r=1.1)
# key with a clover for a bow, cut from a bar
px=.0065; W,H=int(7.4/px),int(3.2/px); X,Y=np.meshgrid((np.arange(W)+.5)*px-2.1,(np.arange(H)+.5)*px-1.6); r=np.hypot(X,Y); th=np.arctan2(Y,X); bow=1.42*(np.abs(np.cos(2*(th-np.pi/4)))**.50)*(1-.17*np.exp(-((np.mod(th,np.pi/2)-np.pi/4)/.17)**2)); m=(r<np.maximum(bow,.42)); m|=(np.abs(Y)<.20)&(X>0)&(X<5.0); teeth=np.interp(X,[1.9,2.1,2.35,2.6,2.8,3.0,3.3,3.5,3.75,4.0,4.2,4.6,5.0],[.20,.52,.34,.60,.38,.38,.62,.42,.56,.36,.50,.34,.10]); m|=(X>1.9)&(X<5.0)&(Y<=0)&(-Y<teeth); m&=~((Y>.20-(X-4.7).clip(0)*.8)&(X>4.7)); hole=np.hypot(X+.86,Y)<.20; m&=~hole
d=nd.distance_transform_edt(m)*px; z=.24*np.sqrt(1-(1-np.clip(d/.055,0,1))**2)*.35+.24*.65*np.clip(d/.03,0,1); z-=.055*np.exp(-((Y-.02)/.055)**4)*(X>1.5)*(X<4.7)*np.clip((d)/.03,0,1); inn=np.clip((bow-r)/.35,0,1); z-=.05*np.clip((inn-.35)/.12,0,1)*(r>.42)*(X<1.2); z=nd.gaussian_filter(z,1.1); i=np.arange(W*H).reshape(H,W); k=m[:-1,:-1]|m[:-1,1:]|m[1:,1:]|m[1:,:-1]; a,b=np.nonzero(k); q=np.stack([i[a,b],i[a,b+1],i[a+1,b+1],i[a+1,b]],-1); us=np.unique(q); mp=np.zeros(W*H,int); mp[us]=np.arange(len(us)); put('key',np.stack([X.ravel()[us],Y.ravel()[us],z.ravel()[us]],1),mp[q]); META['key']=dict(x=40+21.2,y=86+26.4,r=118.)
# parcel: a box of corrugated board, tape across, the board gives a little
w,h=24.5*U,27*U; T=4.2
def box(A,B):
    X,Y=(A-.5)*w,(B-.5)*h; e=np.minimum(np.minimum(X+w/2,w/2-X),np.minimum(Y+h/2,h/2-Y)); Z=T+.035*fbm(X,Y,.12,4,.5,841,0)-.05*np.exp(-(X/(.05))**2)+.0045*np.sin(Y*2*np.pi/.62)*(.6+.4*fbm(X,Y,.3,3,.5,851,0))-.16*np.exp(-e/.07)+.010*fbm(X,Y,1.4,4,.55,861,0); d=np.hypot(X-w*.31,Y+h*.37); return Z-.05*np.exp(-(d/.8)**2)
v,f,uv,tp=sheet(w,h,760,690,box,T-.01); put('parcel',v,f,uv=uv,top=tp); META['parcel']=dict(x=67+12.25,y=88.5+13.5,r=-1.9)
np.savez_compressed('data/table.npz',**O); json.dump(dict(U=U,WR=WR,HR=HR,meta=META),open('data/table.json','w')); print({k:O[k].shape for k in O if k.endswith('_v')})
