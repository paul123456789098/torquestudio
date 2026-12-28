# rough moving storyboard: tiny frames of a camera path. python3.13 t/anim.py push 12 W S
import sys,os,builtins; _op=open
exec(compile(_op('/home/claude/film/bl/film.py').read(),'film','exec'))
what,n,W,S=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); sc=start(W,W*9//16,S); build(); ring(); night(); wall(); c=cam(HERO['loc'],HERO['at'],85,2.8,HERO['fo'],shift=HERO['sh'])
for k in range(n):
    u=k/(n-1)
    if what=='push': push(c,u)
    else: orbit(c,-36+72*u)
    shoot('/home/claude/film/frames/a_%s_%02d.exr'%(what,k))
