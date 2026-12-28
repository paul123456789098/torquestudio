import numpy as np, cv2, sys
d=np.load(sys.argv[1]); im=cv2.imread('/home/claude/work/ref/turn_001.jpg'); s=1/.3584
def side(v): return np.c_[217+v[:,0]*s,556-v[:,2]*s]
col={'lower':(80,255,80),'upper':(80,255,255),'shell':(255,160,60),'tongue':(255,80,255),'trim':(60,60,255),'cage':(0,120,255),'lace':(200,200,255)}
out=im.copy()
for k,c in col.items():
    if k+'_v' not in d: continue
    v=d[k+'_v']; f=d[k+'_f']; p=side(v); m=np.zeros(im.shape[:2],np.uint8); 
    for i in range(0,len(f),200000): cv2.fillPoly(m,p[f[i:i+200000]][:,:3].round().astype(np.int32).reshape(-1,3,2),255) if False else None
    q=p.round().astype(int); ok=(q[:,0]>=0)&(q[:,0]<im.shape[1])&(q[:,1]>=0)&(q[:,1]<im.shape[0]); m[q[ok,1],q[ok,0]]=255; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(out,cs,-1,c,1)
cv2.imwrite('/home/claude/umbra/out/ov.jpg',out[120:600,180:1100])
