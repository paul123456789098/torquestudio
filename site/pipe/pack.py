# frames of one reel -> one film file: the graded picture with the distance map under it, short groups so any frame is a moment away
import sys,os,json,glob,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film as F
def depth8(m,near,far,w,h,n0=1.):
    d=F.dist(m,near,far); q=np.sqrt(np.clip(n0/np.maximum(d,1e-3),0,1)); q=np.where(m>.995,0,q); return np.clip(cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)*255+.5,0,255).astype('uint8')
NF=16
def fine8(m,near,far,w,h,n0=1.):
    # the same distance once more, sixteen times over in a zigzag: the coarse map says which tooth, the tooth says exactly where
    h0,w0=m.shape; y=((np.arange(h)+.5)*h0/h).astype(int); x=((np.arange(w)+.5)*w0/w).astype(int); s=m[y][:,x]; d=F.dist(s,near,far); q=np.sqrt(np.clip(n0/np.maximum(d,1e-3),0,1)); q=np.where(s>.995,0,q); c=np.clip(q*255+.5,0,255).astype('uint8'); t=np.abs(2*np.mod(q*NF,1)-1); z=np.abs(2*np.mod(q*NF+.25,1)-1); z=np.where((s>.995)|(c>=99),0,z)
    # where the zigzag turns, a second one, a quarter of a tooth aside, tells the slopes apart. it travels in the colour of the coarse map
    y=c.astype('f'); k=np.stack([y,y-15.45*z,y+153*z],-1); return np.clip(k+.5,0,255).astype('uint8'),np.clip(t*255+.5,0,255).astype('uint8')
def no_drops(m,near,far):
    # rain is seen but has no place in the distance map: small things hanging before something far are dropped, the net stays, it is one big thing
    d=F.dist(m,near,far).astype('f'); s=1; e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)); bg=cv2.erode(cv2.dilate(d,e),e); near_=(d<bg*.90).astype('uint8'); n,lab,st,_=cv2.connectedComponentsWithStats(near_,connectivity=8); ok=np.zeros(n,bool); ok[1:]=(st[1:,4]<900)&(np.maximum(st[1:,2],st[1:,3])<110); g=cv2.dilate(ok[lab].astype('uint8'),np.ones((5,5),'uint8'))>0; d=np.where(g,bg,d).astype('f')
    # the grass by the lens is a soft blur in the picture, so its distances are smooth too
    k=np.clip((1.7-d)/.7,0,1); w=cv2.GaussianBlur(k,(0,0),6)+1e-4; z=cv2.GaussianBlur(cv2.medianBlur(d,5)*k,(0,0),6)/w; d=d+(z-d)*k*(w>.05); return np.clip((d-near)/(far-near),0,1).astype('f')
def make(src,frames,out,W,H,near,far,look,crf=20,gop=8,dw=512,dh=280,n0=1.,fine=False,crop=None,poster=None,preset='slower',extra=(),mm=None,rain=False,fix=None,lay=None):
    FW=W; cw=W
    # a narrow print: the same part of every frame, or a part that follows something (crop is then a function of the frame)
    wins=None
    if crop:
        c=[crop(f) for f in frames] if callable(crop) else [crop]; cw=int(round(W*(c[0][1]-c[0][0])/32))*32; X0=[max(0,min(W-cw,int(round(W*(a+b)/2-cw/2)))) for a,b in c]; wins=[(x/W,(x+cw)/W) for x in X0]; dw=int(round(dw*cw/W/8))*8; at=dict(zip(frames,X0)) if callable(crop) else dict.fromkeys(frames,X0[0])
    TH=H+8+dh; TH+=(-TH)%16
    cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{cw}x{TH}','-r','24','-i','-','-vf',f'addroi=x=0:y={H+8}:w={dw*(2 if fine else 1)}:h={dh}:qoffset=-1/4,scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p','-c:v','libx264','-preset',preset,'-crf',str(crf),'-bf','0','-g',str(gop),'-keyint_min',str(gop),'-sc_threshold','0','-refs','2','-profile:v','high','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv','-x264-params','colorprim=bt709:transfer=iec61966-2-1:colormatrix=bt709:aq-mode=3:aq-strength=.9:deblock=-1,-1','-movflags','+faststart','-an',*extra,out]
    DUMP=os.environ.get('DUMP')   # the same frames, kept whole, for other formats
    if DUMP: out=os.path.join(DUMP,os.path.basename(out)[:-4]+'.mkv'); cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{cw}x{TH}','-r','24','-i','-','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-g','1','-an',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def one(f):
        x,m=F.load(src(f)); m=mm if mm is not None else m
        if lay: x,m=lay(f,x,m)
        y=look(f,x,m)
        if rain: m=no_drops(m,near,far)
        if fix: m=fix(f,m)
        if y.shape[1]!=W: y=cv2.resize(y,(W,H),interpolation=cv2.INTER_CUBIC if y.shape[1]<W else cv2.INTER_AREA)
        if crop:
            x0=at[f]; y=y[:,x0:x0+cw]
            if m is not None: q0=m.shape[1]/W; m=m[:,int(round(x0*q0)):int(round((x0+cw)*q0))]
        b=np.zeros((TH,cw,3),'uint8'); b[:H]=F.u8(np.clip(y,0,1),f+1000)
        if m is not None and fine: c,z=fine8(m,near,far,dw,dh,n0); b[H+8:H+8+dh,:dw]=c; b[H+8:H+8+dh,dw:2*dw]=z[...,None]
        elif m is not None: b[H+8:H+8+dh,:dw]=depth8(m,near,far,dw,dh,n0)[...,None]
        return b
    with ThreadPoolExecutor(2) as ex:
        for i in range(0,len(frames),4):
            for b in ex.map(one,frames[i:i+4]):
                if poster and i==0: cv2.imwrite(poster,b[:H,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,84]); poster=None
                p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait(); s=os.path.getsize(out); print(os.path.basename(out),len(frames),'frames',round(s/1e6,2),'MB',round(s/len(frames)/1e3,1),'KB each',flush=True); return dict(w=W,h=H,th=TH,dw=dw,dh=dh,dy=H+8,n0=n0,frames=list(frames),**(dict(fine=NF,fq=1) if fine else {}),**(dict(cw=cw,**({'crs':[[round(a,5),round(b,5)] for a,b in wins]} if callable(crop) else {'cr':[round(wins[0][0],6),round(wins[0][1],6)]})) if crop else {}))
