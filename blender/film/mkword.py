"""the name for the last scene, cut four times finer than in props.py: the facets meet in one point at the end of every stroke"""
import sys,os,time,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,props
from export import fix_winding
from paths import LOGO
c0=props.chisel2; F=float(os.environ.get('FINE','.007')); props.chisel2=lambda m,loops,z0,ped,slope,step,**k:c0(m,loops,z0,ped,slope,F,**k)
Z={}
for p in props.wordmark(LOGO):
    for k,g in p.M.items():
        if g.f: v,f,n=fix_winding(g); Z[f'word.{k}']=(v.astype(np.float32),f.astype(np.int32),n.astype(np.float32))
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':Z[k][i] for k in Z for i,q in enumerate('vfn')}); print({k:len(Z[k][1]) for k in Z},os.path.getsize(sys.argv[1])//1024,'KB')
