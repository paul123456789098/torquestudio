import sys,time; mod=sys.argv[1]; W,spp=int(sys.argv[2]),int(sys.argv[3]); fr=[float(v) for v in sys.argv[4].split(',')]; out=sys.argv[5]; m=__import__(mod); t=time.time(); sh=m.Shot(dict(w=W,h=round(W*9/16),spp=spp,her=True),False); print('BUILD',round(time.time()-t,1))
for f in fr: t=time.time(); sh.frame(f,f'{out}_{f:g}.exr'); print('TIME',f,round(time.time()-t,1))
