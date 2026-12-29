# the first still gets the same print as the film on the page (see look() in src/glsl.js and printed() in src/main.js), so nothing jumps when the film takes over
import cv2,numpy as np,sys,os
W=np.array([.27,.67,.06],np.float32)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def look(y,b,w,sat,lw,am,X,Y):
    x=np.maximum((y-b)/(w-b),0); l=(x@W)[...,None]; x=np.maximum(l+(x-l)*sat,0); l=np.clip((x@W)[...,None],0,1); x=x*(.7+.3*l*(3-2*l)); l=np.clip((x@W)[...,None],0,1)
    s=x.max(2,keepdims=True); s=1-sm(.28,.62,(s-x.min(2,keepdims=True))/np.maximum(s,.04)); hi=np.array([1.05,.99,.87],np.float32); x=np.maximum(x*(1+(hi-1)*lw*sm(.22,.95,l)*(.15+.85*s))+np.array([-.016,.008,.022],np.float32)*(1-l)**3,0)
    r=((X-.5)**2*3.4+(Y-.5)**2*2.2)[...,None]; x=x*(1-.2*np.clip(r,0,1)); return np.clip(y+(x-y)*am,0,1)
def bake(src,dst):
    a=cv2.imread(src)[...,::-1].astype(np.float32)/255; h,w=a.shape[:2]; as_=w/h; ar=1512/769; hx=min(1,ar/as_)*.965; hy=hx/ar; cy=(1/as_-hy)*.15
    Yp,Xp=np.mgrid[0:h,0:w].astype(np.float32); X=((Xp+.5)/w*2-1)/hx*.5+.5; Y=.5-(((.5-(Yp+.5)/h)*2/as_)-cy)/hy*.5
    o=look(a,.05,.96,1.18,.55,.9,X,Y); cv2.imwrite(dst,(o[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84]); print('still',os.path.getsize(dst)//1000,'KB')
if __name__=='__main__': bake(*sys.argv[1:3])
