import os
ARG=dict(w=4385,h=2398,s=128,what='bbase,bfr,bmask,bair',o=os.path.expanduser('~/claude-blend/out/re_fspin/wb'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_wheel.py')).read(),'shot_wheel','exec'))
