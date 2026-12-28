"""props for the film: wall sleeve and quills, slot, gear and rack, aperture frames, wordmark, big porcupine"""
import sys,os,time,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,props
from export import fix_winding
from paths import font,LOGO
Z={};PV={}
for p in props.build(font(),LOGO):
    if p.name in('rc0','rc1'): continue
    for k,g in p.M.items():
        if g.f: v,f,n=fix_winding(g); q=f'{p.name}.{k}'; Z[q]=(v.astype(np.float32),f.astype(np.int32),n.astype(np.float32)); PV[q]=p.pivot
w=props.porc_weights(Z['porc.porc'][0].astype(float)); 
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':Z[k][i] for k in Z for i,q in enumerate('vfn')},**{f'{k}|p':np.array(PV[k],np.float32) for k in Z},**{'porc.porc|w':w.astype(np.float32)}); print({k:len(Z[k][1]) for k in Z},os.path.getsize(sys.argv[1])//1024,'KB')
