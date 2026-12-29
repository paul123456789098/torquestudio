# how near things come along every move: small distance pictures
import sys,os,json,numpy as np; sys.path.insert(0,'/home/claude/film'); os.environ['LL_TEX']='t512'
import film as FI,takes as TK,moves as MV; from film import *; import OpenEXR
F=FI.open_set(rain=200,coins=True,table=True,faq=True); o={}
for k in ('MT','RM','GR','FX','CG','TF'):
    r=[]
    for j in range(17):
        s=(j/16)**1.7 if k=='TF' else 1-(1-j/16)**1.7 if k in('RM','MT') else j/16
        MV.put(F,MV.at(k[0],k[1],s)); TK.depth(F,'/tmp/sz',192,108); f=OpenEXR.File('/tmp/sz.exr',separate_channels=True); c={a:b.pixels for q in f.parts for a,b in q.channels.items()}; z=[c[q] for q in c if q in('z.V','z') or q.startswith('z.')][0]; r.append((round(s,4),[round(float(np.quantile(z,q)),3) for q in(.01,.03,.08,.2)]))
    o[k]=r; print(k,r[::4],flush=True)
json.dump(o,open('/home/claude/film/near.json','w'))
