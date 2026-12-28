import sys; sys.path.insert(0,'/home/claude/og/site/tools'); from assets import *
from shapely.affinity import scale,translate
T='/home/claude/og/tex/'
for i,k in enumerate(('board','panel','floor','cut')):
    for s,q in (('a',84),('n',88)): add(f't:{k}:{s}',webp(cv2.imread(T+f'{k}_{s}.png')[...,::-1],q),w=2048); print(' tex',k,s,IDX[f't:{k}:{s}']['n']//1024,'KB')
lut=np.load(O+'sky.npy'); a=np.ones(lut.shape[:3]+(4,),np.float16); a[...,:3]=lut; add('sky',zlib.compress(a.tobytes(),9))
geo('a1'); geo('a1_plate'); light('a1',[0,1,2],2048 if '--full' in sys.argv else 1024)
S=pickle.load(open('/home/claude/og/bl/letters.pkl','rb')); g,w=S['hero']; TXW,X0,CAPD=14.4,-8.3,2.15
sdf('hero',translate(scale(g,TXW/w,CAPD,origin=(0,0)),X0,0),(X0-.5,-.35,X0+TXW+.5,CAPD+.35),2048,.10)
import olive; t=olive.make(4); TX,TZ,TS=10.2,-7.2,1.18; f=lambda v:np.array([TX,-.12,TZ])+np.array(v)*TS
v=np.array([f(x) for x in t.v],np.float32); n=np.array(t.n,np.float32); uv=np.array(t.uv,np.float32); w_=np.array(t.w,np.float32); buf=np.concatenate([v,n,uv,w_[:,None]],1).astype(np.float32); ix=np.array(t.f,np.uint32).astype(np.uint16)
add('trunk',zlib.compress(buf.tobytes()+ix.tobytes(),9),nv=len(v),ni=ix.size); L=np.zeros((len(t.leaf),12),np.float32); r=np.random.default_rng(1)
for i,(p,d,nn,l,fl) in enumerate(t.leaf): L[i]=[*f(p),l*TS,*d,fl,*nn,r.random()]
add('leaves',zlib.compress(L.astype(np.float16).tobytes(),9),n_=len(L)); write('/home/claude/og/site/dev/assets.bin')
