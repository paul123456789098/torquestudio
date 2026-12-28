"""everything the reference render needs, in one archive"""
import numpy as np, json, cv2, os
d={}; 
for raw,tag in (('../out/raw/','s_'),('../out/raw_l/','l_')):
    m=json.load(open(raw+'meta.json'))
    for k in m:
        if k.startswith('__'): continue
        d[tag+k+'_v']=np.fromfile(raw+k+'.v',np.float32).reshape(-1,3); d[tag+k+'_n']=np.fromfile(raw+k+'.n',np.float32).reshape(-1,3).astype(np.float16); d[tag+k+'_f']=np.fromfile(raw+k+'.f',np.uint32).reshape(-1,3)
        if m[k].get('uv'): d[tag+k+'_uv']=np.fromfile(raw+k+'.uv',np.float32).reshape(-1,2)
        if m[k].get('uv2'): d[tag+k+'_uv2']=np.fromfile(raw+k+'.uv2',np.float32).reshape(-1,2)
        if tag=='s_': d[tag+k+'_a']=np.fromfile(raw+k+'.a',np.uint8).reshape(-1,4)
o='/mnt/user-data/outputs/mac/'; np.savez_compressed(o+'umbra_geo.npz',**d)
for t in ('foam','mesh','knit','lace','carbon','rubber','cell'):
    im=cv2.imread(f'../tex/{t}.png'); im=im[...,::-1].astype(np.float32)/255; xy=im[...,:2]*2-1; z=np.sqrt(np.clip(1-(xy**2).sum(-1),.04,1)); n=np.dstack([xy,z]); n=(n*.5+.5); n=np.clip(n*255+.5,0,255).astype(np.uint8); a=np.clip(im[...,2]*255,0,255).astype(np.uint8)
    if n.shape[0]>1024 and t in('foam',): n=cv2.resize(n,(1024,1024),interpolation=cv2.INTER_AREA); a=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA)
    cv2.imwrite(o+t+'_n.png',n[...,::-1]); cv2.imwrite(o+t+'_a.png',a)
import shutil; shutil.copy('../tex/zone.png',o+'zone.png'); shutil.copy('../web/src/letters.json',o+'letters.json'); print({f:os.path.getsize(o+f)>>10 for f in os.listdir(o)})
