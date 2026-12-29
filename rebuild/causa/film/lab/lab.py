# the lab: every frame from the renderer -> a developed picture 1920x1048, 16 bit. lab.py source_dir name [frames]
import sys,os,json,math,time; from grade import *
UP='/mnt/user-data/uploads/claude-blend/out/re_causa/film/'
SUNS={}; SZ=tuple(int(v) for v in os.environ.get('SZ','1920x1048').split('x'))
def dirs(m,W,H):
    c=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x.astype(f32),y.astype(f32)); d=np.stack([X,Y,-np.ones_like(X)],-1)@c[:3,:3].T.astype(f32); return d/np.linalg.norm(d,axis=-1,keepdims=True)
def one(src,k,ev=-1.05,sun=(15.,-122.),**kw):
    rgb,z,_=read(src+'%04d.exr'%k); m=json.load(open(src+'%04d.json'%k)); H,W=z.shape; sun=m.get('sun',sun); e,az=math.radians(sun[0]),math.radians(sun[1]); s=(math.sin(az)*math.cos(e),math.cos(az)*math.cos(e),math.sin(e)); D=dirs(m,W,H); q=m.get('sun_disc',0.)
    if q>0: mu=np.degrees(np.arccos(np.clip(D@np.array(s,f32),-1,1))); far=(z>1.5e4)*q; rgb=rgb+far[...,None]*(np.array([60.,34.,12.],f32)*(1-np.clip((mu-.42)/.05,0,1))[...,None]+np.array([2.6,1.25,.42],f32)*np.exp(-mu/1.6)[...,None]+np.array([.55,.24,.09],f32)*np.exp(-mu/7.)[...,None])
    y=film(lens(vig(haze(rgb,z,D,s,**kw))),m.get('ev',ev)); return cv2.resize(y,SZ,interpolation=cv2.INTER_AREA) if y.shape[1::-1]!=SZ else y
if __name__=='__main__':
    src,name=sys.argv[1:3]; os.makedirs('lab/'+name,exist_ok=True); t=time.time(); n=0
    for f in sorted(os.listdir(src)):
        if not f.endswith('.exr'): continue
        k=int(f[:4]); o='lab/%s/%04d.npy'%(name,k)
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(src+f) and '-f' not in sys.argv: continue
        np.save(o,(np.clip(one(src,k),0,1)*65535+.5).astype(np.uint16)); n+=1
    print(name,n,'frames %.1f s'%(time.time()-t))
