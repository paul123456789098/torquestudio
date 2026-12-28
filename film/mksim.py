import sys,numpy as np; sys.path.insert(0,'.')
import balls; from bowl import *
FPS=120
_r=np.random.default_rng(1); _x=np.sort(_r.uniform(-29.5,40,900)).astype('f'); _O,_E=balls.pour(900,FPS*16,FPS,rate=1e6,spread=.022,rest=.56,w=0,seed=23,collide=0,birth=np.zeros(900,'f'),xs=_x)
SEL=[50,37,98,302,364,354,446,371,570,574,537,672]; HN=len(SEL); HO=_O[:,SEL].copy(); HK=11; HE=[(t_,SEL.index(int(i_)),r_,c_) for t_,i_,r_,c_ in _E if int(i_) in SEL]
NB=1300
O,EV=balls.pour(NB,FPS*31,FPS,rate=105,spread=.03,rest=.5,x0=0,w=5,seed=11); O[...,2]=np.where(O[...,3]>0,O[...,2],-60)
def clock(f):
    # seconds of the pour at a frame of the film
    K=[(0,0),(232,0),(236,.5),(262,6.2),(276,8.3),(290,8.80),(300,8.86),(372,8.97),(384,9.10),(400,9.62),(416,12.2),(444,30.5),(9999,30.6)]; F=[k[0] for k in K]; T=[k[1] for k in K]; i=max(0,min(len(K)-2,int(np.searchsorted(F,f,side='right'))-1)); h=F[i+1]-F[i]; d=[(T[j+1]-T[j])/(F[j+1]-F[j]) for j in range(len(K)-1)]
    m=lambda j:0 if j in(0,len(K)-1) or d[j-1]*d[j]<=0 else 2*d[j-1]*d[j]/(d[j-1]+d[j]); t=(f-F[i])/h; return (2*t**3-3*t*t+1)*T[i]+(t**3-2*t*t+t)*h*m(i)+(3*t*t-2*t**3)*T[i+1]+(t**3-t*t)*h*m(i+1)

F0,F1=226,530; B=np.zeros((F1-F0,NB,3),'f')
for f in range(F0,F1):
    t=clock(f)*FPS; i=min(int(t),len(O)-2); k=t-i; a,b=O[i],O[i+1]; q=a[:,:3]+(b[:,:3]-a[:,:3])*k; B[f-F0]=np.where((a[:,3:]>0)&(b[:,3:]>0),q,[0,0,-60.])
np.savez_compressed('simB.npz',HO=HO[::1].astype('f4'),HE=np.array(HE,'f4'),EV=EV.astype('f4'),BPF=np.round(np.clip(B,-64,64)/.002).astype('i2'))
import os; print('sim',os.path.getsize('simB.npz')//1024,'KB','events',len(EV))
