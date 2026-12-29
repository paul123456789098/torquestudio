"""python3.13 veins.py <src root> <dst root> take ... : takes the two stubs of veins at the right side out of the pictures. under a lamp from the right they, the gap above them and the branch over it look like a face.
where they stand is known from the depth, behind them is nothing but the smooth wall: its colour is laid through them, their soft outline is taken off what stands in front"""
import sys,os,glob,json,shutil,numpy as np,cv2,OpenEXR; sys.path.insert(0,'/home/claude/film'); from grade import load
def world(k,z):
    m=np.array(k['m']).reshape(3,4); H,W=z.shape; fx=k['mm']/36.; as_=16/9; u=(np.arange(W)+.5)/W; v=1-(np.arange(H)+.5)/H; X,Y=np.meshgrid((u-.5+k['sx'])/fx,(v-.5+k['sy']*as_)/(fx*as_)); return np.stack([(m[i,0]*X+m[i,1]*Y-m[i,2])*z+m[i,3] for i in range(3)],-1)
def stubs(P): x,y,z=P[...,0],P[...,1],P[...,2]; return ((x>1.75)&(y>.95)&(y<9)&(z>7.2)&(z<11.62)).astype(np.uint8)
def one(L,k,z,m):
    H,W=L.shape[:2]; h,w=z.shape; q=W//w; M=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST); ys,xs=np.nonzero(M)
    if len(xs)<50: return L
    x0,x1,y0,y1=max(0,xs.min()-150),min(W,xs.max()+190),max(0,ys.min()-120),min(H,ys.max()+120); R=np.s_[y0:y1,x0:x1]; C=L[R].astype(np.float32); M=M[R]; Z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST)[R]
    # the wall: a smooth surface through what is seen of it round the heart
    far=cv2.erode((Z>150).astype(np.uint8),np.ones((19,19),np.uint8))>0; yy,xx=np.mgrid[0:C.shape[0],0:C.shape[1]]; X=xx/C.shape[1]-.5; Y=yy/C.shape[0]-.5; B=np.stack([np.ones_like(X),X,Y,X*X*.35,Y*Y*.35],-1); lg=lambda v:np.log(np.maximum(v,1e-5)); dist=cv2.distanceTransform(1-M,cv2.DIST_L2,5); wt=np.exp(-(dist/70.)**2)*far*(C.max(-1)<.5); sel=wt>1e-3; ws=np.sqrt(wt[sel])[:,None]; G=np.vstack([B[sel]*ws,np.diag([0,.02,.02,3.,3.])*np.sqrt(sel.sum()*.02)]); wall=np.stack([np.exp(B@np.linalg.lstsq(G,np.concatenate([lg(C[...,c])[sel]*ws[:,0],np.zeros(5)]),rcond=None)[0]) for c in range(3)],-1)
    r=k['mm']/(10*k['fs'])*abs(132.8-k['fd'])/132.8*k['mm']/36./k['fd']*W/2; s=max(1.2,r*.55); M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); A=cv2.GaussianBlur(M.astype(np.float32),(0,0),s)[...,None]; core=cv2.erode(M,np.ones((9,9),np.uint8)).astype(np.float32)
    ext=np.zeros_like(C); wt=np.zeros(C.shape[:2],np.float32)
    for e in (3,8,20,50): a=cv2.GaussianBlur(core,(0,0),e); f=np.clip(a*50,0,1)*(1-np.clip(wt,0,1)); ext+=(cv2.GaussianBlur(C*core[...,None],(0,0),e)/np.maximum(a,1e-6)[...,None])*f[...,None]; wt+=f
    edge=np.maximum(C+A*(wall-ext/np.maximum(wt,1e-3)[...,None]),0); inn=np.clip((A-.55)/.35,0,1); near=cv2.dilate((Z<150).astype(np.uint8)&(1-M),np.ones((3,3),np.uint8))[...,None]
    # towards the open wall nothing has to be kept, towards the parts in front their own soft edge has
    front=cv2.GaussianBlur((((Z<150)&(M==0)).astype(np.float32)),(0,0),s*2.2)[...,None]; w_=np.clip(np.maximum(inn,(1-np.clip(front*3,0,1))*np.clip(cv2.GaussianBlur(cv2.dilate(M,np.ones((13,13),np.uint8)).astype(np.float32),(0,0),2.5),0,1)[...,None]),0,1); O=edge*(1-w_)+wall*w_; keep=np.clip(cv2.GaussianBlur(cv2.dilate(M,np.ones((21,21),np.uint8)).astype(np.float32),(0,0),3),0,1)[...,None]; L=L.copy(); L[R]=C*(1-keep)+O*keep; return L
if __name__=='__main__':
    S,D=sys.argv[1:3]
    for t in sys.argv[3:]:
        d='%s/%s'%(D,t); os.makedirs(d,exist_ok=True)
        for j in sorted(glob.glob('%s/%s/[0-9]*.json'%(S,t))):
            n=os.path.basename(j)[:-5]; k=json.load(open(j)); f=np.load(j[:-5]+'_z.npz'); z,o=f['z'],f['id']; m=stubs(world(k,z)); L=load(j[:-5]+'.exr'); L=(L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1)).astype(np.float32); O=one(L,k,z,m)
            p='%s/%s'%(d,n); [os.remove(p+e) for e in ('.json','.npz','_z.npz','.exr') if os.path.lexists(p+e)]; shutil.copy(j,p+'.json'); shutil.copy(j[:-5]+'.npz',p+'.npz'); z=z.copy(); mm=cv2.dilate(m,np.ones((5,5),np.uint8))>0; z[mm&(z>129.8)&(m>0)]=260.; np.savez_compressed(p+'_z.npz',z=z,id=o); OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':O.astype(np.float16)}).write(p+'.exr'); print(t,n,int(m.sum()))
