# EXR light passes of a stop -> compact pictures and a depth mesh
import sys,os,json,subprocess,numpy as np,cv2
sys.path.insert(0,'/home/claude/work'); from sim import load,grp
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); RAW=os.path.join(HERE,'..','raw')
def enc(L,k,mx,crisp=0.):
    n=np.log2(1+mx*k); E=(np.log2(1+np.maximum(L,0)*k)/n*255).astype(np.float32)
    if crisp:      # gives back the fine grain that the denoiser, the packing and the resampling take away; strong edges are left alone
        D=E-cv2.GaussianBlur(E,(0,0),1.15); E=E+crisp*D/(1+(np.abs(D)/14)**2)
    return np.clip(E+.5,0,255).astype(np.uint8),n
def save(a,name,q,scale=1.0):
    if scale!=1: a=cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA)
    im=Image.fromarray(a); im.save(name,quality=q,speed=4,subsampling='4:4:4'); return os.path.getsize(name),a.shape[1],a.shape[0]
SCREENS=[((0,8.2,0),(0,1,0)),((3.62,8.26,0),(.647,.763,0)),((9.0,3.7,0),(.993,.116,0)),((7.0+.222*6,-8.0-.975*6,0),(.222,-.975,0)),((7.0,-8.0,0),(.222,-.975,0)),((-11.5,0,0),(-1,0,0))]
def world(z,cam):
    H,W=z.shape; m=np.array(cam['m']); hx,hy=cam['hx'],cam['hy']; x=((np.arange(W)+.5)/W*2-1)*hx; y=(1-(np.arange(H)+.5)/H*2)*hy; X,Y=np.meshgrid(x,y); return (np.stack([X*z,Y*z,-z,np.ones_like(z)],-1)@m.T)[...,:3]
def panes(L,z,cam):
    """words stand on the glass of the eight windows: lamps mirrored in it would sit between the letters, so they are taken down to the tone of the pane"""
    X=world(z,cam); m=np.zeros(z.shape,bool); L=L.copy()
    for z0 in (1.10,4.42):
        for i in range(4):
            q=(np.abs(X[...,0]+11.65)<.07)&(np.abs(X[...,1]-(2.2+(i-1.5)*2.14))<.715)&(X[...,2]>z0)&(X[...,2]<z0+2.1)
            if q.sum()<400: continue
            v=L[q]; l=v.max(1); cap=max(np.percentile(l,45)*1.35,1e-4); L[q]=v*(np.where(l>cap,cap*(1+.10*np.log(np.maximum(l,cap)/cap)),l)/np.maximum(l,1e-9))[:,None]
    return L
def stop(src,s,q=(72,62,70,56),err=.0010,full=1.0,half=.5):
    a=load(f'{src}/{s}_s.exr'); w=load(f'{src}/{s}_w.exr'); cam=json.load(open(f'{src}/{s}_cam.json')); M=dict(name=s,hx=cam['hx'],hy=cam['hy'],m=[r for r in cam['m'][:3]],p={}); tot=0
    P=[('prac',grp(a,'prac'),300,6.0,q[0],full),('amb',grp(a,'amb'),900,.6,q[1],half),('wd',grp(w,'wd'),120,None,q[2],full),('wi',grp(w,'wi'),600,None,q[3],half)]
    if 'win.R' in a: P.append(('win',grp(a,'win'),300,4.0,q[0],full))
    zf=os.environ.get('Z','/tmp/z')+f'/{s}_z.exr'; za=load(zf) if os.path.exists(zf) else a; z=za[[k for k in za if k.startswith('z')][0]]; z=np.minimum(z,400.); print(s,'depth from',zf if za is not a else 'the plate'); assert z.shape==a['prac.R'].shape,'depth of another size'
    if s in 'GHIJKL' and not os.environ.get('MESH'): P[0]=(P[0][0],panes(P[0][1],z,cam),*P[0][2:])
    if s in 'EFGHJKL': P[2]=(*P[2][:4],58,half)           # nothing is thrown on these walls, only the glow of the lantern
    for n,L,k,mx,qq,sc in P:
        if mx is None: mx=float(np.percentile(L,99.95))*1.6
        if os.environ.get('MESH'): M['p']=json.load(open(f'{RAW}/{s}.json'))['p']; break       # only the depth again
        e,N=enc(L,k,mx,.75 if n in('prac','wd') else 0.); b,W,H=save(e,f'{RAW}/{s}_{n}.avif',qq,sc); M['p'][n]=dict(k=k,n=float(N),w=W,h=H); tot+=b; print(s,n,'max %.3f med %.5f'%(L.max(),np.median(L)),W,H,b//1024,'KB')
    GW=int(os.environ.get('GW','1664')); GH=int(round(GW*z.shape[0]/z.shape[1])); iy=np.clip(((np.arange(GH)+.0)/(GH-1)*(z.shape[0]-1)).round().astype(int),0,z.shape[0]-1); ix=np.clip(((np.arange(GW)+.0)/(GW-1)*(z.shape[1]-1)).round().astype(int),0,z.shape[1]-1)
    zz=z[np.ix_(iy,ix)]; iz=(1/np.maximum(zz,.05)).astype(np.float32); iz=cv2.dilate(iz,np.ones((3,3),np.uint8)); X=world(1/np.maximum(iz,1e-4),cam); wt=np.full(iz.shape,16,np.uint8)
    for p,n in SCREENS: d=np.abs((X-np.array(p))@np.array(n)); wt[d<.05]=80
    iz.tofile(f'/tmp/iz_{s}.f32'); wt.tofile(f'/tmp/iw_{s}.u8'); r=subprocess.run(['node',f'{HERE}/mesh.mjs',f'/tmp/iz_{s}.f32',f'/tmp/iw_{s}.u8',str(GW),str(GH),str(.0008 if s in 'GHIJKL' else err),f'{RAW}/{s}.mesh','200000'],capture_output=True,text=True); print(r.stdout.strip(),r.stderr.strip()[:300]); tot+=os.path.getsize(f'{RAW}/{s}.mesh'); json.dump(M,open(f'{RAW}/{s}.json','w')); print(s,'total',tot//1024,'KB'); return tot
def pano(src,q=(72,60,72,60)):
    a=load(f'{src}/P_s.exr'); w=load(f'{src}/P_w.exr'); M=dict(name='P',p={}); tot=0
    for n,L,k,mx,qq,sc in [('prac',grp(a,'prac'),120,40.,q[0],1),('amb',grp(a,'amb'),900,.8,q[1],.5),('wd',grp(w,'wd'),120,float(np.percentile(grp(w,'wd'),99.9))*1.5,q[2],1),('wi',grp(w,'wi'),600,float(np.percentile(grp(w,'wi'),99.9))*1.5,q[3],.5)]:
        e,N=enc(L,k,mx); b,W,H=save(e,f'{RAW}/P_{n}.avif',qq,sc); M['p'][n]=dict(k=k,n=float(N),w=W,h=H); tot+=b
    json.dump(M,open(f'{RAW}/P.json','w')); print('P total',tot//1024,'KB'); return tot
if __name__=='__main__':
    T=0
    for s in sys.argv[2]: T+=pano(sys.argv[1]) if s=='P' else stop(sys.argv[1],s)
    print('all',T//1024,'KB')
