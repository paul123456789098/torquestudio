# lays the repaired letters of the well (well_l, rendered inside a border) into the full frames, soft at the edge of the border
import sys,os,glob,json,shutil,numpy as np
sys.path.insert(0,'/home/claude/og/film/lab'); import exr, OpenEXR
F='/home/claude/og/film/'; U='/mnt/user-data/uploads/claude-blend/out/re_obragris/film/well_l/'; B=[t for t in json.load(open(F+'todo.json')) if t['name']=='well_l'][0]['border']; os.makedirs(F+'final_0/well',exist_ok=True); n=0
for f in sorted(glob.glob(U+'*.exr')):
    k=os.path.basename(f)[:-4]; o=F+'final/well/%s.exr'%k; keep=F+'final_0/well/%s.exr'%k
    if not os.path.exists(keep): shutil.copyfile(o,keep)
    a,b=exr.read(keep),exr.read(f); H,W=next(iter(a.values())).shape; x0,x1,y0,y1=B[k]; y0,y1=1-y1,1-y0; X=(np.arange(W)+.5); Y=(np.arange(H)+.5); q=24.
    ramp=lambda v,lo,hi,N: np.minimum(1. if lo<=0 else np.clip((v-lo*N-2)/q,0,1),1. if hi>=1 else np.clip((hi*N-v-2)/q,0,1))
    w=np.outer(np.broadcast_to(ramp(Y,y0,y1,H),H),np.broadcast_to(ramp(X,x0,x1,W),W)).astype(np.float32); out={}
    for c in a:
        if c in b: v=np.nan_to_num(np.asarray(b[c],np.float32)); out[c]=(np.asarray(a[c],np.float32)*(1-w)+v*w).astype(np.float16)
    e=np.abs(out['ViewLayer.Combined.G']-np.asarray(a['ViewLayer.Combined.G'],np.float32)); edge=(w>.02)&(w<.98); print(k,'letters changed %.3f of the frame, at the edge %.4f of %.3f'%((e>.05).mean(),np.median(e[edge]) if edge.any() else 0,np.median(a['ViewLayer.Combined.G'])))
    with OpenEXR.File({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{c:OpenEXR.Channel(v) for c,v in out.items()}) as g: g.write(o)
    n+=1
print('letters laid',n)
