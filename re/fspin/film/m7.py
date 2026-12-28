import sys; f=sys.argv[1]; sys.argv=['',f]; exec(open('mix.py').read())
ui=cv2.imread('ui_m.png',cv2.IMREAD_UNCHANGED).astype(np.float32); lam=lambda v:{f'L{j}':v for j in range(5)}
OV=(24,64); DW,DH=393,852
def comp(o,s):
    h,w=o.shape[:2]; k=w/(DW+2*OV[0]); x0,y0=int(OV[0]*k),int(OV[1]*k); o=o[y0:y0+int(DH*k),x0:x0+int(DW*k)]; u=cv2.resize(ui,(int(DW*k),int(745*k)),interpolation=cv2.INTER_AREA); u=np.vstack([u,np.zeros((o.shape[0]-u.shape[0],u.shape[1],4),np.float32)]) if o.shape[0]>u.shape[0] else u[:o.shape[0]]; u=u[:,:o.shape[1]]; a=u[:,:,3:]/255*s; return (o*(1-a)+u[:,:,:3][:,:,::-1]*a).astype(np.uint8)
S=[dict(**lam(1.),D0=.25,D1=.12,K=1.6,B=.42,S=1.),dict(**lam(0),D0=.2,D1=.1,K=.4,B=.3,S=.5),dict(**lam(.72),D0=.09,D1=.09,D2=.09,D3=.09,D4=.09,D5=.05,K=3.,B=.5,S=1.6)]
o=[comp(mix(s,1.,3,.5),1 if i==0 else 0) for i,s in enumerate(S)]; h=np.hstack(o); cv2.imwrite('/tmp/m7.jpg',h[:,:,::-1],[1,90]); print(h.shape)
import json,os
if os.path.exists('/tmp/gm_white.exr'):
    cr=json.load(open('/tmp/gm_crop.json')); X=clean(layers('/tmp/gm_white.exr')); L2=dict(L)
    for k in X: q=L[k].copy(); a=X[k]; b=q[cr[1]:cr[3],cr[0]:cr[2]]; q[cr[1]:cr[3],cr[0]:cr[2]]=b+(a-b)*.10; L2[k]=q
    L.update(L2); o=[comp(mix(s,1.,3,.5),1 if i==0 else 0) for i,s in enumerate(S)]; cv2.imwrite('/tmp/m7.jpg',np.hstack(o)[:,:,::-1],[1,90])
