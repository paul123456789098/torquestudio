# the lifted leaf on its own fine grid, so its rim is a clean line
import numpy as np,math
from scipy import ndimage as nd
import clover
from mould import base,smin
h=.0085; x0,x1,y0,y1=-4.25,4.25,-7.7,4.3; u=np.arange(x0,x1,h); v=np.arange(y0,y1,h); X,Y=np.meshgrid(u,v); F=clover.fields(); L=3.55; phi=np.full(X.shape,-1.,np.float64)
for i,a in enumerate([math.radians(a) for a in(47,137,228,316)]):
    s=(X*math.cos(a)+Y*math.sin(a))/L-.03; t=(-X*math.sin(a)+Y*math.cos(a))/L; gx=(s-clover.GX0)/(clover.GX1-clover.GX0)*clover.GN-.5; gy=(t-clover.GY0)/(clover.GY1-clover.GY0)*clover.GN-.5; f=nd.gaussian_filter(F[i].astype(np.float64),1.1); p=nd.map_coordinates(f,[gy.ravel(),gx.ravel()],order=3,mode='nearest').reshape(X.shape); phi=-smin(-phi,-p,.10)
T=np.linspace(0,1,900); sx=1.25*T**1.8; sy=-6.3*T; d=np.full(X.shape,9.)
for k in range(len(T)): d=np.minimum(d,np.hypot(X-sx[k],Y-sy[k])-(.23+.10*T[k]**2))
phi=-smin(-phi,(d/.42),.12); phi=np.maximum(phi,(.55-np.hypot(X,Y))*1.2); phi=nd.gaussian_filter(phi,1.6)
n=1300; _,_,_,_,g=base(n); q=22/(n-1); gf=nd.map_coordinates(np.minimum(g,30),[((Y+11)/q).ravel(),((X+11)/q).ravel()],order=1).reshape(X.shape)
c=lambda a,s:np.clip(np.round(a*s),-32767,32767).astype(np.int16); np.savez_compressed('data/leaf2.npz',x0=x0,y0=y0,h=h,phi=c(phi,16000),g=c(gf,1000)); print(phi.shape,(phi>0).sum())
