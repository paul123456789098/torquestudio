import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/film'); from grade import load
def pic(r,k):
    L=load('%s/lamps/%03d.exr'%(r,k)); return (L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1)).astype(np.float32)
t=lambda L:(np.clip(1-np.exp(-L*1.5),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]; R=[]
for v,w in ((0,(1,0,0,1.08)),(0,(1,1.08,0,0)),(16,(1,0,.3,.9)),(12,(1,0,.67,0)),(4,(1,0,0,1.)),(8,(1,0,.2,.8))):
    R.append(np.hstack([t(sum(pic(r,v+i)*w[i] for i in range(4)))[470:1000,1500:2060] for r in('/tmp/fin','/tmp/fin2')]))
cv2.imwrite('/home/claude/film/look/face2.jpg',np.vstack([np.hstack(R[i:i+2]) for i in (0,2,4)]),[1,91])
