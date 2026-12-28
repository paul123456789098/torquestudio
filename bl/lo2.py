import os,sys; os.environ['OG_OUT']='/home/claude/og/out/lo'; os.environ['OG_ROOT']='/home/claude/og/bl'; sys.path.insert(0,'/home/claude/og/bl')
import run,time,json,numpy as np
for z in ('z3','z4','z5','b1'):
    t=time.time(); info=json.loads(str(np.load(f'/home/claude/og/bl/geo/{z}.npz')['info'])); k=info['keys']; run.go(z,what=('bake',),bspp=(16,12),res=512,keys=[k[1]]); print('LO',z,round(time.time()-t))

