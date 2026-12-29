# old dirt in the corners of the lettered track: distance to the nearest letter, stud or wall, on the unrolled edge (a quarter of it, the words repeat)
import numpy as np,cv2,sys
z=np.load('/home/claude/film/geo/coin.npz'); W,H=4096,208; s=W/(np.pi/2); im=np.zeros((H+80,W+400),np.uint8) # 100 px of overlap each side
for k in ('letters.blue','caps.blue'):
    v,f=z[k+'|v'],z[k+'|f']; th=np.arctan2(v[:,1],v[:,0]); q=th[f]; m=(np.ptp(q,axis=1)<1)&(q.max(1)>-.1)&(q.min(1)<np.pi/2+.1); q=q[m]; h=v[:,2][f[m]]; P=np.stack([q*s+200,(h+.04)/.08*H+40],2)
    for t in P: cv2.fillConvexPoly(im,np.round(t*16).astype(np.int32),255,cv2.LINE_8,4)
d=cv2.distanceTransform(255-im,cv2.DIST_L2,5)[40:-40,200:-200]/s; y=(np.arange(H)+.5)/H*.08; e=np.minimum(y,.08-y)[:,None]; print('ink',(im>0).mean(),d.max())
g=np.maximum(np.exp(-d/.0026),.85*np.exp(-e/.0024)); np.savez_compressed(sys.argv[1],d=(g*255+.5).astype(np.uint8)); cv2.imwrite('/tmp/w/dirt.png',(g*255).astype(np.uint8)[:,:1500]); import os; print(os.path.getsize(sys.argv[1])//1024,'KB')
