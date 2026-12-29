# crumbs that are only a few pixels wide read as noise: they are taken out, bigger ones stay
import numpy as np,cv2
def clean(c,al,a0=190.,a1=430.):
    """whatever is only a few pixels wide, or so thin that it is seen as a rash, leaves the picture; drops, nuts, cubes and big soft discs stay"""
    h,w=al.shape; q1=(w/1920. if w>h else w/720.*.75); k=q1**2; sm=lambda q:(lambda q:q*q*(3-2*q))(np.clip(q,0,1)); e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*max(1,int(round(r*q1)))+1,)*2); soft=lambda m,d,b:cv2.GaussianBlur(cv2.dilate(m.astype(np.float32),e(d)),(0,0),b*q1)
    s=cv2.GaussianBlur(al.astype(np.float32),(0,0),1.6*q1); n,lab,st,_=cv2.connectedComponentsWithStats((s>.10).astype(np.uint8),connectivity=8); q=sm((st[:,4]/k-a0)/(a1-a0)); q[0]=0.
    K=q[lab].astype(np.float32); X=((lab>0)&(q[lab]<.5)).astype(np.uint8); g=np.clip(soft(K,13,4.5)*1.25,0,1)*(1-np.clip(soft(X,3.2,1.3)*1.4,0,1)*(1-np.clip(soft(K,1.5,.8)*1.3,0,1)))
    return c*g[...,None],al*g
def lacquer(c,amt=1.):
    """the flakes in the violet lacquer and the grain of the paper are quieter; highlights and edges stay"""
    h,w=c.shape[:2]; r=max(2,int(round((w/1920. if w>h else w/720.*.75)*4))); s=c.sum(-1)+1e-4; hue=(c[...,2]/s-.60)/.12; m=np.clip(hue,0,1)*np.clip(((c[...,2]-c[...,1])/s-.42)/.1,0,1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]*amt
    x=np.log2(np.maximum(c,0)+.004).astype(np.float32); y=np.dstack([cv2.ximgproc.guidedFilter(x[...,i],x[...,i],r,.09) for i in range(3)]); p=np.dstack([cv2.ximgproc.guidedFilter(x[...,i],x[...,i],r,.0035) for i in range(3)]); o=x*(1-m)+y*m; o=o*(1-(1-m)*.75*amt)+p*(1-m)*.75*amt; return np.maximum(np.exp2(o)-.004,0).astype(np.float32)
def dots(c,al,amax=190.,side=17.):
    """dust that flies in front of the chocolate: small light spots on something dark"""
    h,w=al.shape; k=(w/1920. if w>h else w/720.*.75); r=max(5,int(round(13*k))|1); E=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r)); L=(c@np.array([.2126,.7152,.0722],np.float32)).astype(np.float32); op=cv2.GaussianBlur(cv2.morphologyEx(L,cv2.MORPH_OPEN,E),(0,0),2.0*k)
    m=((L-op>.006+.30*op)&(op<.17)&(al>.35)).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); A=st[:,4]/k**2; S=np.maximum(st[:,2],st[:,3])/k; ok=(A<amax)&(S<side); ok[0]=False; g=ok[lab].astype(np.uint8); g=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.1)[...,None]
    o=np.dstack([cv2.GaussianBlur(cv2.morphologyEx(c[...,i],cv2.MORPH_OPEN,E),(0,0),1.6*k) for i in range(3)]); return c*(1-g)+np.minimum(o*1.06,c)*g
