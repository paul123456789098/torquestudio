"""negative to print: the same steps the page does live"""
import numpy as np,cv2,sys,OpenEXR
def load(p):
    f=OpenEXR.File(p); return {k:v.pixels for q in f.parts for k,v in q.channels.items()}
def comb(ch,gains=None):
    ks=list(ch); B=[k for k in ks if k.split('.')[-1] in('Combined','RGBA') or k in('RGB','RGBA')]; g=[k for k in ks if 'Combined_' in k]
    if gains and g: return sum(ch[k][...,:3].astype(np.float32)*np.float32(gains.get(k.split('Combined_')[1].split('.')[0],1.)) for k in g)
    k=next(k for k in ks if 'Combined' in k and 'Combined_' not in k) if any('Combined' in k for k in ks) else B[0]; return ch[k][...,:3].astype(np.float32)
def film(x):
    """soft shoulder, open toe; per channel so highlights lose colour like film"""
    a,b,c,d,e=2.51,.03,2.43,.59,.14; y=(x*(a*x+b))/(x*(c*x+d)+e); return np.clip(y,0,1)
def grade(L,ev=0.,grain=1.,seed=0,bloom=1.,sat=.92,vig=.35):
    L=np.nan_to_num(L)*2**ev; h,w=L.shape[:2]; k=w/1920.
    hi=np.minimum(np.maximum(L-.9,0),30); s=cv2.resize(hi,(w//4,h//4),interpolation=cv2.INTER_AREA); b=0
    for r,a in ((3,.10),(10,.055),(30,.030),(80,.018)): b=b+a*cv2.GaussianBlur(s,(0,0),r*k)
    b=cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR); red=cv2.resize(cv2.GaussianBlur(s,(0,0),5*k),(w,h))*np.array([.10,.022,.004],np.float32)
    L=L+bloom*(b+red*.6); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r2=((xx/w-.5)**2+((yy/h-.5)*h/w)**2)*4; L=L*(1/(1+vig*r2)**2)[...,None]
    y=L.mean(-1,keepdims=True); L=np.maximum(y+(L-y)*sat,0); P=film(L*.85); P=np.where(P<=.0031308,P*12.92,1.055*np.maximum(P,1e-6)**(1/2.4)-.055); P=.018+P*.975
    if grain:
        rng=np.random.default_rng(seed); g=cv2.GaussianBlur(rng.normal(size=(h,w,3)).astype(np.float32),(0,0),max(.35,.75*k)); g=g/g.std(); g=g*.55+g.mean(-1,keepdims=True)*1.1; l=P.mean(-1,keepdims=True); P=P+g*grain*.020*min(1,k)*(.35+1.3*np.sqrt(np.clip(l*(1-l)*4,0,1)))
    return (np.clip(P,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    p=sys.argv[1]; ev=float(sys.argv[2]) if len(sys.argv)>2 else 0.; ch=load(p); print([k for k in ch][:14]); L=comb(ch); print('mean',L.mean(),'p50',np.median(L),'p99',np.percentile(L,99)); cv2.imwrite(p.replace('.exr','.png'),grade(L,ev)[...,::-1])
