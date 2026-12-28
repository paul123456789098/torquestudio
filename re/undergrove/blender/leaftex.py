# one chicory leaf blade, 27 x 108 mm: veins of four orders, pressed into a height field. colour is relative (0.5 = the vertex colour), normal in rg, how much light comes through in b
import numpy as np, cv2, sys; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter as G
W,Hh=1024,4096; WM,L=27.,108.; px=WM/W; rng=np.random.default_rng(3)
y,x=np.meshgrid((np.arange(Hh)+.5)/Hh*L,((np.arange(W)+.5)/W-.5)*WM,indexing='ij'); 
def nz(s,seed,oc=4):
    r=np.random.default_rng(seed); o=np.zeros((Hh,W),np.float32); a=1;t=0
    for i in range(oc): n=r.random((max(2,int(L/s*2**i)+3),max(2,int(WM/s*2**i)+3))).astype(np.float32); o+=a*cv2.resize(n,(W,Hh),interpolation=cv2.INTER_CUBIC); t+=a; a*=.55
    return (o/t-.5)*2
wx=x+.55*nz(14,1,3); wy=y+.9*nz(16,2,3); s=y/L; hw=1.05*(1-s)**.8+.16
mid=np.abs(x+.25*np.sin(y*.09)); H=np.zeros_like(x); vein=np.zeros_like(x)
def line(d,w): return np.exp(-(d/w)**2)
for side in(-1,1):
    for k in range(15):
        y0=8+k*7.0+(1.7 if side>0 else 0)+rng.normal()*.8; a=np.clip(x*side,0,None); path=y0+a*.62+a*a*.035+.35*np.sin(a*1.1+k)+.5*nz(9,40+k+side,2); w=(.30*(1-a/14.5)).clip(.07,1)*(1-.35*s); d=np.abs(y-path)*.80; m=(x*side>0); g=line(d,w)*m*np.clip((13.5-a)/3,0,1); vein=np.maximum(vein,g)
        for j in range(3):   # forks
            a0=3.5+j*3.1+rng.normal()*.5; sg=1 if j%2 else -1; b=np.clip(a-a0,0,None); p2=y0+a0*.62+a0*a0*.035+b*(.62+sg*.85)+.3*np.sin(b+j); g=line(np.abs(y-p2)*.7,.12*(1-b/9).clip(.3,1))*m*(a>a0)*np.clip((8-b)/3,0,1); vein=np.maximum(vein,g*.8)
def cells(sz,seed,jx=1.0):
    r=np.random.default_rng(seed); n=int(WM*L/sz**2*1.25); p=np.stack([r.uniform(-WM/2-2,WM/2+2,n),r.uniform(-2,L+2,n)*jx],1); t=cKDTree(p); q=np.stack([wx.ravel(),wy.ravel()*jx],1); d,_=t.query(q,k=2,workers=-1); return (d[:,1]-d[:,0]).reshape(Hh,W),d[:,0].reshape(Hh,W)
e1,c1=cells(2.7,5,.8); e2,c2=cells(1.05,6); e3,_=cells(.46,7)
t1=line(e1,.12); t2=line(e2,.06); t3=line(e3,.035)
rib=line(mid,hw*.62); H+=-.34*vein-.17*t1-.075*t2-.025*t3+.20*np.clip(e1/2.4,0,1)*(1-vein)+.05*np.clip(e2,0,1)-.55*line(mid,hw)+.36*line(mid,hw*.45)
H+=.05*nz(1.2,11,4)+.16*nz(6,12,3); H=G(H,1.2)
gy,gx=np.gradient(H,px); nx,ny=-gx*.9,-gy*.9; l=np.sqrt(nx*nx+ny*ny+1); nx/=l;ny/=l
tint=nz(18,20,4); fine=nz(.5,21,3); base=np.array([.44,.50,.40])[None,None]*(1+.20*tint[...,None]*np.array([1.2,.8,.6])+.07*fine[...,None])
pale=np.array([.92,.88,1.05]); vv=np.clip(.80*vein+.42*t1+.20*t2,0,1)[...,None]; c=base*(1-vv*.30)+pale*vv*.30; rc=np.array([1.25,1.02,1.25]); red=np.array([1.35,.42,.62]); q=(np.clip(1-s*1.9,0,1)**1.3)[...,None]*.75; r_=rib[...,None]; c=c*(1-r_*.9)+(rc*(1-q)+red*q)*r_*.9
sp=np.clip(nz(2.6,30,2)-.62,0,1)*3; c=c*(1-.35*sp[...,None]*np.array([.6,1,1])); c*= (1+.10*np.clip(e1/2.5,0,1)[...,None])
tr=np.clip(.66-.50*np.maximum(vein,.7*t1)-.22*t2-.42*rib+.10*tint+.05*fine,.05,1)
O=sys.argv[1] if len(sys.argv)>1 else '/home/claude/torquestudio/re/undergrove/assets'
a=np.clip(c*.5*1.0+.0,0,1)**(1/2.2); a=(a*255).round().astype(np.uint8)[...,::-1]; n=(np.stack([nx*.5+.5,-ny*.5+.5,tr],-1).clip(0,1)*255).round().astype(np.uint8)[...,::-1]
a=cv2.resize(a,(768,3072),interpolation=cv2.INTER_AREA); n=cv2.resize(n,(768,3072),interpolation=cv2.INTER_AREA)
cv2.imwrite(O+'/leaf_a.webp',a,[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite(O+'/leaf_n.webp',n,[cv2.IMWRITE_WEBP_QUALITY,80]); import os; print([os.path.getsize(O+'/leaf_%s.webp'%k)//1024 for k in 'an'])
cv2.imwrite('/home/claude/work/out/leaf.jpg',np.concatenate([a[500:1300],n[500:1300]],1))
