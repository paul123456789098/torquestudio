import os
ARG=dict(w=4385,h=2398,s=80,what='bbase,bfr,bmask,bair,bwide',o=os.path.expanduser('~/claude-blend/out/re_fspin/wc'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_wheel.py')).read(),'shot_wheel','exec'))
