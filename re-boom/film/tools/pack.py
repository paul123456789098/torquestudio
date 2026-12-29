# from renders to the files of the page: every light cleaned and packed in log, depth and water beside them
import numpy as np,cv2,OpenEXR,sys,os,json,io
from PIL import Image
from dn import parts,clean
XM,KK=64.,40.;LM=np.log2(1+XM*KK)
def enc(x): return np.log2(1+KK*np.clip(np.nan_to_num(x),0,XM))/LM
def avif(a,path,q=70,sub='4:4:4',speed=4):
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(path,quality=q,subsampling=sub,speed=speed);return os.path.getsize(path)
def aux(Z,cam,zn,out,extra=None,w=None,water=None):
    """inverse depth, near things grown a little so that edges belong to them; mask of standing water"""
    H,W=Z.shape;th=np.tan(np.radians(cam['fov'])/2);tw=th*W/H;at=np.array(cam['at'],float);f=np.array(cam['to'],float)-at;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f)
    y=(1-2*(np.arange(H)+.5)/H)*th;x=(2*(np.arange(W)+.5)/W-1)*tw;pz=at[2]+Z*(f[2]+x[None]*r[2]+y[:,None]*u[2]);wa=((np.abs(pz)<.0035)&(Z<30)).astype(np.float32);wa=cv2.GaussianBlur(cv2.morphologyEx(wa,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),(0,0),1.6)
    if water is not None: wa=water
    iz=np.clip(zn/np.minimum(Z,1e4),0,1).astype(np.float32);k=max(3,int(H/827*5)|1);iz=cv2.dilate(iz,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)));
    s=(W//2,H//2) if w is None else (w,int(w*H/W));a=np.stack([cv2.resize(iz,s,interpolation=cv2.INTER_NEAREST),cv2.resize(wa,s,interpolation=cv2.INTER_AREA),np.zeros((s[1],s[0]),np.float32) if extra is None else cv2.resize(extra,s,interpolation=cv2.INTER_AREA)],2);return avif(a,out,82,'4:4:4')
def plate(exr,name,groups,out='web/dist/',cam=None,merge=None,q=72,half=(),width=None):
    """merge: {'new':['a','b']} adds lights together before packing"""
    d=parts(exr);alb=d['Denoising Albedo'][...,:3] if 'Denoising Albedo' in d else None;nor=d['Denoising Normal'][...,:3];Z=d['Depth.Z'];zn=float(np.percentile(Z,.05))*.96;tot=0;info=[]
    L={g:clean(d['Combined_'+g][...,:3],alb,nor) for g in groups}
    for k,v in(merge or {}).items(): L[k]=sum(L.pop(g) for g in v)
    for k,x in L.items():
        if width: x=cv2.resize(x,(width,int(width*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA)
        if k in half: x=cv2.resize(x,(x.shape[1]//2,x.shape[0]//2),interpolation=cv2.INTER_AREA)
        b=avif(enc(x),f'{out}{name}_{k}.avif',q);tot+=b;info.append((k,x.shape[:2],round(b/1024)))
    b=aux(Z,cam,zn,f'{out}{name}_aux.avif');tot+=b;print(name,info,'aux',round(b/1024),'KB  all',round(tot/1024),'KB',flush=True)
    json.dump({**cam,'asp':Z.shape[1]/Z.shape[0],'zn':zn,'layers':list(L)},open(f'{out}{name}.json','w'))
