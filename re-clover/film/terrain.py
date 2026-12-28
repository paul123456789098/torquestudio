# broken white marble, seen from a few centimetres above. units: cm
import numpy as np, time, sys
from noise import fbm,facets
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def crackline(X,Y):
    # main crack: from the near left corner to the clover and on to the far edge
    return lambda x: None
def height(X,Y,C=(6.0,0.0),fine=True):
    wx=X+1.6*fbm(X,Y,.09,3,.5,101,0); wy=Y+1.6*fbm(X,Y,.09,3,.5,131,0)
    H=2.2*fbm(wx,wy,.035,4,.45,7,0)
    # big broken steps
    a,e,_=facets(wx+.9*fbm(X,Y,.5,3,.5,9,0),wy*1.25+.9*fbm(X,Y,.5,3,.5,19,0),.085,21,1.05); H+=1.15*a*ss(.0,.10,e)+0*e
    b,e2,_=facets(wx+.35*fbm(X,Y,1.3,3,.5,29,0),wy+.35*fbm(X,Y,1.3,3,.5,39,0),.33,33,1.1); H+=.34*b
    c,e3,_=facets(X+.10*fbm(X,Y,4.,2,.5,49,0),Y+.10*fbm(X,Y,4.,2,.5,59,0),1.25,45,1.2); H+=.085*c
    H+=.055*fbm(X,Y,1.7,5,.55,61,1)
    # a calmer place for the clover, the near edge falls away
    r=np.hypot(X-C[0],(Y-C[1])*1.0); H=H*(.30+.70*ss(2.5,11,r))
    H-=5.5*ss(-24,-33,Y)**1.5; H+=1.5*ss(-9,-20,Y)*ss(-2,-14,X)*(.6+.8*fbm(X,Y,.12,3,.5,71,0)); H+=1.0*ss(-10,-20,Y)*ss(10,20,X)
    # cracks
    t=(Y+30)/60; path=-9+15*ss(0,.5,t)+(X*0)+1.7*np.interp(Y,np.linspace(-40,60,60),np.cumsum(np.random.default_rng(5).normal(0,.42,60))*.55)+.35*fbm(X*0,Y,.9,4,.55,81,0)
    x0=np.interp(0,np.linspace(-40,60,60),np.cumsum(np.random.default_rng(5).normal(0,.42,60))*.55); d=np.abs(X-(path-(1.7*x0)+(C[0]-(-9+15*ss(0,.5,.5))))); w=.20+.14*fbm(X*0,Y,.35,2,.5,91,0); w=w+.10*np.exp(-((Y-C[1])/1.2)**2); H-=1.9*(1-ss(w*.35,w+.22,d)); H+=.10*np.exp(-((d-.5)/.35)**2)
    p2=C[0]+.6+(Y-C[1])*-.55+.5*fbm(Y,X*0,.5,3,.5,95,0); m=ss(.2,1.5,Y)*(1-ss(9,14,Y)); d2=np.abs(X-p2); H-=.9*m*(1-ss(.03,.16,d2))
    if fine: H+=.016*fbm(X,Y,7.,4,.6,111,1)+.007*fbm(X,Y,26.,3,.6,121,0)
    return H.astype(np.float32)
def grid(q=1.):
    """rows follow the distance from the camera: fine near, coarse far"""
    n=int(1500*q); t=np.linspace(0,1,n); y=-34+4.*(np.exp(t*np.log(1+92/4.))-1)*1.0
    y=np.concatenate([np.linspace(-34,-14,int(420*q),endpoint=False),np.linspace(-14,12,int(980*q),endpoint=False),12+np.linspace(0,1,int(380*q))**1.6*48]); X0=np.linspace(-1,1,int(1700*q)); 
    X0=np.sign(X0)*np.abs(X0)**1.0; W=np.interp(y,[-34,-14,0,12,60],[14,19,24,32,62]); Y,U=np.meshgrid(y,X0,indexing='ij'); X=U*W[:,None]+np.interp(y,[-34,0,60],[0,2,4])[:,None]; return X.astype(np.float64),Y.astype(np.float64)
def build(q=1.):
    X,Y=grid(q); H=height(X,Y); n,m=X.shape; v=np.stack([X,Y,H],-1).reshape(-1,3).astype(np.float32); i=np.arange(n*m).reshape(n,m); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4).astype(np.int32); return v,f,(X,Y,H)
if __name__=='__main__':
    t=time.time(); v,f,(X,Y,H)=build(float(sys.argv[1]) if len(sys.argv)>1 else .5); np.savez('/tmp/terr.npz',v=v,f=f); i=np.argmin((X-6)**2+(Y)**2); print(len(v),'verts',round(time.time()-t,1),'s height at clover',H.ravel()[i],'range',H.min(),H.max())
    import cv2
    gy,gx=np.gradient(height(*np.meshgrid(np.linspace(-20,26,1200),np.linspace(-30,30,1500))),.04,.0383); s=np.clip(.55+.5*(gx*.7-gy*-.5)/np.sqrt(1+gx**2+gy**2),0,1); cv2.imwrite('/tmp/terr.png',cv2.resize((s[::-1]*255).astype(np.uint8),(800,1000)))
