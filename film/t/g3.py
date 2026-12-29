import sys; sys.path.insert(0,'/home/claude/film')
from grade import *
for p in sys.argv[2:]: cv2.imwrite(p.replace('.exr','.png'),grade(comb(load(p)),float(sys.argv[1]),grain=0,vig=0)[...,::-1])
