# ten years of creeper on the front of the house: it finds its way over the concrete, spreads along the beams and hangs from their edges
import numpy as np, heapq, sys
R=np.random.default_rng(11); PX,PZ,OW,OH,CW,NC,NR=9.0,5.6,8.0,4.6,1.0,6,4; W0=-NC*PX/2; X0,X1,H=W0-CW/2,-W0+CW/2,NR*PZ+CW+1.0; G=.1
nx,nz=int(round((X1-X0)/G)),int(round(H/G)); xs=X0+(np.arange(nx)+.5)*G; zs=(np.arange(nz)+.5)*G; XX,ZZ=np.meshgrid(xs,zs)
def noise(sc,seed,ox=1.,oz=1.):
    r=np.random.default_rng(seed); a=np.zeros_like(XX); am=1.; t=0
    for o in range(4):
        s=sc/2**o; g=r.random((int(H/s*oz)+4,int((X1-X0)/s*ox)+4)); u=(XX-X0)/s*ox; v=ZZ/s*oz; i=u.astype(int); j=v.astype(int); f=u-i; k=v-j; f=f*f*(3-2*f); k=k*k*(3-2*k); a+=am*((g[j,i]*(1-f)+g[j,i+1]*f)*(1-k)+(g[j+1,i]*(1-f)+g[j+1,i+1]*f)*k); t+=am; am*=.55
    return a/t
solid=np.ones_like(XX,bool)
for r in range(NR):
    for c in range(NC):
        x=W0+PX*(c+.5); z=CW+PZ*r; solid&=~((np.abs(XX-x)<OW/2)&(ZZ>z)&(ZZ<z+OH))
cost=(.35+2.4*noise(2.6,5)**2.2+1.5*noise(.7,6)**3)*G
roots=[(-26.8,0.,0.),(-18.1,0.,2.5),(8.9,0.,7.),(26.6,0.,1.5)]   # place and how late it was planted
D=np.full(XX.shape,1e9); q=[]
for x,z,l in roots: j,i=0,int((x-X0)/G); D[j,i]=l; q.append((l,j,i))
heapq.heapify(q); S=[(0,1,1.),(0,-1,1.),(1,0,.78),(-1,0,1.25),(1,1,1.3),(1,-1,1.3),(-1,1,1.6),(-1,-1,1.6)]
while q:
    d,j,i=heapq.heappop(q)
    if d>D[j,i]: continue
    for a,b,k in S:
        y,x=j+a,i+b
        if 0<=y<nz and 0<=x<nx and solid[y,x]:
            e=d+k*cost[y,x]
            if e<D[y,x]: D[y,x]=e; heapq.heappush(q,(e,y,x))
DM=21.5; T=D/DM; gaps=noise(1.1,9); dens=np.where(solid&(T<1),np.clip(1.25-T*.75,0,1)*np.clip((gaps-.33)*5.5,0,1),0)
print('covered',(dens>.05).mean(),'top',zs[(dens>.05).any(1)].max())
P=[];N=[];S_=[];Tau=[]
def leaves(x,z,t,n,y0,y1):
    P.append(np.stack([x+R.uniform(-.09,.09,n),R.uniform(y0,y1,n),z+R.uniform(-.09,.09,n)],1)); Tau.append(t)
c=dens*G*G*560; n=R.poisson(c); jj,ii=np.nonzero(n); rep=np.repeat(np.arange(len(jj)),n[jj,ii]); th=((.06+.40*np.clip(1-T[jj,ii],0,1)**1.4)*(.35+1.3*np.clip(gaps[jj,ii]-.35,0,.5)))[rep]; k=len(rep); P.append(np.stack([xs[ii[rep]]+R.uniform(-.06,.06,k),-R.random(k)*th-.02,zs[jj[rep]]+R.uniform(-.06,.06,k)],1)); Tau.append(np.clip(T[jj[rep],ii[rep]]+R.uniform(0,.05,k),0,1))
# curtains under the beams
edge=solid[1:]&~solid[:-1]; L=noise(1.6,14)*noise(.45,15)
for j,i in zip(*np.nonzero(edge)):
    t=T[j+1,i]; 
    if t>=.97 or gaps[j+1,i]<.33: continue
    ln=max(0.,(L[j,i]-.15)*16.)*(1-t)**.6
    if ln<.12: continue
    ln=min(ln,4.0); m=R.poisson(ln*30*(1.15-.6*np.random.default_rng(int(i)).random()))
    if m: s=R.random(m)**1.25*ln; P.append(np.stack([xs[i]+R.uniform(-.07,.07,m)+.10*np.sin(s*2.1+i*.13),R.uniform(-.14,.10,m),zs[j+1]-.05-s],1)); Tau.append(np.clip(t+.05+s*.055,0,1))
P=np.concatenate(P); T_=np.concatenate(Tau); n=len(P); print('leaves',n)
# a leaf: kite folded along its rib, tip down, face to the light
sz=R.uniform(.085,.175,n)*(1.05-.35*T_); f=R.normal(0,.55,(n,3))+np.array([.15,-1.25,.42]); f/=np.linalg.norm(f,axis=1,keepdims=True); d=np.array([0,0,-1.])+R.normal(0,.45,(n,3)); d-=f*(d*f).sum(1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True); s=np.cross(d,f); fold=R.uniform(.12,.30,n)
A=P; B=P+(d*.42+s*.52+f*fold[:,None])*sz[:,None]; C=P+d*sz[:,None]*1.12; E=P+(d*.42-s*.52+f*fold[:,None])*sz[:,None]; V=np.stack([A,B,C,E],1).reshape(-1,3).astype(np.float32); o=np.arange(n)[:,None]*4; F=np.concatenate([o+[0,1,2],o+[0,2,3]],1).reshape(-1,3).astype(np.int32)
patch=np.interp(np.arange(n),np.arange(n),noise(5.,21)[np.clip((P[:,2]/G).astype(int),0,nz-1),np.clip(((P[:,0]-X0)/G).astype(int),0,nx-1)]); col=np.clip(patch*1.9-.62+R.normal(0,.13,n),0,1)
U=np.repeat(np.stack([col,.1+.9*T_],1),4,0).astype(np.float32); np.savez('/home/claude/og/film/geo/ivy.npz',V=V,F=F,U=U); print(V.shape,F.shape)
