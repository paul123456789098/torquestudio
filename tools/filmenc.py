# colour on top, matte below at half size. all key frames
import cv2, numpy as np, subprocess, sys
def run(src, mat, ids, out, crf):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1620','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryslow','-crf',str(crf),'-g','1','-bf','0','-profile:v','high','-level','5.0','-x264-params','aud=1:repeat-headers=1:scenecut=0:colorprim=bt709:transfer=bt709:colormatrix=bt709:fullrange=off','-f','h264',out],stdin=subprocess.PIPE)
    prev=None
    for i in ids:
        a=cv2.imread(src%i)[:,:,::-1]; m=cv2.imread(mat%i,0).astype('f4'); lum=cv2.GaussianBlur(a.max(2).astype('f4'),(0,0),1.2); m=np.maximum(m,np.clip((lum-26)*5,0,255)*(cv2.dilate((m>40).astype('uint8'),np.ones((25,25)))))
        n=(m>128).astype('uint8'); n=cv2.morphologyEx(n,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); m=np.maximum(m,cv2.GaussianBlur(n.astype('f4')*255,(0,0),2)*(cv2.erode(n,np.ones((9,9)))>0)); m=cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA); prev=m if prev is None else prev*.35+m*.65
        f=np.zeros((1620,1920,3),'uint8'); f[:1080]=a; f[1080:,:960]=np.clip(prev if abs(prev-m).mean()<6 else m,0,255).astype('uint8')[...,None]; p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
w=sys.argv[1]
if w=='twin': run('/home/claude/work/camp_fr/c%03d.jpg','/home/claude/work/camp_m/c%03d.png',range(22,146),'/home/claude/work/media/twin.h264',27)
else: run('/home/claude/work/campa_fr/a%03d.jpg','/home/claude/work/campa_m/a%03d.png',range(16,146),'/home/claude/work/media/face.h264',27)
