# the metal sentence has to be read at a glance: letters that mirror only darkness get the light of a soft lamp on their upper face, each one as much as it lacks
import os,numpy as np,cv2,post
N=23; DN=[51,53,54,55,55,59,61,63,63,64,67,70,72,70,74,78,77,80,82,83,85,85,88]; K={}
def ids(m):
    r=m[...,0]; core=r>.93; a=np.rint(m[...,1]/np.maximum(r,1e-3)*6-1).astype(int); b=np.rint(m[...,2]/np.maximum(r,1e-3)*6-1).astype(int); i=np.where(core,b*5+a,-1); return r,np.where((i>=0)&(i<N),i,-1)
def level(x,m):
    """how bright every letter is"""
    r,i=ids(m); y=cv2.resize(x,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA)@np.array([.25,.65,.10],'f4'); return {k:(float(np.mean(y[i==k])),int((i==k).sum())) for k in range(N) if (i==k).sum()>25}
def lift(x,f,want=.085,d='/tmp/lm/'):
    p=f'{d}m{f:04d}.exr'
    if not os.path.exists(p): return x
    m=post.load(p); r,i=ids(m); h,w=x.shape[:2]; k0=np.ones((3,3),np.uint8)
    # the soft edge of a letter belongs to the nearest one
    own=i.astype('i2')+1
    for _ in range(7): g=cv2.dilate(own.astype('f4'),k0); own=np.where(own>0,own,g.astype('i2'))
    lum=x@np.array([.25,.65,.10],'f4'); L=level(x,m); add=np.zeros(m.shape[:2],'f4'); base=np.full(m.shape[:2],1.,'f4')
    for k,(v,_) in L.items():
        t=np.clip((f-DN[k]+3)/7,0,1); t=t*t*(3-2*t); a=max(0.,want-v)*t
        if a>0: q=own==k+1; add[q]=a; base[q]=v
    if add.max()<=0: return x
    M=cv2.resize(cv2.GaussianBlur(r,(0,0),.75),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1); A=cv2.resize(add,(w,h),interpolation=cv2.INTER_NEAREST); A=cv2.GaussianBlur(A,(0,0),1.); V=cv2.resize(base,(w,h),interpolation=cv2.INTER_NEAREST)
    tex=np.clip(np.sqrt(np.maximum(lum,1e-4)/np.maximum(V,1e-4)),.55,1.5)      # scratches and brushing stay in it
    return x+(A*M*tex)[...,None]*np.array([.985,1.,1.02],'f4')
