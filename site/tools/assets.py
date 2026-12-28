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
def closest(P,T):            # closest points on triangles T (k,3,3) to one point: barycentrics and squared distance
    a,b,c=T[:,0],T[:,1],T[:,2]; ab,ac,ap=b-a,c-a,P-a; d1=(ab*ap).sum(1); d2=(ac*ap).sum(1); bp=P-b; d3=(ab*bp).sum(1); d4=(ac*bp).sum(1); cp=P-c; d5=(ab*cp).sum(1); d6=(ac*cp).sum(1); va=d3*d6-d5*d4; vb=d5*d2-d1*d6; vc=d1*d4-d3*d2; e=1e-20; den=va+vb+vc; den=np.where(np.abs(den)<e,e,den)
    w=np.stack([va/den,vb/den,vc/den],1); ins=(w>=0).all(1)
    def seg(p0,p1,i,j): d=p1-p0; t=np.clip(((P-p0)*d).sum(1)/np.maximum((d*d).sum(1),e),0,1); W=np.zeros((len(T),3)); W[:,i]=1-t; W[:,j]=t; return W,((p0+d*t[:,None]-P)**2).sum(1)
    S=[seg(a,b,0,1),seg(b,c,1,2),seg(c,a,2,0)]; k=np.argmin(np.stack([q[1] for q in S]),0); W=np.stack([q[0] for q in S])[k,np.arange(len(T))]; W[ins]=w[ins]; q=(T*W[:,:,None]).sum(1); return W,((q-P)**2).sum(1)
def bevels(name,z,res=1536):
    """a bevel is thinner than a texel of light: it takes the light of the large face it runs along"""
    tag=f'{CACHE}{name}_bev4_{int(os.path.getmtime(O+name+"_geo.npz"))}.npy'
    if os.path.exists(tag): return np.load(tag)
    P=z['p'].reshape(-1,3,3).astype(np.float64); U0=z['uv'].reshape(-1,3,2).astype(np.float64); U=U0.copy(); f=find(name,'S'); LS=np.load(f,mmap_mode='r'); LS=np.asarray(LS[::max(1,LS.shape[0]//512),::max(1,LS.shape[0]//512)]).astype(np.float32).sum((2,3)); LR=LS.shape[0]; ob=z['o'].reshape(-1,3)[:,0]; cr=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); A=np.linalg.norm(cr,axis=1)/2; Nn=cr/np.maximum(A*2,1e-12)[:,None]; lg=np.stack([np.linalg.norm(P[:,i]-P[:,(i+1)%3],axis=1) for i in range(3)],1).max(1); thin=(2*A/np.maximum(lg,1e-9)<.024)&(ob!=9999); K=np.round(P*2000).astype(np.int64); nfix=0
    for o in np.unique(ob[thin]):
        I=np.nonzero(ob==o)[0]; big=I[~thin[I]&(A[I]>1e-5)]
        if not len(big): continue
        at={}
        for i in big:
            for k in K[i]: at.setdefault(tuple(k),[]).append(i)
        pl={}; key=lambda i:(tuple(np.round(Nn[i]*50).astype(int)),int(round(float(Nn[i]@P[i,0])*200)))
        for i in big: pl.setdefault(key(i),[]).append(i)
        # a sliver in the plane of a wall is part of the wall, not a bevel
        ar={k:A[v].sum() for k,v in pl.items()}; th=np.array([i for i in I[thin[I]] if key(i) not in pl],int); ed={}
        for i in th:
            for j in range(3): ed.setdefault(tuple(sorted((tuple(K[i,j]),tuple(K[i,(j+1)%3])))),[]).append(i)
        par={i:i for i in th}
        def root(i):
            while par[i]!=i: i=par[i]
            return i
        for v in ed.values():
            for a in v:
                for b in v:
                    if a<b and Nn[a]@Nn[b]>.999: par[root(a)]=root(b)
        G={}
        for i in th: G.setdefault(root(i),[]).append(i)
        for g in G.values():
            c={}
            for i in g:
                for k in K[i]:
                    for q in at.get(tuple(k),()):
                        if Nn[q]@Nn[i]>.2:
                            u=U[q].mean(0)*LR; j=int(np.argmin(np.abs(K[q]-k).sum(1))); w=(U[q][j]*.8+U[q].mean(0)*.2)*LR; v=max(float(LS[int(np.clip(w[1],0,LR-1)),int(np.clip(w[0],0,LR-1))]),0); c.setdefault(key(q),[]).append(v)
            c={k:float(np.mean(v))+1e-6*ar[k] for k,v in c.items()}
            if not c: continue
            qq=np.array(pl[max(c,key=c.get)]); uq=np.round(U0[qq]*65536).astype(np.int64); lab=np.arange(len(qq)); seen={}
            for a_ in range(len(qq)):              # one face can lie in several pieces of the light map: a bevel must not span two of them
                for b_ in uq[a_]:
                    k=tuple(b_)
                    if k in seen:
                        x_,y_=lab[seen[k]],lab[a_]
                        if x_!=y_: lab[lab==y_]=x_
                    else: seen[k]=a_
            for i in g:
                W,d=closest(P[i].mean(0),P[qq]); q=qq[lab==lab[int(np.argmin(d))]]; T=P[q]
                for j in range(3):
                    W,d=closest(P[i,j],T); m=int(np.argmin(d)); uv=(U0[q[m]]*W[m][:,None]).sum(0); ce=U0[q[m]].mean(0); v=ce-uv; l=np.linalg.norm(v)*res; U[i,j]=uv+v*min(1.,1.3/max(l,1e-6)); nfix+=1
    U=U.reshape(z['uv'].shape).astype(z['uv'].dtype); np.save(tag,U); print('  bevels',name,int(thin.sum()),'thin',nfix//3,'moved'); return U
# scraps of wall under the floor level that show as black hairs at a doorstep
DROP={'z4':lambda o,P:(o==3)&(P[:,:,1].max(1)<-4.2995)}
# ends of a wall that run on into the next room: (object, axis, plane, side to keep)
CLIP={'z2':[(3,0,-3.0,-1)],'z5':[(5,0,-51.1,1)]}
def clipped(name,z):
    """cuts the listed walls at the plane of the next room, with everything a corner carries"""
    if name not in CLIP: return z
    z={k:v for k,v in z.items()}; n=len(z['p']); keys=[k for k in z if getattr(z[k],'ndim',0)>=1 and len(z[k])==n]; T={k:z[k].reshape(-1,3,*z[k].shape[1:]) for k in keys}; ob=T['o'][:,0].astype(int); drop=np.zeros(len(ob),bool); new={k:[] for k in keys}; cnt=0
    for (o,ax,v,g) in CLIP[name]:
        for i in np.nonzero(ob==o)[0]:
            d=(T['p'][i][:,ax].astype(np.float64)-v)*g
            if (d>=-1e-5).all(): continue
            drop[i]=True; cnt+=1; q=[]
            for j in range(3):
                k=(j+1)%3
                if d[j]>=0: q.append((j,j,0.))
                if d[j]*d[k]<0: q.append((j,k,d[j]/(d[j]-d[k])))
            for t in range(1,len(q)-1):
                for (a,b,f) in (q[0],q[t],q[t+1]):
                    for k_ in keys: A,B=T[k_][i][a],T[k_][i][b]; new[k_].append(A if f==0 or A.dtype.kind!='f' else (A+(B-A)*f).astype(A.dtype))
    for k in keys: z[k]=np.concatenate([T[k][~drop].reshape(-1,*z[k].shape[1:]),np.array(new[k],z[k].dtype).reshape(-1,*z[k].shape[1:])])
    print('  clipped',name,cnt,'triangles'); return z
def geo(name,nc=()):
    z=dict(np.load(O+name+'_geo.npz',allow_pickle=True)); z['uv']=bevels(name,z) if name[0]!='m' else z['uv']; z=clipped(name,z); names=[str(x) for x in z['names']]; ids=np.array([MATID[x] for x in names],np.uint8)[z['m']]; ob=z['o'].astype(np.int64); keep=(ob.reshape(-1,3)[:,0]!=9999)&~DROP.get(name,lambda o,P:np.zeros(len(o),bool))(ob.reshape(-1,3)[:,0],z['p'].reshape(-1,3,3)); tri=np.nonzero(keep)[0]; no=np.isin(ob.reshape(-1,3)[:,0],list(nc)); tri=np.concatenate([tri[~no[tri]],tri[no[tri]]]); cn=int((~no[tri]).sum())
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
ROOMS={'a2':((-9.5,-7.6,-10.2),(9.5,-.45,0)),'z1':((-3.0,-6.4,-99),(9.2,99,-10.6)),'z2':((-15.0,-4.3,-15.1),(-3.35,-.9,-10.66)),'z3':((-33,-7.6,-37),(-10,.4,-15.5)),'z4':((-50.6,-4.3,-41.6),(-9.4,-.3,-37.4)),'z5':((-50.6,-4.3,-37),(-46.2,-.8,-25.6)),'z6':((-61.6,-4.3,-29.3),(-51.1,-.95,-22))}
def beyond(name,res):
    z=np.load(O+name+'_geo.npz',allow_pickle=True); P=z['p'].reshape(-1,3,3).astype(np.float64); U=z['uv'].reshape(-1,3,2).astype(np.float64)*res; n=z['n'].reshape(-1,3,3).mean(1); ob=z['o'].reshape(-1,3)[:,0]; lo,hi=[np.array(v,float) for v in ROOMS[name]]; bad=np.zeros((res,res),np.uint8); good=np.zeros((res,res),np.uint8); k=0
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        for sg,pl in ((1,lo[a]),(-1,hi[a])):
            I=np.nonzero((ob!=9999)&(n[:,a]*sg>.99)&(np.abs(P[:,:,a]-pl).max(1)<.004))[0]
            ins=[o for o in np.unique(ob[I]) if ((P[I][ob[I]==o][:,:,b].min(1)<hi[b]-.05)&(P[I][ob[I]==o][:,:,b].max(1)>lo[b]+.05)&(P[I][ob[I]==o][:,:,c].min(1)<hi[c]-.05)&(P[I][ob[I]==o][:,:,c].max(1)>lo[c]+.05)).any()]; I=I[np.isin(ob[I],ins)]          # a doorstep lies wholly outside the room and is seen: leave it
            for i in I:
                cr=np.linalg.norm(np.cross(P[i,1]-P[i,0],P[i,2]-P[i,0])); e1,e2=U[i,1]-U[i,0],U[i,2]-U[i,0]; au=abs(e1[0]*e2[1]-e1[1]*e2[0])
                if au<1e-6: continue
                s=np.sqrt(cr/au)*1.4; q=[(P[i,j,b],P[i,j,c],*U[i,j]) for j in range(3)]
                if min(v[0] for v in q)>=lo[b]-1e-3 and max(v[0] for v in q)<=hi[b]+1e-3 and min(v[1] for v in q)>=lo[c]-1e-3 and max(v[1] for v in q)<=hi[c]+1e-3: cv2.fillConvexPoly(good,np.round((U[i]-.5)*16).astype(np.int32),255,cv2.LINE_8,4); continue
                cv2.fillConvexPoly(bad,np.round((U[i]-.5)*16).astype(np.int32),255,cv2.LINE_8,4); k+=1
                for ax,v,g in ((0,lo[b]+s,1),(0,hi[b]-s,-1),(1,lo[c]+s,1),(1,hi[c]-s,-1)):
                    r=[]
                    for j in range(len(q)):
                        A,B=q[j],q[(j+1)%len(q)]; da,db=(A[ax]-v)*g,(B[ax]-v)*g
                        if da>=0: r.append(A)
                        if da*db<0: t=da/(da-db); r.append(tuple(x+(y-x)*t for x,y in zip(A,B)))
                    q=r
                    if len(q)<3: break
                if len(q)>=3: cv2.fillConvexPoly(good,np.round((np.array([v[2:] for v in q])-.5)*16).astype(np.int32),255,cv2.LINE_8,4)
    m=(bad>0)&(good==0); print('  beyond',name,k,'faces cut',int(m.sum()),'texels'); return m
def find(name,tag):
    for d in (O,O+'lo/'):
        p=d+f'{name}_{tag}.npy'
        if os.path.exists(p) and not (d==O and '--lo' in sys.argv): return p
def light(name,rows=0,probe=None,q=88,cres=256,maxres=2048):
    """reads S, B0.. , cleans them, writes one webp per set (three directions in RGB) and a strip of colours"""
    fs=[(t,find(name,t)) for t in ('S','B0','B1','B2')]; fs=[(t,p) for t,p in fs if p]; D=[p.rsplit('/',1)[0] for _,p in fs]
    if len(set(D))>1: fs=[(t,p) for t,p in fs if p.rsplit('/',1)[0]==D[0]]
    full=O+name+'_S.npy' if os.path.exists(O+name+'_S.npy') else None; tag=f'{CACHE}{name}_'+str(int(sum(os.path.getmtime(p) for _,p in fs)))+f'_{q}_{maxres}'+('_i' if name in ROOMS else '_h' if probe is not None else '')+'.pkl'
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
        if probe is not None:
            co=core(name,res); co[:r0]=False; cov&=co
            if name in ROOMS: cov&=~beyond(name,res)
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
