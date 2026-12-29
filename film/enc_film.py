# the two campaign films in groups of twelve: colour on top, matte below at half size
import cv2,numpy as np,sys,os,enc,time,json; from print_camp import pr
W='/home/claude/work/'; S=dict(twin=(W+'camp_fr/c%03d.jpg',W+'camp_m/c%03d.png',range(22,146)),face=(W+'campa_fr/a%03d.jpg',W+'campa_m/a%03d.png',range(16,146)))
def frames(src,mat,ids):
    prev=None
    for i in ids:
        a=cv2.imread(src%i)[:,:,::-1]; m=cv2.imread(mat%i,0).astype('f4'); lum=cv2.GaussianBlur(a.max(2).astype('f4'),(0,0),1.2); m=np.maximum(m,np.clip((lum-26)*5,0,255)*(cv2.dilate((m>40).astype('uint8'),np.ones((25,25)))))
        n=(m>128).astype('uint8'); n=cv2.morphologyEx(n,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); m=np.maximum(m,cv2.GaussianBlur(n.astype('f4')*255,(0,0),2)*(cv2.erode(n,np.ones((9,9)))>0)); m=cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA); prev=m if prev is None else prev*.35+m*.65
        f=np.zeros((1620,1920,3),'uint8'); f[:1080]=pr(a); f[1080:,:960]=np.clip(prev if abs(prev-m).mean()<6 else m,0,255).astype('uint8')[...,None]; yield f
for k in sys.argv[2:]:
    s,m,ids=S[k]; t=time.time(); d,_=enc.x264(frames(s,m,ids),1920,1620,float(sys.argv[1]),f'/tmp/{k}.h264'); n=len(ids); enc.pack(k,list(range(n)),d,None,dict(n=n,w=1920,h=1620,g=enc.GOP),W+f'assets/r_{k}.bin'); print(k,n,round(len(d)/1e6,2),'MB',round(len(d)/n/1e3,1),'KB a frame',round(time.time()-t))
