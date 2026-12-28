import sys,glob; sys.path.insert(0,'/home/claude/film')
from grade import *
# t/show.py out cols ev files... 
I=[grade(comb(load(p)),float(sys.argv[3]),grain=.5)[...,::-1] for p in sys.argv[4:]]; n=int(sys.argv[2])
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,90])
