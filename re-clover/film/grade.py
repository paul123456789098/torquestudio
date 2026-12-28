# the lab: linear light from the renderer -> a frame from a film camera
import numpy as np, cv2, sys, os
def rexr(p):
    import bpy; im=bpy.data.images.load(os.path.abspath(p)); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h,w,4)[::-1,:,:3].copy()
def curve(x,tc=.18,co=1.55,wp=9.,toe=.012):
    """response of a negative and its print: one curve for each colour, so hot light runs through yellow to white"""
    x=np.maximum(x,0)+toe*.0; a=np.power(x/tc,co); W=np.power(wp/tc,co); y=a/(a+4.4); return y*(W+4.4)/W
def grade(a,ex=0.,wb=(1,1,1),co=1.28,sat=1.10,bloom=.055,hal=.05,vig=.22,split=((.985,.995,1.03),(1.02,1.0,.975)),black=.010,gain=1.0,ca=.0009,wp=7.):
    a=a*(2.0**ex)*np.array(wb,np.float32); h,w=a.shape[:2]; a=np.minimum(a,60.); s=w/1920.
    # light scattered in the lens and in the film base
    hi=np.maximum(a-1.4,0); small=cv2.resize(np.minimum(hi,14),(max(8,w//4),max(8,h//4)),interpolation=cv2.INTER_AREA); g=0
    for r,k in((3,.42),(9,.26),(26,.18),(70,.14)): g=g+k*cv2.GaussianBlur(small,(0,0),max(.6,r*s))
    g=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); red=cv2.resize(cv2.GaussianBlur(small,(0,0),max(.6,5*s)),(w,h),interpolation=cv2.INTER_CUBIC); a=a+bloom*g*np.array((1,.93,.86),np.float32)+hal*red*np.array((1.0,.26,.06),np.float32)
    if ca:
        for c,k in((0,1+ca),(2,1-ca)): M=np.float32([[k,0,(1-k)*w/2],[0,k,(1-k)*h/2]]); a[...,c]=cv2.warpAffine(a[...,c],M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if vig:
        y,x=np.mgrid[0:h,0:w].astype(np.float32); r2=((x-w/2)**2+(y-h/2)**2)/(w*w/4+h*h/4); a=a*(1-vig*r2)[...,None]
    y=curve(a,co=co,wp=wp)*gain; l=(y@np.array((.2126,.7152,.0722),np.float32))[...,None]; y=l+(y-l)*sat; t=np.clip(l,0,1); y=y*(np.array(split[0],np.float32)*(1-t)+np.array(split[1],np.float32)*t); y=black*np.array((.9,1.,1.25),np.float32)*(1-t)**2+y*(1-black)
    y=np.clip(y,0,1); return np.where(y<=.0031308,12.92*y,1.055*np.power(np.maximum(y,1e-6),1/2.4)-.055)
def grain(d,amt=.012,seed=1,size=1.1):
    r=np.random.default_rng(seed); h,w=d.shape[:2]; n=cv2.GaussianBlur(r.normal(0,1,(h,w,3)).astype(np.float32),(0,0),size*.6); n/=n.std(); m=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),size*.6); m/=m.std(); n=n*.45+m[...,None]*.89; l=d.mean(2,keepdims=True); return np.clip(d+n*amt*(.35+1.5*np.sqrt(np.clip(l*(1-l),0,1))),0,1)
def save(p,d,q=95): cv2.imwrite(p,(np.clip(d,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q])
if __name__=='__main__':
    a=rexr(sys.argv[1]); kw=dict(x.split('=') for x in sys.argv[3:]); kw={k:(tuple(float(q) for q in v.split(',')) if ',' in v else float(v)) for k,v in kw.items()}; gr=kw.pop('grain',.018); d=grade(a,**kw); d=grain(d,gr,size=max(.8,a.shape[1]/1920)) if gr else d; save(sys.argv[2],d)
