import sys; A=sys.argv[1:]; sys.argv=sys.argv[:1]
import json, numpy as np
src=open('/home/claude/work/film/pack.py').read().split("if __name__")[0]; exec(src)
X=json.load(open(AS+'index.json'))
for n in A or [k for k,v in X.items() if v.get('fog')]:
    J=json.load(open(OUT+X[n]['src']+'.json')); z=zparts(X[n]['src']+'_z')['Depth']; z=z.reshape(z.shape[:2]); air(n,z,J); print(n,X[n]['src'],z.shape,os.path.getsize(AS+n+'_fog.avif'),flush=True)
