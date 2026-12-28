# the mould: raw marble, ground flat, a clover carved into it, glass poured in. heightfields on one grid. units: cm
import numpy as np, math, sys
from scipy import ndimage as nd
from noise import fbm,facets
import clover
HW=11.; 
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*h*k/6
_c={}
def base(n=1400):
    """x,y grid, raw height, depth map of the cavity (0..1 inflated), distance along the cavity from the middle"""
    if n in _c: return _c[n]
    u=np.linspace(-1,1,n); X,Y=np.meshgrid(u*HW,u*HW,indexing='xy')
    F=clover.fields(); L=3.55; phi=np.full(X.shape,-1.,np.float32); A=[math.radians(a) for a in(47,137,228,316)]
    for i,a in enumerate(A):
        s=(X*math.cos(a)+Y*math.sin(a))/L-.03; t=(-X*math.sin(a)+Y*math.cos(a))/L; gx=(s-clover.GX0)/(clover.GX1-clover.GX0)*clover.GN-.5; gy=(t-clover.GY0)/(clover.GY1-clover.GY0)*clover.GN-.5
        p=nd.map_coordinates(F[i],[gy.ravel(),gx.ravel()],order=1,mode='nearest').reshape(X.shape); phi=-smin(-phi,-p,.10)
    # stem: a curved channel
    T=np.linspace(0,1,160); sx=.0+1.25*T**1.8; sy=-6.3*T; d=np.full(X.shape,9.,np.float32); 
    for k in range(len(T)): d=np.minimum(d,np.hypot(X-sx[k],Y-sy[k])-(.23+.10*T[k]**2))
    phi=-smin(-phi,(d/.42),.12); phi=np.maximum(phi,(.55-np.hypot(X,Y))*1.2)
    import heapq
    ins=phi>.0; h=2*HW/(n-1); 
    from skimage.graph import MCP_Geometric
    cost=np.where(ins,1.,1e6); m=MCP_Geometric(cost); g,_=m.find_costs([(n//2,n//2)]); g=np.where(ins,g*h,99.).astype(np.float32)
    raw=1.05+1.1*fbm(X,Y,.10,4,.5,301,0); a,e,_=facets(X+.7*fbm(X,Y,.6,3,.5,311,0),Y+.7*fbm(X,Y,.6,3,.5,321,0),.16,331,1.1); raw+=.75*a; b,_,_=facets(X+.3*fbm(X,Y,1.5,3,.5,341,0),Y+.3*fbm(X,Y,1.5,3,.5,351,0),.55,361,1.1); raw+=.24*b; c,_,_=facets(X,Y,1.8,371,1.1); raw+=.06*c+.05*fbm(X,Y,1.9,5,.55,381,1)+.012*fbm(X,Y,9.,4,.6,391,0)
    _c[n]=(X,Y,raw.astype(np.float32),phi.astype(np.float32),g); return _c[n]
D=.62
def cav(phi): 
    q=np.clip(phi,0,1); return D*np.sqrt(1-(1-q)**2.4)
def ground(p,n=1400):
    """p: 0..1 whole story. returns stone height"""
    X,Y,raw,phi,g=base(n); cut=1.9-1.95*ss(.04,.27,np.array(p)); top=np.minimum(raw,cut); flat=np.clip((raw-cut)/.04,0,1)
    fin=.0011*fbm(X,Y,3.,3,.5,401,0)+.0006*np.sin(Y*36+1.5*fbm(X,Y,.8,2,.5,403,0)*6)*(1-ss(.27,.36,np.array(p))*.8); z=np.where(raw>cut,cut+fin,raw)
    c=ss(.30,.47,np.array(p)); 
    if c>0:
        full=cav(phi); lim=c*D*1.02; dep=np.minimum(full,lim); rough=.010*(1-.75*ss(.45,.49,np.array(p)))*fbm(X,Y,2.6,3,.55,411,0)+.006*(1-ss(.44,.49,np.array(p)))*np.sin(np.hypot(X,Y)*22); z=z-np.where(phi>0,dep+rough*np.clip(phi*6,0,1),0)
    return z.astype(np.float32),flat
def glass(p,n=1400,eps=.006):
    """returns bottom, top, mask, arrival time"""
    X,Y,raw,phi,g=base(n); t=(p-.49)/(.74-.49); 
    if t<=0: return None
    gm=g[g<90].max(); R=gm*1.12*min(1,t)**.82; z,_=ground(p,n); bot=z+eps; arr=(np.clip(g/(gm*1.12),0,1))**(1/.82)
    nose=.36*np.sqrt(np.clip(R-g,0,None)); lvl=-.035+.05*ss(0,.35,1-np.clip(phi*5,0,1))*0; bulge=.10*np.exp(-(np.hypot(X,Y)/1.6)**2)*(1-ss(.85,1.15,np.array(t))); top=np.minimum(lvl+bulge,bot+nose); men=.055*np.exp(-np.clip(phi,0,1)/.035)*(top>lvl-.02); top=np.minimum(top+men,-.004+bulge); mask=(g<R)&(phi>.004)&(top>bot+.002); return bot,np.where(mask,top,bot),mask,arr
if __name__=='__main__':
    import cv2; X,Y,raw,phi,g=base(700); a=np.clip(phi,0,1); b=np.where(g<90,g/g[g<90].max(),0); cv2.imwrite('/tmp/m.png',np.hstack([(a[::-1]*255).astype(np.uint8),(b[::-1]*255).astype(np.uint8),(np.clip((raw[::-1]-raw.min())/(raw.max()-raw.min()),0,1)*255).astype(np.uint8)])); print(raw.min(),raw.max(),g[g<90].max())
