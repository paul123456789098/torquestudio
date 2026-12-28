import sys,glob,cv2,numpy as np; sys.path.insert(0,'.'); import grade
# contact sheet: pattern out cols ev width
pat,out,cols,ev,W=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); fs=sorted(glob.glob(pat)); ims=[]
for f in fs:
    x=grade.load(f); y=grade.film(x,ev,grain=.5); m=(y[:,:,::-1]*255).astype('uint8'); ims.append(cv2.resize(m,(W,int(m.shape[0]*W/m.shape[1])),interpolation=cv2.INTER_AREA if m.shape[1]>W else cv2.INTER_CUBIC))
h,w=ims[0].shape[:2]; r=(len(ims)+cols-1)//cols; S=np.full((r*(h+6)-6,cols*(w+6)-6,3),255,'uint8')
for i,m in enumerate(ims): y,x=(i//cols)*(h+6),(i%cols)*(w+6); S[y:y+h,x:x+w]=m
cv2.imwrite(out,S); print(S.shape,len(ims))
