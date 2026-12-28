import os,sys,time; os.environ['OPDIR']='/home/claude/work/bl'; sys.path.insert(0,'/home/claude/work/bl'); import scene
t=time.time(); scene.run(sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),gpu=False); print('SEC',time.time()-t)
