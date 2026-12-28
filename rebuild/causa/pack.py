# npz stones -> raw full resolution arrays, the simplifier and the encoder take it from there
import numpy as np,sys,json,os,glob
src='/home/claude/w/geo/out'; dst='/home/claude/w/app/.raw'; os.makedirs(dst,exist_ok=True); man={}
skip=set(sys.argv[1:])
for f in sorted(glob.glob(src+'/*.npz')):
    k=os.path.basename(f)[:-4]
    if k in skip: continue
    d=np.load(f); V,F,N,A=d['V'],d['F'],np.nan_to_num(d['N']),np.nan_to_num(d['A']); l=np.linalg.norm(N,axis=1,keepdims=True); N=np.where(l>.5,N/np.maximum(l,1e-6),np.array([0,1,0]))
    V.astype(np.float32).tofile(f'{dst}/{k}.v'); np.hstack([N,A]).astype(np.float32).tofile(f'{dst}/{k}.a'); F.astype(np.uint32).tofile(f'{dst}/{k}.i'); man[k]={'n':len(V),'t':int(d['T'])}
json.dump(man,open(dst+'/man.json','w'))
