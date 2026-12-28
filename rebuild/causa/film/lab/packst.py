import numpy as np,zlib,json
src='/home/claude/w/geo/'; out='/home/claude/w/bh/claude-blend/assets/re_causa/film/'; man={}; parts=[]; off=0
for k,p in (('ful','out/ful'),('beam','out/beam'),('disc','out/disc'),('mon','out_film_mon'),('slab','out_film_slab'),('dom','out_film_dom'),('cradle','out_film_cradle'),('gate','out_film_gate'),('keat','out_film_keat')):
    d=np.load(src+p+'.npz'); V=d['V'].astype(np.float32); F=d['F'].astype(np.uint32); lo=V.min(0); sz=V.max(0)-lo; q=np.round((V-lo)/sz*65535).astype(np.uint16)
    a=zlib.compress(np.diff(q,axis=0,prepend=q[:1]*0).astype(np.uint16).T.tobytes(),6); f=zlib.compress(np.diff(F.astype(np.int64),axis=0,prepend=F[:1].astype(np.int64)*0).astype(np.int32).T.tobytes(),6); man[k]=dict(n=len(V),f=len(F),lo=lo.tolist(),sz=sz.tolist(),v=[off,len(a)],i=[off+len(a),len(f)]); parts+=[a,f]; off+=len(a)+len(f)
open(out+'stones.bin','wb').write(b''.join(parts)); json.dump(man,open(out+'stones.json','w')); print(off/1e6)
