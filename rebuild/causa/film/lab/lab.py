# the lab: every frame from the renderer -> a developed picture 2112x1152, 16 bit. lab.py source_dir name [frames]
import sys,os,json,math,time; from grade import *
UP='/mnt/user-data/uploads/claude-blend/out/re_causa/film/'
SUNS={}; SZ=tuple(int(v) for v in os.environ.get('SZ','2112x1152').split('x'))
def dirs(m,W,H):
    c=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x.astype(f32),y.astype(f32)); d=np.stack([X,Y,-np.ones_like(X)],-1)@c[:3,:3].T.astype(f32); return d/np.linalg.norm(d,axis=-1,keepdims=True)
EVX=(('sand',((36,0.),(39,.35),(41,.62),(43,.80),(45,.9),(48,1.))),('pt_dusk',((0,1.),(7,0.),(100,0.),(107,2.))),('dusk',((0,1.),(7,0.),(56,0.),(59,2.))),('final',((0,-1.1),(1,-.2),(2,0.)))) # the eye gets used to the dark, and to the morning
def eyes(src,k):
    for n,t in EVX:
        if n in src: return float(np.interp(k,[q[0] for q in t],[q[1] for q in t]))
    return 0.
def still_sea(rgb,z,src,k): # far water: what the hills throw on it must not end like a cut
    from see import load
    H,W=z.shape; i=np.rint(load(src+'%04d.exr'%k)['ViewLayer.Object Index.X'].astype(f32)); b=load(src+'%04d_b.exr'%k)['ViewLayer.Depth.Z'].astype(f32)[:,::-1]; b=cv2.resize(b,(W,H),interpolation=cv2.INTER_NEAREST); m=((i==2)&(b>700)).astype(f32); m=cv2.erode(m,np.ones((3,3),np.uint8)); w=np.clip((z-17.)/22.,0,1); w=(w*w*(3-2*w)*m)[...,None]
    n=cv2.GaussianBlur(m,(0,0),sigmaX=46.*W/2112,sigmaY=.01); q=cv2.GaussianBlur(rgb*m[...,None],(0,0),sigmaX=46.*W/2112,sigmaY=.01)/np.maximum(n,1e-4)[...,None]; return (rgb*(1-w)+q*w).astype(f32)
def one(src,k,ev=-1.05,sun=(15.,-122.),**kw):
    rgb,z,_=read(src+'%04d.exr'%k); m=json.load(open(src+'%04d.json'%k)); H,W=z.shape; sun=m.get('sun',sun); e,az=math.radians(sun[0]),math.radians(sun[1]); s=(math.sin(az)*math.cos(e),math.cos(az)*math.cos(e),math.sin(e)); D=dirs(m,W,H); q=m.get('sun_disc',0.); rgb=still_sea(rgb,z,src,k) if 'dusk' in src or 'sand' in src and k>=42 else rgb
    if q>0: mu=np.degrees(np.arccos(np.clip(D@np.array(s,f32),-1,1))); far=(z>1.5e4)*q; rgb=rgb+far[...,None]*(np.array([60.,34.,12.],f32)*(1-np.clip((mu-.42)/.05,0,1))[...,None]+np.array([2.6,1.25,.42],f32)*np.exp(-mu/1.6)[...,None]+np.array([.55,.24,.09],f32)*np.exp(-mu/7.)[...,None])
    y=film(lens(vig(haze(rgb,z,D,s,**kw))),m.get('ev',ev)+eyes(src,k)); return cv2.resize(y,SZ,interpolation=cv2.INTER_AREA) if y.shape[1::-1]!=SZ else y
if __name__=='__main__':
    src,name=sys.argv[1:3]; os.makedirs('lab/'+name,exist_ok=True); t=time.time(); n=0
    for f in sorted(os.listdir(src)):
        if not f.endswith('.exr'): continue
        k=int(f[:4]); o='lab/%s/%04d.npy'%(name,k)
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(src+f) and '-f' not in sys.argv: continue
        y_=one(src,k)
        if name=='pt_final' and k==4: y_=y_.copy(); y_[:,:56]=y_[:,56:112][:,::-1] # the side of the wall is still in the corner of this picture; the picture before shows the wall better
        np.save(o,(np.clip(y_,0,1)*65535+.5).astype(np.uint16)); n+=1
    print(name,n,'frames %.1f s'%(time.time()-t))
