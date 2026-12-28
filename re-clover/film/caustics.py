# light of the sun carried through the glass onto the stone: photons with their own wavelength, real reflections, colour of the glass
import numpy as np, time
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
from scipy import ndimage as nd
def norm(a): return a/np.linalg.norm(a,axis=-1,keepdims=True)
LAM=np.linspace(410,680,28)
def rgb(l):
    g=lambda m,s1,s2:np.exp(-.5*((l-m)/np.where(l<m,s1,s2))**2); X=1.056*g(599.8,37.9,31.)+.362*g(442.,16.,26.7)-.065*g(501.1,20.4,26.2); Y=.821*g(568.8,46.9,40.5)+.286*g(530.9,16.3,31.1); Z=1.217*g(437.,11.8,36.)+.681*g(459.,26.,13.8); M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]]); return np.stack([X,Y,Z],-1)@M.T
W=rgb(LAM); W=W/W.mean(0)
class Tracer:
    def __init__(s,cl,tv=None,tf=None):
        s.v=cl['v'].astype(np.float32); s.f=cl['f'].astype(np.int32); s.n=cl['n'].astype(np.float32); s.sc=rtcs.EmbreeScene(); TriangleMesh(s.sc,s.v,s.f)
        if tv is not None:
            f=tf if tf.shape[1]==3 else np.vstack([tf[:,[0,1,2]],tf[:,[0,2,3]]]); s.tv=tv.astype(np.float32); s.tf=f.astype(np.int32); s.ts=rtcs.EmbreeScene(); TriangleMesh(s.ts,s.tv,s.tf)
        else: s.ts=None
    def run(s,d,n=4_000_000,sig=(2.2,1.0,.10),ior=1.512,abbe=34.,size=.53,box=(-30,30,-34,30),px=.05,seed=0,plane=None,soft=.9,col=(1,1,1),batch=1_000_000):
        """d: direction toward the sun. returns light on a horizontal unit area (x,y map), 1 = sun square on"""
        r=np.random.default_rng(seed); d=norm(np.asarray(d,float)); a=norm(np.cross(d,[0,0,1.])); b=np.cross(a,d); P=s.v@np.stack([a,b],1); lo,hi=P.min(0)-.05,P.max(0)+.05; area=np.prod(hi-lo); far=(s.v@d).max()+1; nx=int((box[1]-box[0])/px); ny=int((box[3]-box[2])/px); F=np.zeros((ny*nx,3)); sg=np.array(sig); B=(ior-1)/abbe/(1/486.1**2-1/656.3**2); nl=ior+B*(1/LAM**2-1/589.3**2); done=0; lamr=np.array([610,545,460.])
        while done<n:
            m=min(batch,n-done); uv=lo+r.random((m,2))*(hi-lo); o=uv[:,:1]*a+uv[:,1:]*b+d*far; ang=np.radians(size/2)*np.sqrt(r.random(m)); ph=r.random(m)*2*np.pi; di=-(d+np.tan(ang)[:,None]*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b)); di=norm(di); w=r.integers(0,len(LAM),m); wt=W[w].copy(); T=np.zeros(m); ins=np.zeros(m,bool); o=o.astype(np.float32); di=di.astype(np.float32); idx=np.arange(m); hitany=np.zeros(m,bool); O=np.empty((m,3),np.float32); DD=np.empty((m,3),np.float32); live=np.arange(m)
            for k in range(14):
                q=s.sc.run(o,di,output=True); h=q['primID']>=0; out=~h; O[live[out]]=o[out]; DD[live[out]]=di[out]
                if not h.any(): live=live[:0]; break
                pr=q['primID'][h]; u=q['u'][h][:,None]; v=q['v'][h][:,None]; t=q['tfar'][h]; live=live[h]; o=o[h]; di=di[h]; hitany[live]=True; f=s.f[pr]; nn=norm(s.n[f[:,0]]*(1-u-v)+s.n[f[:,1]]*u+s.n[f[:,2]]*v); p=o+di*t[:,None]; cs=-(di*nn).sum(1); inside=cs<0; T[live]+=np.where(inside,t,0); nn=np.where(inside[:,None],-nn,nn); cs=np.abs(cs); e=np.where(inside,nl[w[live]],1/nl[w[live]]); s2=e*e*(1-cs*cs); tir=s2>=1; ct=np.sqrt(np.maximum(0,1-s2)); rs=(e*cs-ct)/(e*cs+ct+1e-9); rp=(e*ct-cs)/(e*ct+cs+1e-9); R=np.where(tir,1,.5*(rs*rs+rp*rp)); rf=r.random(len(R))<R
                nd_=np.where(rf[:,None],di+2*cs[:,None]*nn,e[:,None]*di+(e*cs-ct)[:,None]*nn); di=norm(nd_).astype(np.float32); o=(p+di*2e-4).astype(np.float32)
            ok=hitany.copy(); ok[live]=False; ok&=DD[:,2]<-.01; O=O[ok]; D2=DD[ok]; tr=np.exp(-T[ok][:,None]*sg); w3=wt[ok]*tr*area/n
            if s.ts is not None:
                q=s.ts.run(O,D2,output=True); h=q['primID']>=0; p=O[h]+D2[h]*q['tfar'][h][:,None]; w3=w3[h]
            else: tt=(plane-O[:,2])/D2[:,2]; p=O+D2*tt[:,None]
            i=((p[:,0]-box[0])/px).astype(int); j=((p[:,1]-box[2])/px).astype(int); g=(i>=0)&(i<nx)&(j>=0)&(j<ny); k=j[g]*nx+i[g]
            for c in range(3): F[:,c]+=np.bincount(k,w3[g][:,c],nx*ny)
            done+=m
        F=F.reshape(ny,nx,3)/(px*px)
        if soft: F=np.stack([nd.gaussian_filter(F[...,c],soft) for c in range(3)],-1)
        return np.maximum(F,0).astype(np.float32)
if __name__=='__main__':
    import cv2,math
    m=dict(np.load('/tmp/clover1.npz')); m['v']=m['v']+np.array([6,0,-.6],np.float32); t=np.load('/tmp/terr.npz'); T=Tracer(m,t['v'],t['f']); a,e=math.radians(24),math.radians(24); d=(math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)); s=time.time(); F=T.run(d,3_000_000); print(round(time.time()-s,1),'s',F.max(),F.mean()); np.save('/tmp/F.npy',F); x=(np.clip(F[::-1,:,::-1]/(1.2*math.sin(e)),0,1)**(1/2.2)*255).astype(np.uint8); cv2.imwrite('/tmp/F.png',cv2.resize(x,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA))
