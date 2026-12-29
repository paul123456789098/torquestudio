# two sheets from the pictures of t_move: hz.jpg small, hz2.jpg crops at full size. hzs.py "n,x,y;n,x,y"
import cv2,numpy as np,glob,sys
F=sorted(glob.glob('/home/claude/f/r/z_*.jpg'),key=lambda q:int(q.split('_')[-1][:-4]))
R=[cv2.resize(cv2.imread(f),(990,541),interpolation=cv2.INTER_AREA) for f in F]; R+= [R[-1]*0] if len(R)%2 else []
cv2.imwrite('/home/claude/f/r/hz.jpg',np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R)-1,2)]),[1,88])
if len(sys.argv)>1:
    C=[]
    for q in sys.argv[1].split(';'):
        n,x,y=map(int,q.split(',')); C.append(cv2.imread(F[n])[y:y+620,x:x+990])
    cv2.imwrite('/home/claude/f/r/hz2.jpg',np.vstack([np.hstack(C[i:i+2]) for i in range(0,len(C)-1,2)]),[1,88])
