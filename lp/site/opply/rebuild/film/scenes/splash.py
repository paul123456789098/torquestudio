# chocolate thrown out of the jar. Every drop flies its own parabola, so the sheet can be drawn for any moment, forwards and back
from fl import *
import numpy as np
from mathutils import noise as mn
G=np.array([0,0,-.62])   # slowed gravity, units per clock^2
def fbm(x,y,z,o=2,s=0):
    r=np.zeros(np.broadcast(x,y,z).shape); X,Y,Z=np.broadcast_arrays(x,y,z); f=X.ravel(); a=1;tot=0
    out=np.zeros(f.size)
    P=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)
    for k in range(o):
        out+=a*np.array([mn.noise(Vector((p[0]*2**k+s,p[1]*2**k,p[2]*2**k))) for p in P]); tot+=a; a*=.5
    return (out/tot).reshape(X.shape)
class Per:  # smooth periodic random curve
    def __init__(s,seed,ks,dec=1.0): R=np.random.default_rng(seed); s.k=np.array(ks); s.a=R.normal(0,1,len(ks))/np.array(ks)**dec; s.a/=np.sqrt((s.a**2).sum()/2); s.p=R.uniform(0,6.283,len(ks))
    def __call__(s,t): return (s.a*np.cos(np.multiply.outer(t,s.k)+s.p)).sum(-1)
def sheet(t,seed,vz,vr,vt,r0=.318,h0=.030,te=None,nf=26,lob=(1,2,3),am=.30,start=0,rim=1.0,z0=.90,res=1.0,wav=.05,bend=0.):
    """tulip shaped curtain with a heavy rim, fingers and pearls in front of them. returns meshes [(v,f)]"""
    t=t-start
    if t<=.02: return []
    te=te or 9; T0=min(t,te); NA=int(560*res); NQ=int(150*res); th=np.linspace(0,2*np.pi,NA,endpoint=False); q=np.linspace(0,1,NQ)**.85
    A=Per(seed,lob,.6); B=Per(seed+1,lob,.7); C=Per(seed+2,(2,3,5),.8); F=Per(seed+3,(nf-5,nf-2,nf,nf+3,nf+7),0); F2=Per(seed+4,(5,7,9),.3)
    age=t-T0*(1-q)                                     # rim is the oldest
    vZ=vz*(1+am*A(th)); vR=vr*(1+.8*am*B(th)); vT=vt*(1+.3*C(th))
    pul=np.clip(F(th)*.75+.25*F2(th),0,None); pul=(pul/pul.max())**1.5; kk=np.exp(-.5*(np.arange(-12,13)/(3.6*res))**2); kk/=kk.sum(); sm=lambda x:np.convolve(np.r_[x[-12:],x,x[:12]],kk,'same')[12:-12]; pul=sm(pul); pul/=pul.max(); bd=np.clip(Per(seed+6,(27,34,41,49,58),0)(th),0,None); bd=sm(bd/bd.max()); bd2=np.clip(Per(seed+7,(5,8,13),0)(th),0,None); bd2=sm(bd2/bd2.max()); tip=np.clip((q-.72)/.28,0,1)**2
    g1=1+.20*np.outer(pul,tip)*min(1,t/.6)             # fingers run ahead
    er=np.stack([np.sin(th),-np.cos(th)],1); et=np.stack([np.cos(th),np.sin(th)],1)
    a=age[None,:]; TH=np.outer(th,np.ones(NQ)); W=wav*np.sin(TH*5+a*6.5+seed+1.2*np.sin(TH*2+seed))*a*1.1+wav*.55*np.sin(TH*7-a*8+2*seed+.9*np.sin(TH*3+a*4))*a*a*.8+wav*.5*np.sin(TH*3+a*15)*a*a*.6
    R_=r0+(vR[:,None]*g1)*(a*(1-bend)+bend*a**2.3/(t**1.3+1e-6))+W; S_=vT[:,None]*a*(1+.25*a); Z_=z0+(vZ[:,None]*g1)*a+.5*G[2]*a*a+W*.35
    X=er[:,None,0]*R_+et[:,None,0]*S_; Y=er[:,None,1]*R_+et[:,None,1]*S_; P=np.stack([X,Y,Z_],-1)
    dth=np.roll(P,-1,0)-np.roll(P,1,0); dq=np.gradient(P,axis=1); N=np.cross(dth,dq); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    L=np.cumsum(np.linalg.norm(np.diff(P,axis=1,prepend=P[:,:1]),axis=-1),1); D=L[:,-1:]-L   # distance to the rim
    ring=np.linalg.norm(dth,axis=-1)/2; s0=ring[:,:1]; H=h0*np.clip((s0/ring)**.75,.18,1.25)*(1+.35*np.sin(np.outer(th,np.ones(NQ))*7+a*9+seed)*.5)
    rr=(.0115+.019*bd[:,None]+.010*bd2[:,None]+.022*pul[:,None])*rim*min(1,t/.35); H=np.maximum(H*np.clip(D/.02,0,1)**.5, 0)+rr*np.sqrt(np.clip(1-((D-rr*1.0)/(rr*1.0))**2,0,1)); H=np.maximum(H,.0035)
    H[:,-1]=.0005; O=P+N*H[...,None]; I=P-N*H[...,None]
    v=np.concatenate([O.reshape(-1,3),I.reshape(-1,3)]); id0=np.arange(NA*NQ).reshape(NA,NQ); id1=id0+NA*NQ; r=np.roll(id0,-1,0); r1=r+NA*NQ
    f=[np.stack([id0[:,:-1],r[:,:-1],r[:,1:],id0[:,1:]],-1).reshape(-1,4),np.stack([id1[:,:-1],id1[:,1:],r1[:,1:],r1[:,:-1]],-1).reshape(-1,4),np.stack([id0[:,-1],r[:,-1],r1[:,-1],id1[:,-1]],-1),np.stack([id0[:,0],id1[:,0],r1[:,0],r[:,0]],-1)]
    out=[(v,np.concatenate(f))]
    # pearls
    RG=np.random.default_rng(seed+9); pk=[i for i in range(NA) if pul[i]>=pul[i-1] and pul[i]>pul[(i+1)%NA] and pul[i]>.16]
    for i in pk:
        tipP=P[i,-1]; d=P[i,-1]-P[i,-4]; d/=np.linalg.norm(d)+1e-9; n=RG.integers(1,5); s=.02; vel=pul[i]
        for k in range(n):
            s+=(.035+.075*RG.random())*(1+k*.5)*min(1.6,t/.7)*(.6+vel); rad=(.030*(1-.16*k)*(.55+.6*RG.random()))*rim*(.7+.5*vel); c=tipP+d*s+RG.normal(0,.010,3)*(k+1); 
            if t>.25+.12*k: out.append(ball(c,rad,d,1+.35*np.exp(-k)*RG.random()))
    return out
_S=None
def ball(c,r,d,st):
    global _S
    if _S is None:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=bpy.context.object; _S=(np.array([v.co for v in o.data.vertices]),np.array([list(p.vertices)+[p.vertices[2]] for p in o.data.polygons])); bpy.data.objects.remove(o)
    v,f=_S; d=np.asarray(d); k=v@d; return (v*r/np.sqrt(st)+np.outer(k,d)*r*(st-1/np.sqrt(st))+np.asarray(c),f)
def rope(t,seed=5,vz=1.75,r=.115,start=0,lean=(.10,.04)):
    """the thick jet in the middle: a head, a neck, beads that part from it"""
    t=t-start
    if t<=.02: return []
    n=150; m=48; q=np.linspace(0,1,n); age=t*q; vv=vz*(.62+.38*q**.8); x=np.array(lean)[0]*age**1.6+.05*np.sin(age*6+seed)*age; y=np.array(lean)[1]*age**1.6+.05*np.cos(age*5+seed*2)*age; z=.82+vv*age+.5*G[2]*age**2
    C=np.stack([x,y,z],1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); U=np.cross(T,[0,1,0]); U/=np.linalg.norm(U,axis=1,keepdims=True); V=np.cross(T,U)
    rad=r*(1.25-.75*q**.7)*(1+.10*np.sin(q*22+t*3)); hd=np.exp(-((q-.945)/.045)**2)*r*.62; rad=np.maximum(rad*(1-np.clip((q-.965)/.035,0,1)**2)**.5,.002)+hd*np.sqrt(np.clip(1-((q-.95)/.05)**2,0,1)); a=np.linspace(0,2*np.pi,m,endpoint=False)
    tw=np.multiply.outer(q,np.ones(m))*7+a; rr=rad[:,None]*(1+.16*np.cos(3*tw)+.07*np.cos(5*tw+2)); v=C[:,None]+rr[...,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*V[:,None]); v=np.concatenate([v.reshape(-1,3),C[:1],C[-1:]]); i=np.arange(n*m).reshape(n,m); j=np.roll(i,-1,1)
    f=[np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4),np.stack([i[0],np.full(m,n*m),np.full(m,n*m),j[0]],-1),np.stack([i[-1],j[-1],np.full(m,n*m+1),np.full(m,n*m+1)],-1)]; out=[(v,np.concatenate(f))]; R=np.random.default_rng(seed); s=0
    for k in range(5):
        if t>.35+.16*k: s+=.10+.10*R.random()*t; out.append(ball(C[-1]+T[-1]*s+R.normal(0,.02,3)*(k+1),r*(.42-.06*k)*(.7+.5*R.random()),T[-1],1+.3*np.exp(-k)))
    return out
def spray(t,mat,seed=21,n=420,TE=9):
    RG=np.random.default_rng(seed); out=[]; th=RG.uniform(0,6.283,n); lob=.5+.5*np.sin(th*3+1.1)*np.sin(th*2+.4); el=np.clip(RG.normal(1.02,.30,n),.25,1.5); sp=RG.uniform(1.55,2.75,n)*(.72+.45*lob); born=RG.uniform(.02,.42,n); sz=.0058*(1-RG.random(n))**-.52; sz=np.clip(sz,.0058,.036); r0=RG.uniform(.20,.36,n)
    er=np.stack([np.sin(th),-np.cos(th),0*th],1); d=er*np.cos(el)[:,None]+np.array([0,0,1.])*np.sin(el)[:,None]
    for i in range(n):
        q=t-born[i]
        if q<=.03: continue
        dr=(1-np.exp(-q*.55))/.55; v=d[i]*sp[i]; p=er[i]*r0[i]+np.array([0,0,.93])+v*dr+.5*G*q*q; w=v*np.exp(-q*.55)+G*q; w/=np.linalg.norm(w); out.append(ball(p,sz[i]*min(1,q*5),w,1+.55*np.exp(-q*1.8)*RG.random()))
    if not out: return None
    v=[];f=[];b=0
    for a,q in out: v.append(a); f.append(q[:,:3]+b); b+=len(a)
    v=np.concatenate(v).astype(np.float32); f=np.concatenate(f).astype(np.int32); me=bpy.data.meshes.new('spray'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,3)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.materials.append(mat); return link(bpy.data.objects.new('spray',me))
def build(t,mat,voxel=.0085,res=1.0,name='splash'):
    """t: clock, 0 = lid comes off, 1.1 = the crown stands"""
    P=[]; P+=sheet(t,11,2.02,.46,.55,h0=.026,nf=21,am=.20,res=res,bend=.40,wav=.055,lob=(2,3,5),rim=.82); P+=sheet(t,37,1.34,.98,-.46,h0=.022,nf=29,am=.24,start=.05,res=res,r0=.322,bend=.62,wav=.080,lob=(2,3,4),rim=.80); P+=sheet(t,53,.74,.84,.40,h0=.018,nf=35,am=.34,start=.12,res=res*.8,r0=.326,bend=.45,wav=.07,lob=(1,3,4),rim=.72); P+=rope(t,5,start=.02,vz=2.15,r=.10)
    v=[];f=[];b=0
    for a,q in P: v.append(a); f.append(q+b); b+=len(a)
    v=np.concatenate(v).astype(np.float32); f=np.concatenate(f); tri=f[:,2]==f[:,3]; polys=[tuple(x[:3]) if k else tuple(x) for x,k in zip(f.tolist(),tri)]
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],[p for p in polys if len(set(p))==len(p)]); me.update(); o=link(bpy.data.objects.new(name,me)); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel; r.use_smooth_shade=True; s=o.modifiers.new('s','LAPLACIANSMOOTH') if False else o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=9; me.materials.append(mat); return o
if __name__=='__main__' and not os.environ.get('FJOB'):
    import subprocess,time
    for t in map(float,sys.argv[1:]):
        reset(); s=film(20,560,560); world((.012,.010,.022),1); T=time.time(); o=build(t,f_choc(),res=.7); M=dict(glass=f_glass(),choc=f_choc(),label=f_label(),lid=f_lid()); J,_=f_jar(96,M=M); [setattr(x,'hide_render',True) for x in J['lid']]
        area('t',(5,3,3.4),(0,0,1.6),(1.2,5),900,TEAL); area('v',(-5,2.5,3),(0,0,1.6),(1.2,5),800,VIO); area('k',(-3,-6,6.5),(0,0,1.6),(2.2,1.6),560,WHITE); camera((0,-13,2.6),(0,0,1.62),80); exr(s); out=f'/home/claude/work/film/out/sp_{t}.exr'; render(out); print('>>',t,time.time()-T)
        subprocess.run(['python3','/home/claude/work/film/look.py',out,out[:-4]+'.jpg','g=0,halo=.12,ev=.4'])
