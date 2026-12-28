# splits a retina screenshot into 4 quadrants at 1:1. usage: quad.py file [q...]
import cv2,sys
a=cv2.imread('/home/claude/og/out/'+sys.argv[1]); h,w=a.shape[:2]; Q=sys.argv[2] if len(sys.argv)>2 else '0123'
for q in Q:
    i=int(q); y=(i//2)*(h//2); x=(i%2)*(w//2); cv2.imwrite(f'/home/claude/og/out/q{q}.jpg',a[y:y+h//2,x:x+w//2],[1,90])
