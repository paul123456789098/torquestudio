# contact sheets of finished frames: python3.13 t/keys.py <root> take ...
import sys,glob,os,cv2,numpy as np; sys.path.insert(0,'/home/claude/film')
from encode import load
R=sys.argv[1]
for t in sys.argv[2:]:
    J=sorted(j for j in glob.glob(f'{R}/{t}/[0-9]*.exr') if not j.endswith('_ml.exr')); S=[]
    for j in J:
        L=load(j); im=(L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1)).astype(np.float32); im=cv2.resize(im,(400,225),interpolation=cv2.INTER_AREA); im=(np.clip((im*1.4/(1+im*1.4)),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1].copy(); cv2.putText(im,t+' '+os.path.basename(j)[:3],(8,20),0,.55,(255,255,255),1,cv2.LINE_AA); S.append(im)
    while len(S)%5: S.append(np.zeros((225,400,3),np.uint8))
    cv2.imwrite(f'/home/claude/film/look/keys_{t}.jpg',np.vstack([np.hstack(S[i:i+5]) for i in range(0,len(S),5)]),[1,88]); print(t,len(J))
