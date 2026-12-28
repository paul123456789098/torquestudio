import post,cv2,numpy as np,glob,sys; from enc import LOOK
sh=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 5; fs=sorted(glob.glob(f'exr/{sh}/*.exr')); fs=fs if len(sys.argv)<4 else [f for f in fs if int(f[-8:-4]) in eval(sys.argv[3])]; T=[]
for f in fs: y=post.film(post.lens(post.load(f),LOOK[sh]['exp'],bloom=LOOK[sh]['bloom'])); a=cv2.resize((y*255).astype(np.uint8),(1920//n,1080//n),interpolation=cv2.INTER_AREA); T.append(cv2.putText(a.copy(),f[-8:-4],(6,14),0,.45,(255,120,0),1))
while len(T)%n: T.append(T[0]*0)
cv2.imwrite('out/sheet.jpg',np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)])[...,::-1],[1,88])
