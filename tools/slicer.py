"""organs -> paper levels: every level is one flat sheet (or cover board) with outlines and holes"""
import numpy as np, sys, zlib, struct, json, os
from skimage.measure import find_contours, approximate_polygon
from scipy.ndimage import label
PAGES=52; TP=.05; TB=.24       # cm
def levels():
    """bottom to top: (y0, thickness, kind, book) kind 0 page 1 board; book 0 is the lowest"""
    y=0; L=[]
    for b in range(5):
        for i in range(PAGES+2):
            bd=i in(0,PAGES+1); t=TB if bd else TP; L.append((y,t,int(bd),b)); y+=t
    return L,y
def area(P): x,y=P[:,0],P[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def cut(org,scale,y0,rot=0,off=(0,0),h=.032,R=8.6,tol=.0042,over=.075,minA=.012,name='',boards=True):
    """org.slices in organ space -> polygons per level in stack space (cm). y0: organ height that sits on level 0"""
    L,H=levels(); ys=[(l[0]+l[1]/2)/scale+y0 for l in L]; hh=h/scale
    F,xs,zs=org.slices(np.array(ys),-R,R,-R,R,hh); out=[]; F*=scale
    c,s=np.cos(rot),np.sin(rot)
    for (y,t,bd,b),f in zip(L,F):
        iso=over if bd else 0.
        if bd and not boards: out.append(([],[])); continue
        polys=[]
        for C in find_contours(f,iso):
            if len(C)<8 or np.linalg.norm(C[0]-C[-1])>1.5: continue
            P=np.stack([xs[0]+C[:-1,1]*hh,zs[0]+C[:-1,0]*hh],1)*scale
            # light smoothing against grid stepping
            P=(np.roll(P,1,0)+2*P+np.roll(P,-1,0))/4
            a=area(P)
            if abs(a)<(.5 if bd and a*0==0 else minA): continue
            i=int(np.argmax(np.abs(P-P.mean(0)).sum(1))); P=np.roll(P,-i,0); Q=approximate_polygon(np.vstack([P,P[:1]]),tol)[:-1]
            if len(Q)<4: continue
            Q=np.stack([Q[:,0]*c+Q[:,1]*s+off[0],-Q[:,0]*s+Q[:,1]*c+off[1]],1); polys.append((a,Q))
        # find_contours keeps low values on one side: outer rings have one sign, holes the other
        if polys:
            big=max(polys,key=lambda q:abs(q[0]))[0]; sg=np.sign(big); outs=[q for q in polys if np.sign(q[0])==sg]; hol=[q for q in polys if np.sign(q[0])!=sg]
        else: outs=hol=[]
        out.append(([q[1] if sg>0 else q[1][::-1] for q in outs] if outs else [],[q[1][::-1] if sg>0 else q[1] for q in hol] if hol else []))
    n=sum(len(q) for o,hh_ in out for q in o+hh_); print(name,'levels',sum(1 for o in out if o[0]),'verts',n,'rings',sum(len(o)+len(h_) for o,h_ in out)); return out
def pack(out):
    """int16 (1/500 cm) delta-coded rings; per level: nOuter,nHole,ring lengths"""
    head=[];xy=[]
    for o,h in out:
        head+= [len(o),len(h)]+[len(q) for q in o+h]
        for q in o+h:
            I=np.round(q*500).astype(np.int32); d=np.vstack([I[:1],np.diff(I,axis=0)]); xy.append(d)
    xy=np.vstack(xy).astype(np.int16); head=np.array(head,np.uint16)
    # split planes: all x, then all y, low bytes then high bytes: deflates better
    b=xy.T.ravel(); raw=struct.pack('<II',len(head),len(xy))+head.tobytes()+ (b&255).astype(np.uint8).tobytes()+((b>>8)&255).astype(np.uint8).tobytes()
    z=zlib.compressobj(9,zlib.DEFLATED,-15); return z.compress(raw)+z.flush()
def build(which):
    from heart import heart; from lungs import lungs,kidneys; from brain import Brain,Gut
    L,H=levels(); out='/home/claude/vera/data'
    conf={'heart':(lambda:heart(True),.932,-7.02,np.radians(-8),.0042),
          'lungs':(lambda:lungs(),.92,-7.15,0,.0048),
          'brain':(lambda:Brain(),1.05,-7.6,0,.0085),
          'kidneys':(lambda:kidneys(),1.05,-6.75,0,.0048),
          'gut':(lambda:Gut(),1.03,-7.62,0,.0052)}
    for n in which:
        f,s,y0,r,tol=conf[n]; org=f(); P=cut(org,s,y0,r,(0,0),tol=tol,name=n,h=.04 if n=='brain' else .034); Q=cut(org.inner,s,y0,r,(0,0),tol=.011,minA=.03,name=n+' print',h=.05,boards=False)
        a,b=pack(P),pack(Q); open(f'{out}/{n}.bin','wb').write(struct.pack('<I',len(a))+a+b); print(n,'bytes',len(a),len(b)); np.save(f'{out}/{n}.npy',np.array([P,Q],dtype=object),allow_pickle=True)
if __name__=='__main__': 
    L,H=levels(); print('levels',len(L),'height',H); build(sys.argv[1:] or ['heart','lungs','brain','kidneys','gut'])
