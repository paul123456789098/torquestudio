"""what the page does to a frame: glare of the lens, halation, print curve, grain. grade.py in.exr out.jpg [exposure]"""
import sys,os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np
def load(p):
    import OpenEXR
    c=OpenEXR.File(p).channels(); k=[q for q in c if q in('RGB','RGBA') or q.endswith('Combined.RGBA') or q.endswith('Combined.RGB')][0]; return np.nan_to_num(c[k].pixels[:,:,:3].astype(np.float32),posinf=60000.)
def blur(a,s):
    k=max(1,int(s/6)); h,w=a.shape[:2]; b=cv2.resize(a,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),s/k,borderType=cv2.BORDER_REPLICATE); return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC)
def lens(a,k=1.,st=.010):
    """light that wanders inside the glass and the film: veil, red halation, a thin streak from the hottest points"""
    w=a.shape[1]; hi=np.minimum(a,12.); g=sum(c*blur(hi,w*s) for c,s in((.040,.0016),(.022,.006),(.010,.020),(.006,.055)))
    red=np.clip(hi[:,:,:1]-.5,0,6); r3=np.repeat(red,3,2); hal=blur(r3,w*.0030)*np.array([.075,.010,.003],np.float32)+blur(r3,w*.010)*np.array([.026,.0025,.0008],np.float32)
    b=np.clip(a-1.5,0,10); n=max(2,w//640); s=cv2.resize(b,(w//n,b.shape[0]//n),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),sigmaX=w/n*.075,sigmaY=.7); sk=cv2.resize(s,(w,b.shape[0]),interpolation=cv2.INTER_CUBIC)*st
    return a*.93+k*(g+hal+sk)
def curve(x,exp=1.,con=1.):
    """negative and print: deep but open blacks, long shoulder; a very strong red walks towards orange and only then to white"""
    x=np.maximum(x*exp,0); M=np.array([[.945,.045,.010],[.030,.940,.030],[.012,.050,.938]],np.float32); x=x@M.T
    l=np.log2(x/.18+2**-11); g=np.array([.80,.785,.77],np.float32)*con; t=1/(1+np.exp(-(l-.10)*g)); t0=1/(1+np.exp(-(-11-.10)*g)); t=np.clip((t-t0)/(1-t0),0,1); d=t**1.45*1.02
    y=d@np.array([.30,.55,.15],np.float32); d=y[...,None]+(d-y[...,None])*1.06; sh=np.clip(1-d*6,0,1)**2; d=d+sh*np.array([.0004,.0007,.0014],np.float32); return np.clip(d,0,1)
def grain(d,seed=0,k=1.):
    h,w=d.shape[:2]; r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.normal(size=(h,w,3)).astype(np.float32),(0,0),w/1512*.55+.15); n/=n.std(); m=n.mean(2,keepdims=True)*1.732; n=m*.8+n*.35; y=d.mean(2,keepdims=True); a=.030*np.sqrt(np.clip(y,0,1))*(1.15-y)+.004; return np.clip(d+n*a*k,0,1)
def vign(a):
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); r=((x/w-.5)**2*1.1+(y/h-.5)**2*.55); return a*(1-.75*r)[...,None]
def out(d): return (np.clip(np.where(d<.0031308,12.92*d,1.055*np.maximum(d,1e-9)**(1/2.4)-.055),0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    a=load(sys.argv[1]); e=float(sys.argv[3]) if len(sys.argv)>3 else 1.; d=grain(curve(vign(lens(a)),e)); cv2.imwrite(sys.argv[2],(np.clip(d,0,1)**(1/1.0)*255+.5).astype(np.uint8)[:,:,::-1] if False else out(d)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])
