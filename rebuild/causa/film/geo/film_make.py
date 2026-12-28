from make import *
G={'mon':(1,[540,920,170,0,2.8,2.2,0,601],[-276,-926,-91],[276,6,91],2.7,0),'slab':(1,[1060,635,110,0,2.4,2.0,0,611],[-536,-641,-61],[536,6,61],2.7,0)}
for k in G: kind,p,lo,hi,vox,tr=G[k]; V,F,N,A=mesh(kind,p,lo,hi,vox,tr,name=k); np.savez(f'out_film_{k}.npz',V=V,F=F)
