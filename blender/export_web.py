# compact wheel data for the page: profiles as numbers (the page turns them on a lathe), unit meshes and numerals quantised
import bpy, numpy as np, json, base64, math, os
from wheelgeo import *
from build_wheel import text_mesh, build
P=profiles(); out={'z0':P['tz0'],'prof':{}}
for k in ('body','rimwood','track','apron','ring','num','ring2','ring3','cone','turret'):
    p=np.asarray(P[k]); out['prof'][k]=[round(float(x),4) for x in p.reshape(-1)]
def q16(a,s): return np.round(np.asarray(a)*s).astype(np.int16)
blob=[];off=0
def put(name,arr,comp,scale):
    global off
    b=arr.tobytes(); out.setdefault('bin',{})[name]=[off,arr.size,comp,scale,str(arr.dtype)]; blob.append(b); off+=len(b)
    if off%4: blob.append(b'\0'*(4-off%4)); off+=4-off%4
fr,fl=pockets(); f0=rot(fr[0],.5*PITCH); g0=rot(fl[0],.5*PITCH)
for n,m in (('fret',f0),('floor',g0),('canoe',canoe())):
    put(n+'_v',q16(m.v,100),3,.01); put(n+'_n',q16(m.n/np.linalg.norm(m.n,axis=1,keepdims=True),32000),3,1/32000); put(n+'_f',m.f.astype(np.uint16).ravel(),3,1)
    if n!='canoe': put(n+'_uv',q16(m.uv,30000),2,1/30000)
M,_=build('../fonts/bodoni600.ttf'); m=M['numerals']; put('digits_v',q16(m.v,100),3,.01); put('digits_f',m.f.astype(np.uint16).ravel(),3,1)
raw=b''.join(blob); os.makedirs('../web/data',exist_ok=True); open('../web/data/wheel.bin','wb').write(raw); json.dump(out,open('../web/data/wheel.json','w'),separators=(',',':'))
print(len(raw),os.path.getsize('../web/data/wheel.json'),out['bin'])
