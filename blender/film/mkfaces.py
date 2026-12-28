"""USD, GBP and CHF faces for the film (the shell comes from coin.npz)"""
import sys,os,time,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,coin,faces,logo
from export import fix_winding
Z={}
def add(n,g): v,f,q=fix_winding(g); Z[n]=(v.astype(np.float32),f.astype(np.int32),q.astype(np.float32))
for w in ('usd','gbp','chf'):
    M,c=faces.build(w); dx=-.092 if w=='chf' else 0.
    a=geo.Mesh(); geo.disc_grid(.0005,.9 if w=='chf' else .6135,coin.zfield,50,720,a); add(f'{w}_field.sun',a)
    m=geo.Mesh()
    for Q,J in logo.porcupine(step=.03): geo.chisel(m,Q+np.array([dx,0]),J,coin.ZF-.004,.018,.62,step=.0020,bev=.0034,soft=.16)
    add(f'{w}_porc.'+('red' if w=='chf' else 'blue'),m)
    if w!='chf': q=geo.Mesh(); geo.disc_grid(.612,.9,coin.zfield,14,720,q); add(f'{w}_floor.pol',q)
    for mn,g in M.items(): add(f'{w}_{mn}.{mn}',g)
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':Z[k][i] for k in Z for i,q in enumerate('vfn')}); print(sorted(Z),os.path.getsize(sys.argv[1])//1024,'KB')
