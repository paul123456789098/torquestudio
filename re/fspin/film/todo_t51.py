import os
ARG=dict(ppm=1250,tppm=1250,cppm=2400,s=96,what='base,paint,wear,cards',j='s',o=os.path.expanduser('~/claude-blend/out/re_fspin/ln'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_lane.py')).read(),'shot_lane','exec'))
