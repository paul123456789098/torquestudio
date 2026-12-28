from make import *
G={'dom':(1,[520,950,112,0,2.6,2.2,0,631],[-266,-956,-62],[266,6,62],2.8,0)}
for k in G: kind,p,lo,hi,vox,tr=G[k]; V,F,N,A=mesh(kind,p,lo,hi,vox,tr,name=k); np.savez(f'out_film_{k}.npz',V=V,F=F)
