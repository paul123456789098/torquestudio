import json,math,numpy as np,sys
from t4light import light
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a)))); mixv=lambda K,x:float(np.interp(x,[k[0] for k in K],[k[1] for k in K]))
P=list(np.linspace(.03,.275,9))+list(np.linspace(.305,.478,8))+list(np.linspace(.497,.744,15))+[.752,.762,.772]+list(np.linspace(.78,.80,7))+[.815,.835,.855,.875,.895,.92,.95]; N=len(P); C=32+3   # C: first frame out of the stone
SIG=[1.5,.62,.05]; UP=dict(tilt=50,mx=.55,my=-.35); F=[]
for i in range(N):
    l=ss(-.06,1.,(i-C+1)/8) if i>=C else 0; a=max(0,i-C-7)/6; o=dict(p=round(P[i],4),env=round(mixv([(0,.50),(14,.46),(18,.24),(37,.22),(48,.52)],i),3),sun=round(mixv([(0,3.6),(14,3.2),(18,1.3),(37,1.2),(44,3.4),(48,6.2)],i),3),ca=round(mixv([(0,-17),(48,-6)],i),3),ce=round(mixv([(0,22.5),(12,27),(30,28),(48,25)],i),3),dist=round(mixv([(0,28.5),(16,30),(33,30),(42,33),(48,32.4)],i),3))
    o.update(lz=round(.62*l,3),fz=round(1.5*l,3),fx=round(.7*l,3),fy=round(-1.4-.1*l,3))
    if l>0:
        spin,up=11+6*a,1.75+.12*a; o.update(lift=round(l,4),cz=f'L{i:02d}',cw=round(ss(0,.35,l),3),spin=round(spin,3),up=round(up,3))
        if len(sys.argv)<2: f=light(l,-48,13,up,UP['tilt'],spin,UP['mx'],UP['my'],SIG,7_000_000); np.savez_compressed(f'data/L{i:02d}.npz',F=f.astype(np.float16))
    F.append([f'{i:03d}',{k:str(v) for k,v in o.items()}])
idx=[0,N-1,24,12,37,43,6,18,30,40]; idx+=[i for i in range(N) if i not in idx]
A='mould=mould glow=2.6 hdri=apartment rot=40 az=-48 el=13 sz=1.2 lx=-2.2 ly=-.2 mm=62 f=3.2 sr=1.5 sg=.62 sb=.05 '+' '.join(f'{k}={v}' for k,v in UP.items())
json.dump(dict(name='cast',script='t4b.py',w=1920,h=1050,spp=56,sec=30,args=A,frames=[F[i] for i in idx]),open('todo/30_cast.json','w')); print(N,F[37],F[N-1])
