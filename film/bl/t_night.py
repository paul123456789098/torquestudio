# the night takes: into the heart, leaves, round the heart
FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/film.py').read(),'film','exec')); sc=start(2560,1440,36); sc.cycles.adaptive_threshold=.03; st,c=theset(); F=lambda n:[(k,k/(n-1)) for k in range(n)]
FINISHED=roll('sheets',F(37)[1:],lambda u:(st.pose(u),sheetcam(c,u))[0],c,ids=True,left=left) and roll('push',F(37),lambda u:push(c,u),c,left=left) and roll('orb',[(k,-36+72*u) for k,u in F(17)],lambda u:(st.pose(0.),orbit(c,u))[0],c,left=left)
