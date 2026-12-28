# foam letters: glyph -> thick block with moulded edges. mm. x along the word, y depth, z up from the floor
import numpy as np, json, sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
from fontTools.pens.recordingPen import DecomposingRecordingPen
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
import fast_simplification as fs
from sole import smax, sd_poly, to_mesh
from scipy.spatial import cKDTree
F='/home/claude/umbra/web/node_modules/@fontsource-variable/mona-sans/files/mona-sans-latin-standard-normal.woff2'
_c={}
def font(w,wd):
    if (w,wd) not in _c: f=TTFont(F); f.flavor=None; g=instantiateVariableFont(f,dict(wght=w,wdth=wd)); removeOverlaps(g,[g.getBestCmap()[ord(c)] for c in 'UMBRASTOP01268745,%.gm']); _c[(w,wd)]=g
    return _c[(w,wd)]
def contours(f,ch,n=14):
    gs=f.getGlyphSet(); g=f.getBestCmap()[ord(ch)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); out=[];cur=[]
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': q=cur[-1]; k=max(2,int(np.hypot(a[0][0]-q[0],a[0][1]-q[1])/18)); cur+=[(q[0]+(a[0][0]-q[0])*t,q[1]+(a[0][1]-q[1])*t) for t in np.linspace(0,1,k+1)[1:]]
        elif op=='qCurveTo':
            pts=list(a); st=cur[-1]
            for i in range(len(pts)-1):
                c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
                for t in np.linspace(0,1,n+1)[1:]: cur.append(((1-t)**2*st[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*st[1]+2*t*(1-t)*c[1]+t*t*e[1]))
                st=e
        elif op=='curveTo':
            st=cur[-1]; c1,c2,e=a
            for t in np.linspace(0,1,n+1)[1:]: cur.append(tuple((1-t)**3*st[k]+3*t*(1-t)**2*c1[k]+3*t*t*(1-t)*c2[k]+t**3*e[k] for k in(0,1)))
        elif op in('closePath','endPath'):
            if len(cur)>2:
                q=cur[-1];a0=cur[0]; k=max(1,int(np.hypot(a0[0]-q[0],a0[1]-q[1])/18)); cur+=[(q[0]+(a0[0]-q[0])*t,q[1]+(a0[1]-q[1])*t) for t in np.linspace(0,1,k+1)[1:-1]]; out.append(np.array(cur))
            cur=[]
    return out,gs[g].width
def word(txt,w,wd,cap,track=0.,gap=0):
    f=font(w,wd); ch=f['OS/2'].sCapHeight; s=cap/ch; x=0; L=[]
    for c in txt:
        if c==' ': x+=gap/s; continue
        cs,ad=contours(f,c); allx=np.concatenate([k[:,0] for k in cs]); L.append((c,[k*s for k in cs],x*s,allx.min()*s,allx.max()*s)); x+=ad+track*f['head'].unitsPerEm
    a=L[0][2]+L[0][3]; b=L[-1][2]+L[-1][4]; return L,a,b,s
def glyph_sdf(cs,X,Z):
    from matplotlib.path import Path
    P=np.concatenate(cs); dmin=np.full(X.shape,1e9); ins=np.zeros(X.shape,int)
    for k in cs: d=sd_poly(k,X,Z); dmin=np.minimum(dmin,np.abs(d)); ar=.5*np.sum(k[:,0]*np.roll(k[:,1],-1)-k[:,1]*np.roll(k[:,0],-1)); ins+=np.where(d<0,1 if ar>0 else -1,0)
    return np.where(ins!=0,-dmin,dmin)
def block(cs,cap,depth=108.,r=3.8,h=1.3,target=24000):
    P=np.concatenate(cs); x=np.arange(P[:,0].min()-4,P[:,0].max()+4+h,h); z=np.arange(-4,cap+6,h); y=np.arange(-depth/2-4,depth/2+4+h,h); X,Z=np.meshgrid(x,z,indexing='ij'); D=glyph_sdf(cs,X,Z)
    d=smax(D[:,None,:],(np.abs(y)-depth/2)[None,:,None],r*1.9).astype(np.float32)
    v,f=to_mesh(d,(x[0],y[0],z[0]),(h,h,h)); g=np.gradient(d,h)
    def samp(A,p): return map_coordinates(A,[(p[:,0]-x[0])/h,(p[:,1]-y[0])/h,(p[:,2]-z[0])/h],order=1,mode='nearest')
    def nrm(p): n=np.stack([samp(k,p) for k in g],-1); return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
    n=nrm(v); k=2*np.pi/15.; bump=.55*np.sin(v[:,0]*k)*np.sin(v[:,1]*k+1)*np.sin(v[:,2]*k+2)+.25*np.sin(v[:,0]*k*.5+v[:,2]*k*.6); s,q=fs.simplify((v+n*bump[:,None]).astype(np.float32),f,target_count=target,agg=8)
    for _ in range(6): N=nrm(s); s=s-N*samp(d,s)[:,None]*.9
    vol=np.einsum('ij,ij->i',s[q[:,0]],np.cross(s[q[:,1]],s[q[:,2]])).sum(); q=q if vol>0 else q[:,::-1]; return s,q,nrm(s)
if __name__=='__main__':
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    CAP=106.; W1=606.; f=font(900,125)
    L1,a,b,_=word('UMBRA',900,125,CAP); k=W1/(b-a); print('UMBRA natural width',b-a,'-> cap',CAP*k); CAP*=k; L1,a,b,s1=word('UMBRA',900,125,CAP)
    lo,hi=75.,125.
    for _ in range(12): m=.5*(lo+hi); L2,a2,b2,_=word('STRATA 01',900,m,CAP,gap=26); lo,hi=(m,hi) if b2-a2<W1 else (lo,m)
    print('STRATA 01 wdth',m,'width',b2-a2,'cap',CAP)
    OUT='/home/claude/umbra/out/raw_l/'; os.makedirs(OUT,exist_ok=True); [os.remove(OUT+x) for x in os.listdir(OUT)]
    meta={'__lo':[-10,-70,-10],'__sc':200}; place=[]; done={}
    rng=np.random.default_rng(1); nd=160; i=np.arange(nd)+.5; r=np.sqrt(i/nd); th=np.pi*(1+5**.5)*i; DIR=np.stack([r*np.cos(th),r*np.sin(th),np.sqrt(1-r*r)],-1)
    P=[]
    for wi,(L,aa,bb) in enumerate(((L1,a,b),(L2,a2,b2))):
        for c,cs,x0,mn,mx in L:
            key=c+str(wi)
            if key not in done: v,q,n=block([k-np.array([mn,0]) for k in cs],CAP); done[key]=(v,q,n); print(key,len(v),len(q))
            P.append((key,wi,x0+mn-(aa+bb)/2,mx-mn)); place.append(dict(k=key,w=wi,x=round(float(x0+mn-(aa+bb)/2),3),wd=round(float(mx-mn),3)))
    # occlusion inside the word, with the floor
    for key,(v,q,n) in done.items():
        wi=int(key[-1]); me=next(p for p in P if p[0]==key); sc=rs.EmbreeScene()
        for k2,w2,x2,_ in P:
            if w2==wi and abs(x2-me[2])<330: vv,qq,_=done[k2]; TriangleMesh(sc,(vv+np.array([x2-me[2],0,0]))[qq].astype(np.float32))
        fl=np.array([[[-900,-900,0],[900,-900,0],[900,900,0]],[[-900,-900,0],[900,900,0],[-900,900,0]]],np.float32); TriangleMesh(sc,fl)
        t=np.cross(np.where(np.abs(n[:,2:3])<.9,[[0,0,1.]],[[1.,0,0]]),n); t/=np.linalg.norm(t,axis=1,keepdims=True); bt=np.cross(n,t); o=(v+n*.4).astype(np.float32); o[:,2]=np.maximum(o[:,2],.3); acc=np.zeros(len(v)); rt=rng.uniform(0,6.283,len(v)); cr,sr=np.cos(rt),np.sin(rt)
        for d in DIR: h=sc.run(o,(t*(d[0]*cr-d[1]*sr)[:,None]+bt*(d[0]*sr+d[1]*cr)[:,None]+n*d[2]).astype(np.float32),query='DISTANCE'); acc+=1-np.clip(1-np.minimum(h,1e3)/110.,0,1)**1.5
        ao=acc/nd; A=(np.clip(np.stack([ao,ao,np.full(len(v),.75),np.zeros(len(v))],-1),0,1)*255+.5).astype(np.uint8); nm='g'+key
        v.astype(np.float32).tofile(OUT+nm+'.v'); n.astype(np.float32).tofile(OUT+nm+'.n'); q.astype(np.uint32).tofile(OUT+nm+'.f'); A.tofile(OUT+nm+'.a'); meta[nm]=dict(nv=len(v),nf=len(q),uv=False,uv2=False)
    json.dump(meta,open(OUT+'meta.json','w')); json.dump(dict(cap=CAP,place=place),open('/home/claude/umbra/web/src/letters.json','w'))
