# all that grows, worked out once and kept: garden.npz -> <set>|<name>|L V F
import sys,numpy as np; sys.path.insert(0,'/home/claude/og/film/geo'); import garden as G
o={}
for k,f in G.SETS.items():
    for n,q in f():
        L,V,F=q.out() if hasattr(q,'out') else q
        for a,b in zip('LVF',(L,V,F)): o['%s|%s|%s'%(k,n,a)]=b
        print(k,n,len(L),len(V))
np.savez_compressed('/home/claude/og/film/geo/garden.npz',**o)
