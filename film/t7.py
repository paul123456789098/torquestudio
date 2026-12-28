import sys,json,time,os; from exit import *
pl=[p for p in json.load(open('plan.json')) if p['name']=='exit'][0]; pl.update(w=960,h=540,spp=24,show=[0,1]); sh=Shot(pl,False); os.makedirs('exr/test',exist_ok=True)
for f in (14,15,16,18): t=time.time(); sh.frame(f,os.path.abspath(f'exr/test/f{f:04d}.exr')); print(f,round(time.time()-t,1),flush=True)
