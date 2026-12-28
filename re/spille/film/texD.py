import sys; sys.argv=['x']; exec(open('tex.py').read().split("if __name__")[0])
import glob
# one strip per drum: six covers printed on cream film, 19.6 x 76.65 cm
P=26; W_=23.4; C_=91.2; pit=C_/6; F=sorted(glob.glob(SP+'gen/ic/*.webp')); print(len(F))
w=int(W_*P); h=int(round(C_*P)); at=np.zeros((h,w*5,3),np.uint8)
for d in range(5):
    s=np.full((h,w,3),(214,232,240),np.float32)
    for j in range(6):
        a=cv2.imread(F[d*6+j]).astype(np.float32); cw,ch=int(22.2*P),int(13.76*P); a=cv2.resize(a,(cw,ch),interpolation=cv2.INTER_CUBIC); m=np.zeros((ch,cw),np.float32); R_=int(.8*P); cv2.rectangle(m,(R_,0),(cw-R_,ch),1,-1); cv2.rectangle(m,(0,R_),(cw,ch-R_),1,-1); [cv2.circle(m,c,R_,1,-1,cv2.LINE_AA) for c in((R_,R_),(cw-R_,R_),(R_,ch-R_),(cw-R_,ch-R_))]; m=cv2.GaussianBlur(m,(0,0),.7)[...,None]
        y=int((j+.5)*pit*P-ch/2); x=(w-cw)//2; s[y:y+ch,x:x+cw]=s[y:y+ch,x:x+cw]*(1-m)+a*m
    # print grain, faint wear along the film
    s*=1+.022*noise(h,w,P*.08,2,d)[...,None]+.03*noise(h,w,P*2.5,3,d+9)[...,None]; at[:,d*w:(d+1)*w]=np.clip(s,0,255)
cv2.imwrite(T+'drums.jpg',at,[cv2.IMWRITE_JPEG_QUALITY,93]); print(at.shape)
