import sys,json,os,time; nm=sys.argv[1]; fr=eval(sys.argv[2]); W=int(sys.argv[3]); spp=int(sys.argv[4]); pl=[p for p in json.load(open('plan.json')) if p['name']==nm][0]; pl.update(w=W,h=W*9//16,spp=spp); sh=__import__(pl['module']).Shot(pl,False); d=f'exr/{nm}_px'; os.makedirs(d,exist_ok=True)
for f in fr:
    p=os.path.abspath(f'{d}/f{f:04d}.exr')
    if not os.path.exists(p): t=time.time(); sh.frame(f,p); print(nm,f,round(time.time()-t,1),flush=True)
