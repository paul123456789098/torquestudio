# packs geometry, light, letters, textures into one binary with an index
import sys,os,json,io,zlib,pickle; sys.path.insert(0,'/home/claude/og/src'); sys.path.insert(0,'/home/claude/og/bl'); sys.path.insert(0,'/home/claude/og/site/tools')
import numpy as np, cv2
from PIL import Image
from dn import denoise
O='/home/claude/og/out/'; IDX={}; BLOB=[]; POS=0; CACHE='/home/claude/og/out/cache/'; os.makedirs(CACHE,exist_ok=True)
MAT=['board','panel','floor','cut','steel','ply','zinc','rust','gravel','earth','lime','plaster','paint','panelR','cast','terrazzo','blind','pine','pineX','pineZ','oak','oakX','oakZ','oakY','brass','redpaint','black','rope','white','glass','linen','brick','rubble','larch','tile','green','sand','pool','boardS','ochre','clay','block']
MATID={k:i for i,k in enumerate(MAT)}
def add(name,data,**meta):
    global POS
    pad=(-POS)%4
    if pad: BLOB.append(b'\0'*pad); POS+=pad
    IDX[name]=dict(o=POS,n=len(data),**meta); BLOB.append(data); POS+=len(data)
def webp(a,q=90,ll=False):
    b=io.BytesIO(); Image.fromarray(a).save(b,'WEBP',quality=q,lossless=ll,method=6); return b.getvalue()
def planes(a):        # delta along the list, then low bytes and high bytes apart
    a=np.asarray(a); d=np.diff(a.astype(np.int64),prepend=0); w=a.dtype.itemsize; d=(d%(1<<(8*w))).astype(a.dtype); b=d.view(np.uint8).reshape(-1,w); return b.T.tobytes()
def put(name,P,N,U,mt,ob,F,castn=None,**kw):
    """one vertex buffer; P metres, U 0..1 or None, F index triples; the first castn triangles throw shadows"""
    lo=P.min(0); sz=np.maximum(P.max(0)-lo,1e-3); p=np.round((P-lo)/sz*65535).astype(np.uint16); n=np.round(N*127).astype(np.int8); u=np.zeros((len(P),2),np.uint16) if U is None else np.round(np.clip(U,0,1)*65535).astype(np.uint16)
    key=np.concatenate([p.view(np.uint8).reshape(len(P),-1),n.view(np.uint8).reshape(len(P),-1),u.view(np.uint8).reshape(len(P),-1),mt[:,None].astype(np.uint8),ob[:,None].astype(np.uint8)],1); key=np.ascontiguousarray(key); vw=key.view(np.dtype((np.void,key.shape[1]))).ravel(); _,first,inv=np.unique(vw,return_index=True,return_inverse=True); inv=inv.ravel()[F.ravel()]
    used,fi=np.unique(inv,return_index=True); order=np.empty(len(first),np.int64); r=np.argsort(fi); order[used[r]]=np.arange(len(used)); idx=order[inv]; keep=first[used[r]]; nv=len(keep)
    d=np.diff(idx,prepend=0); zz=np.where(d>=0,2*d,-2*d-1).astype(np.uint32); w=2 if zz.max()<65536 else 4; zz=zz.astype(np.uint16 if w==2 else np.uint32); ib=zz.view(np.uint8).reshape(-1,w).T.tobytes()
    b=b''.join([planes(p[keep,i]) for i in range(3)]+[planes(n[keep,i].view(np.uint8)) for i in range(3)]+([planes(u[keep,i]) for i in range(2)] if U is not None else [])+[planes(mt[keep].astype(np.uint8)),planes(ob[keep].astype(np.uint8))])+ib
    add(name,zlib.compress(b,9),nv=nv,ni=len(idx),iw=w,uv=int(U is not None),lo=[round(float(x),5) for x in lo],sz=[round(float(x),5) for x in sz],cn=len(idx) if castn is None else int(castn)*3,**kw); return IDX[name]['n']
def geo(name,nc=()):
    z=np.load(O+name+'_geo.npz',allow_pickle=True); names=[str(x) for x in z['names']]; ids=np.array([MATID[x] for x in names],np.uint8)[z['m']]; ob=z['o'].astype(np.int64); keep=ob.reshape(-1,3)[:,0]!=9999; tri=np.nonzero(keep)[0]; no=np.isin(ob.reshape(-1,3)[:,0],list(nc)); tri=np.concatenate([tri[~no[tri]],tri[no[tri]]]); cn=int((~no[tri]).sum())
    v=(tri[:,None]*3+np.arange(3)).ravel(); P,N,U,m,oo=z['p'][v],z['n'][v],z['uv'][v],ids[v],ob[v]; k=put('g:'+name,P,N,U,m,(oo%256).astype(np.uint8),np.arange(len(v)).reshape(-1,3),cn); print(' geo',name,IDX['g:'+name]['nv'],'verts',len(tri),'tris',k//1024,'KB')
def soup(name):
    f=O+name+'_soup.npz'
    if not os.path.exists(f): return
    z=np.load(f,allow_pickle=True); ids=np.array([MATID[str(x)] for x in z['names']],np.uint8)[z['m']]; F=z['f']; v=F.ravel(); k=put('p:'+name,z['p'][v],z['n'][v],None,ids.repeat(3),z['g'][v],np.arange(len(v)).reshape(-1,3)); print(' soup',name,IDX['p:'+name]['nv'],'verts',len(F),'tris',k//1024,'KB')
def caster(name):
    f=O+name+'_cast.npz'
    if os.path.exists(f): z=np.load(f,allow_pickle=True); v=z['f'].ravel(); put('k:'+name,z['p'][v],z['n'][v]*0,None,np.zeros(len(v),np.uint8),np.zeros(len(v),np.uint8),np.arange(len(v)).reshape(-1,3))
def dilate(a,mask,it=10):
    a=a.copy(); m=mask.astype(np.float32); k=np.ones((3,3),np.float32)
    for _ in range(it):
        s=cv2.filter2D(m,-1,k,borderType=cv2.BORDER_CONSTANT); v=np.stack([cv2.filter2D(a[...,c]*m,-1,k,borderType=cv2.BORDER_CONSTANT) for c in range(a.shape[2])],2); new=(m==0)&(s>0); a[new]=(v[new]/s[new][:,None]); m[new]=1
    return a
def core(name,res):
    """texels that lie well inside a real face: the outermost ring and the thin bevels catch light from behind the joints"""
    z=np.load(O+name+'_geo.npz',allow_pickle=True); uv=z['uv'].reshape(-1,3,2)*res; n=z['n'].reshape(-1,3,3); ob=z['o'].reshape(-1,3)[:,0]; e1,e2=uv[:,1]-uv[:,0],uv[:,2]-uv[:,0]; ar=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]); lg=np.maximum(np.maximum(np.linalg.norm(e1,axis=1),np.linalg.norm(e2,axis=1)),np.linalg.norm(uv[:,2]-uv[:,1],axis=1)); flat=np.abs(n).max(2).min(1)>.995; ok=(ob!=9999)&(flat|(ar/np.maximum(lg,1e-6)>1.2)); thin=(ob!=9999)&~ok
    m=np.zeros((res,res),np.uint8)
    for t in uv[ok]: cv2.fillConvexPoly(m,np.round((t-.5)*16).astype(np.int32),255,cv2.LINE_8,4)
    c=cv2.erode(m,np.ones((3,3),np.uint8),borderType=cv2.BORDER_CONSTANT,borderValue=0); nl,lb=cv2.connectedComponents(m,connectivity=8); has=np.zeros(nl,bool); has[np.unique(lb[c>0])]=True; lost=~has[lb]&(m>0); return (c>0)|lost
def find(name,tag):
    for d in (O,O+'lo/'):
        p=d+f'{name}_{tag}.npy'
        if os.path.exists(p) and not (d==O and '--lo' in sys.argv): return p
def light(name,rows=0,probe=None,q=88,cres=256,maxres=2048):
    """reads S, B0.. , cleans them, writes one webp per set (three directions in RGB) and a strip of colours"""
    fs=[(t,find(name,t)) for t in ('S','B0','B1','B2')]; fs=[(t,p) for t,p in fs if p]; D=[p.rsplit('/',1)[0] for _,p in fs]
    if len(set(D))>1: fs=[(t,p) for t,p in fs if p.rsplit('/',1)[0]==D[0]]
    full=O+name+'_S.npy' if os.path.exists(O+name+'_S.npy') else None; tag=f'{CACHE}{name}_'+str(int(sum(os.path.getmtime(p) for _,p in fs)))+f'_{q}_{maxres}'+('_h' if probe is not None else '')+'.pkl'
    if os.path.exists(tag): R=pickle.load(open(tag,'rb'))
    else:
        A=[np.load(p).astype(np.float32) for _,p in fs]; res=A[0].shape[0]; k=res/2048; cov=np.any([a.sum((2,3))>0 for a in A],0); R=dict(sets=[],res=res)
        if probe is not None:
            n=probe[6]*probe[7]*probe[8]*6; per=2048//4; Pb=[]
            for a in A:
                if res==2048: B=a[:rows].reshape(rows//4,4,per,4,3,3).mean((1,3)); c=B.reshape(-1,3,3)[:n].mean(1)
                else: s=max(1,int(4*k)); r4=max(1,int(rows*k)); B=a[:r4].reshape(r4//s,s,per,s,3,3).mean((1,3)); c=B.reshape(-1,3,3)[:n].mean(1)
                Pb.append(c)
            R['pb']=np.array(Pb)
        r0=int(math.ceil(rows*k)); cov[:r0]=False
        if probe is not None: co=core(name,res); co[:r0]=False; cov&=co
        for a in A:
            cl=np.stack([denoise(dilate(np.where(cov[...,None],a[:,:,i],0),cov,6)) for i in range(3)],2); lum=np.maximum(cl@np.array([.2126,.7152,.0722],np.float32),0); L=dilate(np.where(cov[...,None],lum,0),cov,14); C=dilate(np.where(cov[...,None],cl.sum(2),0),cov,24); f=cv2.resize(L,(maxres,maxres),interpolation=cv2.INTER_AREA) if maxres<res else L
            M=float(np.percentile(f[f>1e-5],99.9))*1.12; e=np.sqrt(np.clip(f/M,0,1)); c=cv2.resize(np.maximum(C,0),(cres,cres),interpolation=cv2.INTER_AREA); c=c/np.maximum(c@np.array([.2126,.7152,.0722]),1e-5)[...,None]; R['sets'].append(((e*255+.5).astype(np.uint8),(np.clip(c/1.6,0,1)*255+.5).astype(np.uint8),M))
        pickle.dump(R,open(tag,'wb'))
    n=0
    for i,(im,c,M) in enumerate(R['sets']): d=webp(im,q); add(f'l:{name}:{i}',d,w=im.shape[0],M=M); n+=len(d)
    strip=np.concatenate([c for _,c,_ in R['sets']],1); d=webp(strip,88); add(f'c:{name}',d,w=cres,k=len(R['sets'])); n+=len(d)
    if probe is not None:
        pb=R['pb']; x0,x1,y0,y1,z0,z1,nx,ny,nz_=probe; T=np.zeros((nz_*6,ny,nx*4,4),np.float16); T[...,3]=1
        for s in range(4):
            q_=pb[min(s,len(pb)-1)].reshape(nz_,ny,nx,6,3)
            for d_ in range(6): T[d_*nz_:(d_+1)*nz_,:,s*nx:(s+1)*nx,:3]=q_[:,:,:,d_]
        d=zlib.compress(T.tobytes(),9); add('q:'+name,d,box=[float(v) for v in (x0,y0,z0,x1,y1,z1)],n_=[nx,ny,nz_]); n+=len(d)
    print(' light',name,'res',R['res'],'sets',len(R['sets']),[round(s[2],3) for s in R['sets']],n//1024,'KB'); return len(R['sets'])
import math
ATW=4096; ATH=2048; atlas=np.zeros((ATH,ATW),np.uint8); shelf=[]; aty=0
def place(w,h):
    global aty
    for s in shelf:
        if s[1]>=h and s[1]<h*1.35+8 and s[2]+w<=ATW: x=s[2]; s[2]+=w+4; return x,s[0]
    y=aty; shelf.append([y,h,w+4]); aty+=h+4; assert aty<=ATH,('atlas full',aty); return 0,y
def sdf(name,geom,rect,wpx,rng,ss=4):
    from letters import polys
    x0,y0,x1,y1=rect; k=wpx/(x1-x0); hpx=int(round((y1-y0)*k)); K=k*ss; im=np.zeros((hpx*ss,wpx*ss),np.uint8)
    for p in polys(geom):
        cv2.fillPoly(im,[np.round((np.array(p.exterior.coords)-[x0,y0])*K*16).astype(np.int32)],255,cv2.LINE_8,4)
        for r in p.interiors: cv2.fillPoly(im,[np.round((np.array(r.coords)-[x0,y0])*K*16).astype(np.int32)],0,cv2.LINE_8,4)
    di=cv2.distanceTransform(im,cv2.DIST_L2,5); do=cv2.distanceTransform(255-im,cv2.DIST_L2,5); d=(di-do)/K; d=cv2.resize(d,(wpx,hpx),interpolation=cv2.INTER_AREA); e=(np.clip(d/(2*rng)+.5,0,1)*255+.5).astype(np.uint8)
    PEND.append((name,e,[round(float(v),4) for v in rect],rng))
PEND=[]
def flush():
    for name,e,rect,rng in sorted(PEND,key=lambda p:-p[1].shape[0]):
        h,w=e.shape; x,y=place(w,h); atlas[y:y+h,x:x+w]=e; IDX['s:'+name]=dict(rect=rect,at=[(x+.5)/ATW,(y+.5)/ATH,(w-1)/ATW,(h-1)/ATH],rng=rng,px=[x,y,w,h])
def write(path):
    flush()
    h=((aty+63)//64)*64; add('atlas',webp(atlas[:h],100,True),w=ATW,h=h,H=ATH); print(' atlas',ATW,h,IDX['atlas']['n']//1024,'KB')
    j=json.dumps(IDX,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); open(path,'wb').write(len(j).to_bytes(4,'little')+j+b''.join(BLOB)); print('ASSETS',round((POS+len(j))/1e6,2),'MB')
