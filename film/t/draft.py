# drafts of any shot here: python3.13 t/draft.py shot n W S [from to]
import sys,os,builtins; _op=open
exec(compile(_op('/home/claude/film/bl/film.py').read(),'film','exec'))
what,n,W,S=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); a,b=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (0.,1.)
sc=start(W,W*9//16,S); st,c=theset(); K=[(k,a+(b-a)*k/max(1,n-1)) for k in range(n)]; D='/home/claude/film/frames/draft'
if os.environ.get('CROP'): x0,x1,y0,y1=[float(q) for q in os.environ['CROP'].split(',')]; r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
if what=='push': roll('push',K,lambda u:push(c,u),c,out=D)
if what=='orb': roll('orb',[(k,-36+72*u) for k,u in K],lambda u:orbit(c,u),c,out=D)
if what=='sheets': roll('sheets',K,lambda u:(st.pose(u),sheetcam(c,u))[0],c,ids=True,out=D)
if what=='crop': roll(sys.argv[7],K,lambda u:(st.pose(u),sheetcam(c,u))[0] if sys.argv[8]=='s' else push(c,u) if sys.argv[8]=='p' else orbit(c,u),c,out=D)
