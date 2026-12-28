# two halves of a paper block that close around the heart: everything a half would hit while sliding in is cut away
import numpy as np, struct
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours, approximate_polygon
from slicer import pack, area, levels
P=np.load('/home/claude/vera/data/heart.npy',allow_pickle=True)[0]; h=.03; X=7.3; Z0,Z1=-5.7,5.5; pad=6; W=int(2*X/h); H=int((Z1-Z0)/h); L,_=levels(); c=int(.10/h)
def solid(o,hs):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    for r in o: d.polygon([((p[0]+X)/h,(p[1]-Z0)/h) for p in r],fill=255)
    return np.asarray(im)>0
M=[solid(o,hs) for o,hs in P]
def half(sg):
    out=[]
    for i,(l,m) in enumerate(zip(L,M)):
        # sheets of one half also must clear neighbours pushed by the hand-cut jitter
        a=m.copy()
        for k in (-1,1):
            if 0<=i+k<len(M): a|=M[i+k]
        q=a if sg<0 else a[:,::-1]; g=np.zeros((H+2*pad,W+2*pad),np.float32)
        first=np.where(q.any(1),q.argmax(1),10**6); first=np.minimum.reduce([np.roll(first,k) for k in range(-c,c+1)])-c; lim=np.minimum(first,W//2)
        g[pad:pad+H,pad:pad+W]=(np.arange(W)[None,:]<lim[:,None]); 
        if sg>0: g=g[:,::-1]
        g=gaussian_filter(g,1.6); rings=[]
        for C in find_contours(g,.5):
            if len(C)<12: continue
            Q=np.stack([(C[:-1,1]-pad+.5)*h-X,(C[:-1,0]-pad+.5)*h+Z0],1); ar=area(Q)
            if abs(ar)<.25: continue
            j=int(np.argmax(np.abs(Q-Q.mean(0)).sum(1))); Q=np.roll(Q,-j,0); Q=approximate_polygon(np.vstack([Q,Q[:1]]),.006)[:-1]; rings.append((area(Q),Q))
        rings=[q if a>0 else q[::-1] for a,q in rings]; out.append((rings,[]))
    return out
for n,sg in (('safeL',-1),('safeR',1)):
    o=half(sg); z=pack(o); open(f'/home/claude/vera/data/{n}.bin','wb').write(struct.pack('<I',len(z))+z); print(n,len(z),sum(len(r) for a,_ in o for r in a))
