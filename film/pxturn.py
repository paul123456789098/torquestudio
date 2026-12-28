import turn,os,time,sys,bpy
from look import exr
for n in (sys.argv[1:] or turn.X.ORDER):
    d=f'exr/turnpx_{n}'; os.makedirs(d,exist_ok=True); a=list(range(-100,101,25)); todo=[i for i in range(len(a)) if not os.path.exists(f'{d}/f{i:04d}.exr')]
    if not todo: continue
    s=turn.Shot(dict(id=n,w=480,h=270,spp=14,a=a),False)
    for i in todo: t=time.time(); s.frame(i,os.path.abspath(f'{d}/f{i:04d}.exr')); print('T',n,i,round(time.time()-t,1),flush=True)
