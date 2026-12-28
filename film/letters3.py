"""the letters again, cut finer: a crisp edge instead of a fat one and a satin wall. everything else in the box stays as it was"""
import numpy as np, drop_build as D, os, sys
b,st=float(sys.argv[1]) if len(sys.argv)>1 else .28, float(sys.argv[2]) if len(sys.argv)>2 else .3
o=np.load('drop_v2.npz'); out={k:o[k] for k in o.files}; names=[str(x) for x in o['names']]
_l=D.loops; D.loops=lambda ops,size,step: _l(ops,size,st); _p=D.plate; D.plate=lambda L,T,rf,rb,surf,name,mat,step: _p(L,T,b,b,surf,name,mat,step)
D.OBJ.clear(); D.letters(['Declare','all metal','objects.'],46.,-262.,-50.,63.); nt=0
for q in D.OBJ:
    i=names.index(q['name']); j=0
    while f'v{i}_{j}' in out:
        for k in 'vnfm': out.pop(f'{k}{i}_{j}')
        out.pop(f'uv{i}_{j}'); j+=1
    for j,p in enumerate(q['parts']): out[f'v{i}_{j}']=p.v.astype('f4'); out[f'n{i}_{j}']=p.n.astype('f4'); out[f'f{i}_{j}']=p.f.astype('i4'); out[f'uv{i}_{j}']=p.uv.astype('f4'); out[f'm{i}_{j}']=np.array('letterw' if '_w' in p.name else 'letter'); nt+=len(p.f)
np.savez_compressed('drop.npz',**out); print(len(D.OBJ),'letters',nt,'faces',round(os.path.getsize('drop.npz')/1e6,2),'MB')
