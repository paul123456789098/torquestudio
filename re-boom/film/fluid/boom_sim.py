# the blast: a ball of burning fuel that swells, rolls up and turns to soot. Slow motion, 1/240 s a step
import numpy as np,time,sys,os
from pyro import *
DIR=sys.argv[3] if len(sys.argv)>3 else 'boom';q=float(sys.argv[1]) if len(sys.argv)>1 else 1.;ST=int(sys.argv[2]) if len(sys.argv)>2 else 96
V=.026/q;N=tuple(int(round(v*q/8)*8) for v in(184,160,168));C0=np.array([.58,-.34,.74]);S=Sim(N,V,(C0[0]-N[0]*V/2,C0[1]-N[1]*V*.55,0.));rg=np.random.default_rng(5);c=[float(v) for v in S.cell(C0)];dt=1/240;t0=time.time();print(N,'cells',np.prod(N)/1e6)
r=np.sqrt((S.x-c[0])**2+(S.y-c[1])**2+(S.z-c[2])**2)*V;ang=noise3(N,14,rg,4);R0=.50*(1+.32*ang);core=np.clip((R0-r)/.06,0,1).astype(F)
S.f=(core*(1.15+.45*noise3(N,22,rg,3))).clip(0,None).astype(F);S.t=(core*.9).astype(F);S.d=(core*.15).astype(F)
# jets where the seams give way first
k=26/V;e=np.clip(1-r/.75,0,1)*(.75+1.1*np.clip(ang,0,None));inv=1/(r/V+1e-3);S.u=((S.x-c[0])*inv*e*k*.55).astype(F);S.v=((S.y-c[1])*inv*e*k*.55).astype(F);S.w=((S.z-c[2])*inv*e*k*.55).astype(F)
os.makedirs(DIR,exist_ok=True);turb=[noise3(N,26,rg,3) for _ in range(3)]
for i in range(ST):
    hot=np.clip(S.t*4,0,1);b=S.f*(1-math.exp(-dt*26))*hot;S.f-=b;S.t+=b*1.9;S.d+=b*1.25
    S.w+=dt*(S.t*52/V*.30);m=np.clip(S.t*2.5+S.d,0,1).astype(F);age=max(.12,math.exp(-i/40))
    for a,g in zip(('u','v','w'),turb): getattr(S,a).__iadd__(dt*g*m*(105/V)*age)
    S.confine(30.,dt,m);S.project((b*F(82*4)).astype(F));S.smooth();S.advect(dt,('d','t','f'));drag=1-dt*3.2;S.u*=drag;S.v*=drag;S.w*=drag;S.t*=1-dt*(1.5+3.0*np.clip(1-S.t,0,1));S.d*=1-dt*.25
    if i%2==1: np.savez_compressed(f'{DIR}/{i//2:03d}.npz',d=S.d.astype(np.float16),t=S.t.astype(np.float16))
    if i%8==0: print(i,round(time.time()-t0),'s heat %.2f soot %.2f speed %.0f'%(S.t.max(),S.d.max(),np.abs(S.w).max()),'spread',[round(float((S.t>.2).any(axis=a).sum()**.5*V),2) for a in(0,)],flush=True)
np.save(f'{DIR}/meta.npy',np.array([*N,V,*S.org]))
