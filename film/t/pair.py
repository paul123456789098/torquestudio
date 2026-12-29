"""python3.13 t/pair.py out A B i:x,y,w,h ... : the same crops of two series next to each other"""
import cv2,numpy as np,sys
o,A,B=sys.argv[1:4]; R=[]
for q in sys.argv[4:]:
    i,b=q.split(':'); x,y,w,h=map(int,b.split(',')); R.append(np.hstack([cv2.imread('/home/claude/film/look/%s_%s.png'%(f,i))[y:y+h,x:x+w] for f in (A,B)]))
if len(R)%2: R.append(np.zeros_like(R[0]))
cv2.imwrite('/home/claude/film/look/%s.jpg'%o,np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),[1,90])
