import turn,sys,time
for nm in sys.argv[2].split(','):
    sh=turn.Shot(dict(id=nm,w=640,h=360,spp=int(sys.argv[1])),False)
    for a in sys.argv[3].split(','): t=time.time(); sh.frame(float(a),f'out/u_{nm}_{a}.exr'); print('TIME',nm,a,round(time.time()-t,1))
