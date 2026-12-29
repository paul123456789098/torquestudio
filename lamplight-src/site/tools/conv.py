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
def panes(z,cam):
    """the glass of the eight windows, one mask for each"""
    X=world(z,cam); o=[]
    for z0 in (1.10,4.42):
        for i in range(4):
            q=(X[...,0]>-11.66)&(X[...,0]<-11.637)&(np.abs(X[...,1]-(2.2+(i-1.5)*2.14))<.715)&(X[...,2]>z0)&(X[...,2]<z0+2.1)
            if q.sum()>400: o.append(q)
    return o
def still(L,Q,k=1.22):
    """words stand on that glass: whatever is mirrored in it would sit between the letters, so it is taken down to the tone of the pane"""
    L=L.copy()
    for q in Q: v=L[q]; l=v.max(1); cap=max(np.percentile(l,45)*k,1e-5); L[q]=v*(np.where(l>cap,cap*(1+.03*np.log(np.maximum(l,cap)/cap)),l)/np.maximum(l,1e-9))[:,None]
    return L
KD=(np.sin(np.radians(216)),np.cos(np.radians(216))); KX=(KD[1],-KD[0]); KO=(-4.6-KD[0]*.95,-3.4-KD[1]*.95)
def noise(u,v,seed,n=256):
    r=np.random.default_rng(seed).random((n,n),np.float32); return cv2.remap(r,(u%(n-1)).astype(np.float32),(v%(n-1)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def roof(z,cam):
    """the kiosk roof is one flat sheet in the scene: here it gets its seams, laps, caps on the hips and years of weather. Returns the mask and what every light on it is multiplied by"""
    P=world(z,cam); m0=(P[...,2]>3.165)&(P[...,2]<3.97)&(z<30); q=P[...,:2]-np.array(KO); x=q@np.array(KX); y=q@np.array(KD); h=P[...,2]; t=np.clip((h-3.18)/.77,0,1); hw=1.85-1.15*t; yf=-.30+1.05*t; yb=2.20-1.05*t
    fr=(np.abs(y-yf)<.035)&(np.abs(x)<hw+.03); bk=(np.abs(y-yb)<.035)&(np.abs(x)<hw+.03); sd=(np.abs(np.abs(x)-hw)<.035)&(y>yf-.03)&(y<yb+.03); tp=(h>3.935)&(np.abs(x)<.72)&(y>.73)&(y<1.17); m=m0&(fr|bk|sd|tp)
    if m.sum()<1500: return None
    side=sd&~fr&~bk; u=np.where(side,y-.95,x); edge=np.where(side,np.minimum(y-yf,yb-y),hw-np.abs(x)); s=t*1.302; W=.29; k=np.round(u/W); d=u-k*W; pid=np.floor(u/W); sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    f=.80+.34*noise(pid*7.3+np.where(side,31,0),np.full_like(k,5.5),3); f*=.62+.76*noise(u*11,s*1.7,5); f*=.80+.40*noise(u*46,s*7,7); f*=.90+.20*noise(u*150,s*150,9)
    lap=s-(.45+.42*noise(pid*3.1+np.where(side,17,0),np.full_like(k,9.5),11)); f*=1-.50*np.exp(-(lap/.007)**2); f*=1+.25*np.exp(-((lap-.014)/.008)**2)
    rib=1-sm(.008,.013,np.abs(d)); f=f*(1-rib)+rib*1.45; f*=1-.55*sm(.040,.013,d)*(d>.011); f*=1-.30*sm(-.030,-.013,d)*(d<-.011)
    cap=1-sm(.036,.044,edge); f=f*(1-cap)+cap*(1.25-.9*np.abs(edge-.018)/.03); f*=1-.5*np.exp(-((edge-.052)/.007)**2); f*=1-.45*np.exp(-(s/.022)**2); f=np.clip(f,.12,1.9)
    pat=sm(.50,.72,noise(u*5+40,s*1.1+9,13))*(1-cap); tint=np.stack([1-.10*pat,1+.10*pat,1-.06*pat],-1); g=np.where(tp&~fr&~bk&~side,.8,f)[...,None]*tint; soft=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]*m[...,None]
    return m,(1+(g-1)*soft).astype(np.float32)
FSRC=os.environ.get('FSRC','/mnt/user-data/uploads/claude-blend/out/re_lamplight/full2'); FZ=os.environ.get('FZ','/tmp/z2/F_z.exr')
def local(X): q=X[...,:2]-np.array(KO); return q@np.array(KX),q@np.array(KD),X[...,2]
def letters(P,X):
    """the bronze name on the kiosk catches a little more of the bulbs above it"""
    x,y,h=local(X); L=dict((p[0],p[1]) for p in P)['prac']; m=((np.abs(x)<.98)&(y>-.172)&(y<-.112)&(h>2.62)&(h<2.93)&(L[...,0]>1.45*L[...,1])).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.0)[...,None]; print('letters',int(m.sum()))
    return [(p[0],p[1]*(1+m*dict(prac=.95,amb=.5).get(p[0],0)),*p[2:]) if p[0] in('prac','amb') else p for p in P]
def zof(f): za=load(f); return np.minimum(za[[k for k in za if k.startswith('z')][0]],400.)
def borrow(P,z,cam):
    """the kiosk was painted anew for its own view: the views next to it take that paint over, point by point, so that nothing jumps between them"""
    a=load(f'{FSRC}/F_s.exr'); w=load(f'{FSRC}/F_w.exr'); fc=json.load(open(f'{FSRC}/F_cam.json')); fz=zof(FZ); FH,FW=fz.shape; X=world(z,cam); x,y,h=local(X); on=(np.abs(x)<2.0)&(y>-.60)&(y<2.6)&(h>.02)&(h<4.65)&(z<30)
    if on.sum()<2000: return P
    F=letters([('prac',grp(a,'prac')),('amb',grp(a,'amb')),('wd',grp(w,'wd')),('wi',grp(w,'wi'))],world(fz,fc)); F={k:v for k,v in F}
    q=np.concatenate([X[on],np.ones((int(on.sum()),1))],1)@np.linalg.inv(np.array(fc['m'])).T; d=-q[:,2]; u=((q[:,0]/d/fc['hx']+1)*.5*FW-.5).astype(np.float32); v=((1-q[:,1]/d/fc['hy'])*.5*FH-.5).astype(np.float32); ok=(u>4)&(v>4)&(u<FW-5)&(v<FH-5)&(d>.5)
    U=np.zeros(z.shape,np.float32)-9; V=U.copy(); U[on]=u; V[on]=v; Dm=np.zeros(z.shape,np.float32); Dm[on]=d; G=np.zeros(z.shape,bool); G[on]=ok
    near=cv2.remap(fz.astype(np.float32),U,V,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=0); G&=np.abs(near-Dm)<.012+.004*Dm; g=cv2.GaussianBlur(cv2.erode(G.astype(np.float32),np.ones((3,3))),(0,0),.9)[...,None]; print('borrowed',int(G.sum()),'of',int(on.sum())); o=[]
    for p in P:
        if p[0] in F: L=cv2.remap(F[p[0]],U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); p=(p[0],p[1]*(1-g)+L*g,*p[2:])
        o.append(p)
    return o
def retouch(s,n,L,z):
    """small things the renderer leaves: sparkles of the bump on the shutters, two flat lit panes in the gap between the houses"""
    if s=='D' and L.shape[1]==3328:
        L=L.copy()
        if n=='wd':
            for x0,y0,x1,y1 in ((1240,1150,1665,1485),(1900,1145,2420,1515)):
                q=L[y0:y1,x0:x1]; l=q.max(2); m=cv2.medianBlur(cv2.medianBlur(l,5),5); m=cv2.GaussianBlur(m,(0,0),2.0); L[y0:y1,x0:x1]=q*np.minimum(1,1.12*m/np.maximum(l,1e-6))[...,None]
    if s=='M' and n in('prac','amb'):      # the lit sheet at the end of the alley becomes a passage behind an iron gate
        L=L.copy(); H,W=z.shape; yy,xx=np.mgrid[0:H,0:W]; b=(xx>1070)&(xx<1156)&(yy>352)&(yy<470)&(z>23.2)&(z<25.2); xs=xx[b]; ys=yy[b]; v=np.clip((ys-363)/99,0,1); x0=1082+4*v; u=np.clip((xs-x0)/62,0,1)
        k=.045+.20*v**1.7+.9*np.exp(-((u-.36)**2+((v-.20)*1.5)**2)/.0030)+.16*np.exp(-((u-.36)**2+((v-.24)*1.2)**2)/.040); bar=np.abs((u*7+.5)%1-.5)<.10; rail=(np.abs(v-.33)<.017)|(np.abs(v-.80)<.017); k*=np.where(bar|rail,.16,1); L[b]*=(k if n=='prac' else np.full_like(k,.3))[:,None]
    if s in 'CDM' and n=='amb':       # lit panes of the far block: a street away they are a shade, not a lamp
        L=L.copy(); far=(z>17)&(z<90)&(L[...,0]>.02)&(L[...,0]>1.5*L[...,2]); far[:,1216:]&=s!='D'; far[:,:1120]&=s!='D'; L[far]*=.30
    return L
def stop(src,s,q=(72,62,70,56),err=.0010,full=1.0,half=.5):
    a=load(f'{src}/{s}_s.exr'); w=load(f'{src}/{s}_w.exr'); cam=json.load(open(f'{src}/{s}_cam.json')); M=dict(name=s,hx=cam['hx'],hy=cam['hy'],m=[r for r in cam['m'][:3]],p={}); tot=0
    P=[('prac',grp(a,'prac'),300,6.0,q[0],full),('amb',grp(a,'amb'),900,.6,q[1],half),('wd',grp(w,'wd'),120,None,q[2],full),('wi',grp(w,'wi'),600,None,q[3],half)]
    if 'win.R' in a: P.append(('win',grp(a,'win'),300,4.0,q[0],full))
    zf=os.environ.get('Z','/tmp/z')+f'/{s}_z.exr'; za=load(zf) if os.path.exists(zf) else a; z=za[[k for k in za if k.startswith('z')][0]]; z=np.minimum(z,400.); print(s,'depth from',zf if za is not a else 'the plate'); assert z.shape==a['prac.R'].shape,'depth of another size'
    P=[(p[0],retouch(s,p[0],p[1],z),*p[2:]) for p in P]
    if s=='F' and not os.environ.get('MESH'): P=letters(P,world(z,cam))
    if s in 'DEJ' and not os.environ.get('MESH'): P=borrow(P,z,cam)
    if s in 'CDEFJK' and not os.environ.get('MESH'):
        R=roof(z,cam)
        if R:
            print(s,'roof',int(R[0].sum())); 
            for i,p in enumerate(P):
                if p[0]=='win': continue
                L=p[1]*R[1]
                if p[0]=='amb': q=L[R[0]]; l=q@np.array([.2126,.7152,.0722],np.float32); L[R[0]]=(l[:,None]+(q-l[:,None])*.42)*.95
                P[i]=(p[0],L,*p[2:])
    if s in 'GHIJKL' and not os.environ.get('MESH'): Q=panes(z,cam); P=[(p[0],p[1] if p[0]=='win' else still(p[1],Q),*p[2:]) for p in P]
    if s in 'EFGHJKL': P[2]=(*P[2][:4],58,half)           # nothing is thrown on these walls, only the glow of the lantern
    for n,L,k,mx,qq,sc in P:
        if mx is None: mx=float(np.percentile(L,99.95))*1.6
        if os.environ.get('MESH'): M['p']=json.load(open(f'{RAW}/{s}.json'))['p']; break       # only the depth again
        if os.environ.get('ONLY') and n not in os.environ['ONLY'].split(','): M['p'][n]=json.load(open(f'{RAW}/{s}.json'))['p'][n]; continue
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
