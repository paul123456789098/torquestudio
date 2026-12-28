import os
ARG=dict(ppm=870,s=128,what='wall,beam,board',o=os.path.expanduser('~/claude-blend/out/re_fspin/bd'))
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_fspin/shot_board.py')).read(),'shot_board','exec'))
