import sys; sys.path.insert(0,'/home/claude/umbra/film'); import grade,cv2,numpy as np
e=float(sys.argv[1])
for f in sys.argv[2:]: c=grade.film(grade.load(f),e,grain=.014); cv2.imwrite(f[:-4]+'.jpg',(c[...,::-1]*255+.5).astype(np.uint8),[1,94])
