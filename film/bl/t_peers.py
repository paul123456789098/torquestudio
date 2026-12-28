FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/peers.py').read(),'peers','exec')); sc=start(2560,1440,110); sc.cycles.adaptive_threshold=.012; p=Peers(); FINISHED=True
for k in range(5):
    if not all(os.path.exists(OUTF+'/peers/%03d.json'%(2*k+q)) for q in (0,1)): FINISHED=FINISHED and roll('peers',[(2*k+q,q) for q in (0,1)],lambda u:p.show(k,int(u)),p.c,left=left,need=30)
