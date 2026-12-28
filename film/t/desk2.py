import sys,os
exec(compile(open('/home/claude/film/bl/desk.py').read(),'desk','exec')); exec(compile(open('/home/claude/film/bl/desk2.py').read(),'desk2','exec'))
W,S=int(sys.argv[1]),int(sys.argv[2]); sc=start(W,W*9//16,S); desk2()
for k in range(4): c=tile2(k); shoot('/home/claude/film/frames/e_%d.exr'%k)
