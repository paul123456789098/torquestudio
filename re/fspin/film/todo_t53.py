import os
ARG=dict(port=1,ppm=950,s=96,what='base,paint,wear,cards',j='s',o=os.path.expanduser('~/claude-blend/out/re_fspin/lm'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_lane.py')).read(),'shot_lane','exec'))
