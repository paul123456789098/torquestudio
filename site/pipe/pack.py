# frames of one reel -> one film file: the graded picture with the distance map under it, short groups so any frame is a moment away
import sys,os,json,glob,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film as F
def depth8(m,near,far,w,h,n0=1.):
    d=F.dist(m,near,far); q=np.sqrt(np.clip(n0/np.maximum(d,1e-3),0,1)); q=np.where(m>.995,0,q); return np.clip(cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)*255+.5,0,255).astype('uint8')
def make(src,frames,out,W,H,near,far,look,crf=20,gop=8,dw=512,dh=280,n0=1.,poster=None,preset='slower',extra=(),mm=None):
    TH=H+8+dh; TH+=(-TH)%16
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{TH}','-r','24','-i','-','-vf',f'addroi=x=0:y={H+8}:w={dw}:h={dh}:qoffset=-1/4,scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p','-c:v','libx264','-preset',preset,'-crf',str(crf),'-bf','0','-g',str(gop),'-keyint_min',str(gop),'-sc_threshold','0','-refs','2','-profile:v','high','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv','-x264-params','colorprim=bt709:transfer=iec61966-2-1:colormatrix=bt709:aq-mode=3:aq-strength=.9:deblock=-1,-1','-movflags','+faststart','-an',*extra,out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def one(f):
        x,m=F.load(src(f)); m=mm if mm is not None else m; y=look(f,x,m)
        if y.shape[1]!=W: y=cv2.resize(y,(W,H),interpolation=cv2.INTER_CUBIC if y.shape[1]<W else cv2.INTER_AREA)
        b=np.zeros((TH,W,3),'uint8'); b[:H]=F.u8(np.clip(y,0,1),f+1000)
        if m is not None: b[H+8:H+8+dh,:dw]=depth8(m,near,far,dw,dh,n0)[...,None]
        return b
    with ThreadPoolExecutor(2) as ex:
        for i in range(0,len(frames),4):
            for b in ex.map(one,frames[i:i+4]):
                if poster and i==0: cv2.imwrite(poster,b[:H,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,84]); poster=None
                p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait(); s=os.path.getsize(out); print(os.path.basename(out),len(frames),'frames',round(s/1e6,2),'MB',round(s/len(frames)/1e3,1),'KB each',flush=True); return dict(w=W,h=H,th=TH,dw=dw,dh=dh,dy=H+8,n0=n0,frames=list(frames))
