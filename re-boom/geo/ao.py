"""ambient occlusion per vertex with embree; whole assemblies get baked together"""
import numpy as np,trimesh,sys
from trimesh.ray.ray_pyembree import RayMeshIntersector
rng=np.random.default_rng(3)
def hemi(n,k):
    u=(np.arange(k)+.5)/k;ph=2*np.pi*((np.arange(k)*.6180339)%1);r=np.sqrt(u);L=np.c_[r*np.cos(ph),r*np.sin(ph),np.sqrt(1-u)]
    a=np.where(np.abs(n[:,1:2])<.95,[[0,1,0]],[[1,0,0]]);t=np.cross(a,n);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(n,t)
    c=rng.uniform(0,2*np.pi,len(n));ca,sa=np.cos(c)[:,None],np.sin(c)[:,None]
    x=L[None,:,0]*ca-L[None,:,1]*sa;y=L[None,:,0]*sa+L[None,:,1]*ca
    return x[...,None]*t[:,None]+y[...,None]*b[:,None]+L[None,:,2:3]*n[:,None]
def bake(P,N,occP,occI,maxd=1.2,k=196,eps=1.5e-3,floor=None):
    R=RayMeshIntersector(trimesh.Trimesh(occP,occI,process=False));out=np.zeros(len(P))
    for s in range(0,len(P),6000):
        p,n=P[s:s+6000],N[s:s+6000];d=hemi(n,k);o=np.repeat((p+n*eps)[:,None],k,1).reshape(-1,3);dd=d.reshape(-1,3)
        loc,ri,_=R.intersects_location(o,dd,multiple_hits=False)
        vis=np.ones(len(dd));dist=np.linalg.norm(loc-o[ri],axis=1);vis[ri]=np.clip(dist/maxd,0,1)**1.0
        if floor is not None:
            t=(floor-o[:,1])/np.minimum(dd[:,1],-1e-6);h=dd[:,1]<0;f=np.where(h,np.clip(t/maxd,0,1),1);vis=np.minimum(vis,.25+.75*f)
        out[s:s+6000]=vis.reshape(len(p),k).mean(1)
    return out
if __name__=='__main__':
    D='../assets/mesh/'
    L=lambda k:dict(np.load(D+k+'.npz'))
    def sv(k,d,ao): d['AO']=ao.astype(np.float32);np.savez(D+k+'.npz',**d);print(k,'ao',ao.min().round(3),ao.mean().round(3))
    for k in 'BOM': d=L(k);sv(k,d,bake(d['P'],d['N'],d['P'],d['I'],maxd=.5,floor=0.0))
    # coin with a generic relief, relief on the coin
    c=L('coin')
    for k in ['r_loop','r_loop_s','r_weekly','r_mobile','r_licensed','r_global','r_rgs','r_promo','r_wallet','r_custom','r_support']:
        r=L(k);P=np.concatenate([c['P'],r['P']]);I=np.concatenate([c['I'],r['I']+len(c['P'])]);sv(k,r,bake(r['P'],r['N'],P,I,maxd=.16))
    sv('coin',c,bake(c['P'],c['N'],c['P'],c['I'],maxd=.16))
    for k in['chip','plaque']: d=L(k);sv(k,d,bake(d['P'],d['N'],d['P'],d['I'],maxd=.12))
    # shell: closed ball occludes the seams; bake each plate among its neighbours
    parts=[('p_front',0)]+[('p_mid',46+268/12+i*268/6) for i in range(6)]+[('p_up',45*i) for i in range(8)]+[('p_low',45*i) for i in range(8)]+[('neck',0),('plug',0)]
    from lib import rot
    PP=[];II=[];n=0
    for k,a in parts: d=L(k);R=rot('y',a)[:3,:3];PP.append(d['P']@R.T);II.append(d['I']+n);n+=len(d['P'])
    PP=np.concatenate(PP);II=np.concatenate(II)
    for k in['p_front','p_mid','p_up','p_low','neck','plug']:
        d=L(k);a=dict(parts).get(k,0);a={'p_mid':46+268/12}.get(k,0);R=rot('y',a)[:3,:3]
        o=bake(d['P']@R.T,d['N']@R.T,PP,II,maxd=.35)
        r=np.linalg.norm(d['P'],axis=1);inner=r<.93            # inside must look right once the ball is open
        al=bake(d['P'],d['N'],d['P'],d['I'],maxd=.35);o=np.where(inner&(k[0]=='p'),al,o);sv(k,d,o)
    b=L('badge');P=np.concatenate([L('p_front')['P'],b['P']]);I=np.concatenate([L('p_front')['I'],b['I']+len(L('p_front')['P'])]);sv('badge',b,bake(b['P'],b['N'],P,I,maxd=.05,eps=5e-4))
def tray_ao():
    D='../assets/mesh/'
    for k,m in(('tray',.45),('gland',.12)):
        d=dict(np.load(D+k+'.npz'));o=bake(d['P'],d['N'],d['P'],d['I'],maxd=m);d['AO']=o.astype(np.float32);np.savez(D+k+'.npz',**d);print(k,'ao',o.min().round(3),o.mean().round(3))
