import cv2,numpy as np,sys
N=['orb 9','orb 5','orb 13','push 21','push 11','dome 27','sheets 27']
for n in sys.argv[1:]:
    o=[]
    for i in range(7):
        a=cv2.imread('/home/claude/film/look/true_%d.png'%i).astype(np.float32); b=cv2.imread('/home/claude/film/look/tr_%s_%d.png'%(n,i)).astype(np.float32); d=np.abs(cv2.GaussianBlur(a,(0,0),.8)-cv2.GaussianBlur(b,(0,0),.8)).max(-1); o.append('%s: %.2f %.3f%%'%(N[i],d.mean(),100*(d>45).mean()))
    print('%-10s'%n,' | '.join(o))
