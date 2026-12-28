# final geometry: build fine, simplify, carry normals over, measure occlusion and thickness, write raw buffers for the packer
import numpy as np, json, time, sys, os
import fast_simplification as fs
from scipy.spatial import cKDTree
import curves as C, sole as S, wrap as W, parts as PT, upper as U
from wrap import K
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
HI=float(sys.argv[1]) if len(sys.argv)>1 else .45
OUT='/home/claude/umbra/out/raw/'; os.makedirs(OUT,exist_ok=True)
t0=time.time(); log=lambda *a:print('%6.1fs'%(time.time()-t0),*a,flush=True)
def vnorm(v,f):
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; n=np.cross(b-a,c-a); o=np.zeros_like(v,dtype=np.float64)
    for k in range(3):
        for i in range(3): o[:,i]+=np.bincount(f[:,k],n[:,i],minlength=len(v))
    l=np.linalg.norm(o,axis=1,keepdims=True); return (o/np.maximum(l,1e-12)).astype(np.float32)
def simp(v,f,target,agg=4,scale=None):
    v=v.astype(np.float32); s=np.ones(3) if scale is None else np.array(scale); 
    p,q=fs.simplify(v*s.astype(np.float32),f.astype(np.int32),target_count=int(target),agg=agg); return p/s,q
def carry(vh,nh,v,k=3):
    d,i=cKDTree(vh).query(v,k=k); w=1/(d+.02); n=(nh[i]*w[...,None]).sum(1); return (n/np.linalg.norm(n,axis=1,keepdims=True)).astype(np.float32)
def orient(v,f):
    vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); return f if vol>0 else f[:,::-1]
P={}
def put(name,v,f,n,uv=None,uv2=None,misc=None): 
    P[name]=dict(v=v.astype(np.float32),f=f.astype(np.uint32),n=n.astype(np.float32),uv=uv,uv2=uv2,misc=misc); log(name,len(v),'v',len(f),'t')
# --- foams, insole, trim
g,o=S.build(HI)
for k,tg in (('lower',118000),('upper',84000),('insole',12000),('trim',30000)):
    vol,z=o[k]; v,f=S.to_mesh(vol,(g.x[0],g.y[0],z[0]),(HI,HI,HI)); f=orient(v,f); nh=vnorm(v,f); s,q=simp(v,f,tg); put(k,s,q,carry(v,nh,s))
    vv=v; P[k]['cm3']=float(abs(np.einsum('ij,ij->i',vv[f[:,0]],np.cross(vv[f[:,1]],vv[f[:,2]])).sum())/6e3)
del o
# --- rubber, simplified flat
hr=.34; g2,d,tz,lug=S.rubber(hr); v,f=S.to_mesh(d,(g2.x[0],g2.y[0],tz[0]),(hr,hr,tz[1]-tz[0])); f=orient(v,f); 
def lay(v): w=v.copy(); w[:,2]+=C.BOT(v[:,0])+np.maximum(0,(np.abs(v[:,1])-18)/26)**2*1.6; return w
w=lay(v); nh=vnorm(w,f); s,q=simp(v,f,176000,scale=(1,1,1.6)); ws=lay(s); put('rubber',ws,q,carry(w,nh,ws),misc=np.clip(s[:,2]/2,0,1)); P['rubber']['cm3']=float(abs(np.einsum('ij,ij->i',w[f[:,0]],np.cross(w[f[:,1]],w[f[:,2]])).sum())/6e3)
# --- carbon
w,f,p=PT.plate(.42); f=orient(w,f); nh=vnorm(w,f); 
t=w[:,2]-C.PLATE(w[:,0])-PT.plate_camber(w[:,0],w[:,1]); flat=np.c_[p,t]; s,q=simp(flat,f,15000,scale=(1,1,3))
dz=(C.PLATE(s[:,0]+.5)-C.PLATE(s[:,0]-.5)); ws=s.copy(); ws[:,2]=C.PLATE(s[:,0])+PT.plate_camber(s[:,0],s[:,1])+s[:,2]; put('plate',ws,q,carry(w,nh,ws),uv=s[:,:2]); P['plate']['cm3']=float(abs(np.einsum('ij,ij->i',w[f[:,0]],np.cross(w[f[:,1]],w[f[:,2]])).sum())/6e3)
# --- upper
sh=W.shell(720,121); a,b,_=W.pattern(); uv2=sh['uv2']; u=uv2[:,0]; vv=np.where(uv2[:,1]>=2,1-(uv2[:,1]-2),np.minimum(uv2[:,1],1)); tuv=np.stack([a.ev(u,vv),b.ev(u,vv)],-1); f=np.r_[sh['f'][:,[0,1,2]],sh['f'][:,[0,2,3]]]
# the seam at the heel: open the loop so that the pattern does not run backwards
nn,nu=sh['nn'],sh['nu']; V=sh['v'].reshape(nu,nn,3); V=np.concatenate([V,V[:1]],0); T=np.concatenate([tuv.reshape(nu,nn,2),np.zeros((1,nn,2))],0); vr=vv.reshape(nu,nn)[0]; T[-1]=np.stack([a.ev(np.ones(nn),vr),b.ev(np.ones(nn),vr)],-1); U2=np.concatenate([uv2.reshape(nu,nn,2),uv2.reshape(nu,nn,2)[:1]],0).copy(); U2[-1,:,0]=1; LN=np.concatenate([sh['lin'].reshape(nu,nn)]+[sh['lin'].reshape(nu,nn)[:1]],0)
i=np.arange(nu);j=np.arange(nn);I,J=np.meshgrid(i,j,indexing='ij'); A=I*nn+J;B=(I+1)*nn+J;Cc=(I+1)*nn+(J+1)%nn;D=I*nn+(J+1)%nn; F=np.r_[np.stack([A,B,Cc],-1).reshape(-1,3),np.stack([A,Cc,D],-1).reshape(-1,3)]; Vf=V.reshape(-1,3); F=orient(Vf,F)
nh=vnorm(sh['v'],f); 
if (nh.reshape(nu,nn,3)[:,40]*sh['N'][:,40]).sum()<0: nh=-nh
N=np.concatenate([nh.reshape(nu,nn,3),nh.reshape(nu,nn,3)[:1]],0); put('shell',Vf,F,N.reshape(-1,3),uv=T.reshape(-1,2),uv2=U2.reshape(-1,2),misc=LN.reshape(-1).astype(float))
# --- tongue, cage (simplified in their own flat space)
w,f,p,raw=PT.tongue(.42); f=orient(w,f); nh=vnorm(w,f); s,q=simp(raw,f,42000); ws=PT.tongue_map(s[:,0],s[:,1],s[:,2]); put('tongue',ws,q,carry(w,nh,ws),uv=s[:,:2])
for sd,nm in ((-1,'cagel'),(1,'cagem')):
    w,f,p,raw=PT.cage(sd,.3); f=orient(w,f); nh=vnorm(w,f); s,q=simp(raw,f if sd>0 else f,24000); ws,_,_=W.on_skin(sd,s[:,0],np.maximum(s[:,1],-.5),s[:,2]+.15); q=orient(ws,q); put(nm,ws,q,carry(w,nh,ws),uv=s[:,:2])
w,f,uv,segs=PT.laces(); f=orient(w,f); put('lace',w,f,vnorm(w,f),uv=uv); w,f,uv=PT.heel_tab(); f=orient(w,f); put('tab',w,f,vnorm(w,f),uv=uv)
# --- light: occlusion against everything and against the part alone, and how thick the part is
rng=np.random.default_rng(1); nd=224; i=np.arange(nd)+.5; r=np.sqrt(i/nd); th=np.pi*(1+5**.5)*i; DIR=np.stack([r*np.cos(th),r*np.sin(th),np.sqrt(1-r*r)],-1).astype(np.float32)
def scene(names):
    sc=rs.EmbreeScene(); [TriangleMesh(sc,P[k]['v'][P[k]['f']].astype(np.float32)) for k in names]; return sc
def frame(n):
    s=np.where(np.abs(n[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); t=np.cross(s,n); t/=np.linalg.norm(t,axis=1,keepdims=True); b=np.cross(n,t); return t,b
def occl(sc,v,n,R=70.,eps=.16,flip=False,floor=False):
    n=-n if flip else n; t,b=frame(n); o=(v+n*eps).astype(np.float32); acc=np.zeros(len(v)); rot=rng.uniform(0,2*np.pi,len(v)); cr,sr=np.cos(rot),np.sin(rot)
    for d in DIR:
        dx=d[0]*cr-d[1]*sr; dy=d[0]*sr+d[1]*cr; q=(t*dx[:,None]+b*dy[:,None]+n*d[2]).astype(np.float32); h=sc.run(o,q,query='DISTANCE'); h=np.minimum(h,1e3)
        acc+=np.minimum(h,30.) if flip else (1-np.clip(1-h/R,0,1)**1.6)
    return acc/nd
allp=list(P); ALL=scene(allp)
for k in allp:
    p=P[k]; ao=occl(ALL,p['v'],p['n']); alone=scene([k]); sa=occl(alone,p['v'],p['n']); tk=np.clip(occl(alone,p['v'],p['n'],flip=True)/24.,0,1) if k in('lower','upper','insole','tongue') else np.zeros(len(ao)); m=p['misc'] if p['misc'] is not None else np.zeros(len(ao)); p['a']=(np.clip(np.stack([ao,sa,tk,m],-1),0,1)*255+.5).astype(np.uint8); log('light',k,ao.mean().round(3),sa.mean().round(3))
meta={}
for k,p in P.items():
    meta[k]=dict(nv=len(p['v']),nf=len(p['f']),uv=p['uv'] is not None,uv2=p['uv2'] is not None,cm3=p.get('cm3'))
    p['v'].tofile(OUT+k+'.v'); p['n'].tofile(OUT+k+'.n'); p['f'].tofile(OUT+k+'.f'); p['a'].tofile(OUT+k+'.a')
    if p['uv'] is not None: np.asarray(p['uv'],np.float32).tofile(OUT+k+'.uv')
    if p['uv2'] is not None: np.asarray(p['uv2'],np.float32).tofile(OUT+k+'.uv2')
json.dump(meta,open(OUT+'meta.json','w'),indent=1); log('tris',sum(m['nf'] for m in meta.values())); print({k:round(m['cm3'],1) for k,m in meta.items() if m['cm3']})
