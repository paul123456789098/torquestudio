import os
ARG=dict(w=2628,h=1510,ov='120,90',s=144,what='base,white,g1,g2,rim,hole,air',o=os.path.expanduser('~/claude-blend/out/re_fspin/wh'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_wheel.py')).read(),'shot_wheel','exec'))
