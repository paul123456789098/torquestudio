# fire over the flying pieces: soft edges by the averaged distance (a hard z test draws noisy outlines on blurred pieces)
import sys;sys.path.insert(0,'/home/claude/work/film');sys.path.insert(0,'/home/claude/work/film/fluid')
import os;_D='/home/claude/work/film/';os.chdir(_D+'fluid')
from boom_look import *
from dn import parts
MD=12.
def over(exr,d):
    """the printed piece was filmed again (the print slid off it): put that part of the picture in"""
    q=exr.replace('boom_','boomL_');js=q.replace('.exr','.json')
    if q==exr or not(os.path.exists(q) and os.path.exists(js)): return d
    n=parts(q);b=json.load(open(js));H,W=d['Combined'].shape[:2];x0,x1=int(np.ceil(b[0]*W))+2,int(b[2]*W)-2;y0,y1=H-int(b[3]*H)+2,H-int(np.ceil(b[1]*H))-2
    if b[0]<=0:x0=0
    if b[2]>=1:x1=W
    if b[3]>=1:y0=0
    if b[1]<=0:y1=H
    o={}
    for k,v in d.items():
        if k in n and n[k].shape==v.shape: v=v.copy();v[y0:y1,x0:x1]=n[k][y0:y1,x0:x1]
        o[k]=v
    return o
def solid(exr):
    d=over(exr,parts(exr));mk=[q for q in d.keys() if q.lower().startswith('mist')];m=d[mk[0]] if mk else None
    return d['Combined'][...,:3].astype(F),np.minimum(d['Depth.Z'],60).astype(F),(m[...,0] if m.ndim==3 else m).astype(F) if mk else None
def half(a,b):
    """the moment between two renders, each moved half the way along the measured motion"""
    A,B=solid(a),solid(b);g=lambda x:(film(np.ascontiguousarray(x),1.6,grain=0).mean(2)*255).clip(0,255).astype(np.uint8);D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);D.setFinestScale(1);f=D.calc(g(A[0]),g(B[0]),None);f=cv2.GaussianBlur(np.stack([cv2.medianBlur(f[...,k].astype(np.float32),5) for k in(0,1)],2),(0,0),2.);H,W=f.shape[:2];X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    w=lambda q,k,n=cv2.INTER_LINEAR:cv2.remap(q,X+f[...,0]*k,Y+f[...,1]*k,n,borderMode=cv2.BORDER_REPLICATE)
    return .5*(w(A[0],-.5)+w(B[0],.5)),np.minimum(w(A[1],-.5,cv2.INTER_NEAREST),w(B[1],.5,cv2.INTER_NEAREST)),.5*(w(A[2],-.5)+w(B[2],.5)) if A[2] is not None else None
def rayk(C,W,H):
    """how much longer the way along a ray is than its depth"""
    j=C;t=math.tan(math.radians(j['fov'])/2);x=((np.arange(W)+.5)/W*2-1)*t;y=(1-(np.arange(H)+.5)/H*2)*t*H/W;X,Y=np.meshgrid(x,y);return np.sqrt(1+X*X+Y*Y).astype(F)
FE=[.040,.044,.060,.17,.62]   # how open the lens is for the fire: early, middle, late
def puddle(x,Zp,j,s,L,go2,i):
    """standing water shows the fire itself: the ball of light rendered there only says where nothing stands in between"""
    H,W=Zp.shape;at=np.array(j['at'],float);f=np.array(j['to'],float)-at;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f);t=math.tan(math.radians(j['fov'])/2);X=((np.arange(W)+.5)/W*2-1)*t*W/H;Y=(1-(np.arange(H)+.5)/H*2)*t;dz=f[2]+X[None]*r[2]+Y[:,None]*u[2];ln=np.sqrt(1+X[None]**2+Y[:,None]**2)
    pz=cv2.medianBlur(np.clip(at[2]+Zp*dz,-1,1).astype(np.float32),5);m=((np.abs(cv2.GaussianBlur(pz,(0,0),1.5))<.0085)&(Zp<30)).astype(np.float32);m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),(0,0),1.5)
    if m.max()<.1: return x
    co=np.clip(-dz/ln,0,1);Fr=(.02+.98*(1-co)**5).astype(F);h=float(np.load(_D+'fluid/heat.npy')[min(i,43)][0]);E=9*min(1.,h/8.);V=np.clip((x[...,0]/(E*Fr+1e-4)-.22)/.40,0,1);V=V*np.clip((.40-x[...,2]/(x[...,0]+1e-4))/.12,0,1);V=cv2.GaussianBlur(V.astype(np.float32),(0,0),1.2)[...,None]
    gz=.76-.639*.735/.615;a_,t_=j['wat'],j['wto'];C2=Cam([a_[0],a_[1],2*gz-a_[2]],[t_[0],t_[1],2*gz-t_[2]],j['fov'],W,H);q=go2(C2,np.full((H,W),60.,F))[::-1]
    rn=np.random.default_rng(i);yy,xx=np.meshgrid(np.arange(H,dtype=np.float32),np.arange(W,dtype=np.float32),indexing='ij');wv=lambda sd,sy: cv2.resize(cv2.GaussianBlur(np.random.default_rng(sd).normal(size=(H//4,W//4)).astype(np.float32),(0,0),6.,sigmaY=sy),(W,H),interpolation=cv2.INTER_CUBIC)*36*W/640;q=cv2.remap(np.ascontiguousarray(q.astype(np.float32)),xx+wv(3,1.4),yy+wv(4,1.4)*.8,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=cv2.GaussianBlur(q,(0,0),1.2,sigmaY=2.6)
    Fr=Fr[...,None];bg=np.array([.022,.016,.060],F);inn=Fr*(q[...,:3]+(1-q[...,3:])*bg);out=x*(1-q[...,3:]*.96)+Fr*q[...,:3]
    # beyond the ball the fire goes on, except where something dark stands in front of it
    k2=np.ones((2*round(3*W/640)+3,)*2,np.uint8);V=cv2.GaussianBlur(cv2.dilate(V[...,0].astype(np.float32),k2),(0,0),1.3)[...,None];lu=cv2.medianBlur((x.mean(2)/(Fr[...,0]+1e-3)).astype(np.float32),5);dk=cv2.morphologyEx(1-np.clip((lu-.012)/.014,0,1).astype(np.float32),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*round(20*W/640)+1,)*2));free=cv2.GaussianBlur(1-dk,(0,0),1.6)[...,None]*float(np.clip((i-1)/4.,0,1));y=(x*(1-free)+out*free)*(1-V)+inn*V
    return x*(1-m[...,None])+y*m[...,None]
def flame(i): return table(20.*float(np.interp(i,[0,4,14,26,43],FE)))*np.array([1.12,.86,.56],F)
def comp(i,exr,step=.8,r=0,shot='boom'):
    x,Z,mm=half(*exr) if isinstance(exr,tuple) else solid(exr);H,W=Z.shape;j=json.load(open(_D+f'out/{shot}.json'));ks=j.get('ks',1.);Z=(Z/ks).astype(F);mm=None if mm is None else (mm/ks).astype(F);SC=(H/math.tan(math.radians(j['fov'])/2))/(656/math.tan(math.radians(14.2)));r=r or round(14*SC);C=Cam(j.get('wat',j['at']),j.get('wto',j['to']),j['fov'],W,H);s=load(i);c,h,rr=lights(s,1);k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    # every pixel is a mix of two depths: its own and the other one found around it; the averaged distance says how much of each
    rk=rayk(j,W,H);D=np.minimum(Z*rk,MD);dn_=cv2.erode(D,k);df=cv2.dilate(D,k);near=(D-dn_)<.5*(df-dn_);n=np.where(near,D,dn_);f=np.where(near,df,D);dm=mm*MD if mm is not None else cv2.GaussianBlur(D,(0,0),2.2)
    a=np.where(f-n>.06,(f-dm)/np.maximum(f-n,.06),1.);w_=np.clip((f-n-.14)/.26,0,1);a=1-(1-np.clip((a-.04)/.92,0,1))*w_*w_*(3-2*w_);a=a.astype(F);nz=(np.abs(D-cv2.medianBlur(D.astype(np.float32),5))>.035).astype(F);nz=np.clip(cv2.GaussianBlur(nz,(0,0),3.5*SC)*9-.35,0,1)[...,None];m_=near.astype(np.float32);g_=lambda q:cv2.GaussianBlur(q.astype(np.float32),(0,0),.8*SC);a=np.where(near,g_(a*m_)/np.maximum(g_(m_),1e-3),g_(a*(1-m_))/np.maximum(g_(1-m_),1e-3)).astype(F)[...,None];Zn=(n/rk).astype(F);Zf=np.where(f>=MD-.01,60.,f/rk).astype(F)
    R=max(.3,rr/.86);s=finer(s,2,c,R)
    L=[(c,(5.2*h,2.5*h,.9*h),.45),((-5.6,-1.6,1.4),(5.,.6,1.),1.),((5.8,-.8,1.8),(2.6,1.5,8.),1.)]
    go2=lambda C_,z:march(s,C_,L,(.02,.014,.045,.03,.02,.07),7.,flame(i).astype(F),TM,10.,step=step,g=.3,q=4,zbuf=np.ascontiguousarray(z));go=lambda z:go2(C,z)
    if shot=='pboom': x=puddle(x,Z*ks,j,s,L,go2,i).astype(F)
    A=go(Zn);B=go(Zf);o=A*a+B*(1-a);lg=lambda q:np.expm1(cv2.GaussianBlur(cv2.medianBlur(cv2.medianBlur(cv2.medianBlur(np.log1p(np.maximum(q,0)).astype(np.float32),5),5),5),(0,0),1.8*SC));o=(o*(1-nz)+lg(o)*nz).astype(F);return x*(1-o[...,3:])+o[...,:3],Z,o
if __name__=='__main__':
    out=[]
    for i in(2,14,26,38):
        t=__import__('time').time();y,_,_=comp(i,f'../out/bt_{i:03d}.exr');print(i,round(__import__('time').time()-t,1),'s');out.append((film(y,1.2,grain=.02)[...,::-1]*255).astype(np.uint8))
    cv2.imwrite('/home/claude/work/shots/bt.jpg',np.vstack([np.hstack(out[:2]),np.hstack(out[2:])]),[1,92])
