# long soft folds of a slept-in sheet, height only, 1 m, metres
import numpy as np, cv2, sys
def make(seed,n=16,N=1080,diag=.9):
    r=np.random.default_rng(seed); px=1./N; Y,X=np.mgrid[0:N,0:N].astype(np.float32)*px; H=np.zeros((N,N),np.float32)
    for k in range(n):
        cx,cy=r.uniform(-.05,1.05,2); a=diag+r.normal(0,.42); L=r.uniform(.12,.42); w=r.uniform(.014,.034)*(L/.3)**.35; A=r.uniform(.35,1.)*.36*w; c1=r.normal(0,.55); c2=r.normal(0,1.6)
        u=(X-cx)*np.cos(a)+(Y-cy)*np.sin(a); v=-(X-cx)*np.sin(a)+(Y-cy)*np.cos(a); t=v/L; u=u+c1*L*.35*t*t+c2*L*.08*t**3+.010*np.sin(v*23+k)*.4; wl=w*(1+.5*np.tanh(t*1.4)*r.uniform(-1,1))
        side=np.where(u>0,1.,1.55); e=np.abs(u)/wl*side; prof=np.exp(-e**1.75); H+=A*prof*np.exp(-np.abs(t)**2.6*1.1)*(1+.18*np.sin(v*41+k*2.)*np.exp(-e))
    # the valley floor is not flat either
    g=cv2.resize(r.normal(size=(9,9)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*.0016; return H+g
if __name__=='__main__':
    C=cv2.imread('tex/crumple.png',-1).astype(np.float32)/65535-.5; C=cv2.resize(C,(1080,1080),interpolation=cv2.INTER_AREA)*.044*.30; o=[]
    for sd in (int(a) for a in sys.argv[1:]):
        H=make(sd)+C; gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8*1080; gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8*1080; n=np.stack([-gx,gy,np.ones_like(gx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); L=np.array([.72,.55,.42]); L/=np.linalg.norm(L); im=(np.clip(n@L,0,1)*240).astype(np.uint8); cv2.putText(im,str(sd),(20,60),0,2,255,3); o.append(im)
    k=2; cv2.imwrite('/home/claude/work/shots/fin/linen.jpg',cv2.resize(np.vstack([np.hstack(o[i:i+k]) for i in range(0,len(o),k)]),(1500,1500),interpolation=cv2.INTER_AREA))
