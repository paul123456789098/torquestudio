import cv2,numpy as np,json,glob,sys
for t in ('w','m'):
    d=f'/tmp/dk_{t}'; ys=json.load(open(d+'/ys.json')); fs=sorted(glob.glob(d+'/*.jpg')); L=[]
    for f in fs:
        g=cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2GRAY).astype(np.float32); h,w=g.shape; b=cv2.resize(g,(12,8) if t=='w' else (6,12),interpolation=cv2.INTER_AREA); L.append((g.mean(),np.percentile(g,90),(g>45).mean(),(b>30).mean()))
    L=np.array(L); print('==',t,'mean of all',L[:,0].mean().round(1),'share of places where under a quarter of the picture is lit',((L[:,2]<.25).mean()*100).round(),'%')
    run=None; 
    for y,l in zip(ys+[999],list(L)+[np.array([255,255,1,1])]):
        dk=l[2]<.25
        if dk and run is None: run=[y,y,[]]
        if dk: run[1]=y; run[2].append(l)
        if not dk and run is not None: a=np.array(run[2]); print(f'dark {run[0]:.1f}-{run[1]:.1f}  mean {a[:,0].mean():.0f} lit {a[:,2].mean()*100:.0f}% darkest {a[:,2].min()*100:.0f}%'); run=None
    n=26 if t=='w' else 40; pick=range(0,len(fs),2 if t=='w' else 2); ims=[]
    for i in pick:
        im=cv2.imread(fs[i]); im=cv2.resize(im,(190,104) if t=='w' else (110,238),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{ys[i]:.1f}',(3,10),cv2.FONT_HERSHEY_SIMPLEX,.34,(0,255,255) if L[i][2]>=.25 else (0,90,255),1,cv2.LINE_AA); ims.append(im)
    c=14 if t=='w' else 24
    while len(ims)%c: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'/home/claude/work/shots/dk_{t}.jpg',np.vstack([np.hstack(ims[k:k+c]) for k in range(0,len(ims),c)]),[1,88])
