"""python3.13 t/enc2.py : tries encoder settings on one group of frames. args: take first count x,y,w,h then settings 'old|new:preset:crf:params' ..."""
import sys,os,glob,subprocess,struct,time,numpy as np,cv2; sys.path.insert(0,'/home/claude/film'); from encode import light,enc,A_,M_,ivf; from grade import load
NEW='/tmp/pyenc/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2'; n,a,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); x,y,w,h=[int(q) for q in sys.argv[4].split(',')]
raw='/tmp/_raw_%s_%d_%d.rgb'%(n,a,c); W,H=2560,1440; J=sorted(glob.glob('/tmp/fin/%s/[0-9]*.json'%n))[a:a+c]
if not os.path.exists(raw):
    with open(raw,'wb') as f:
        for j in J:
            L=load(j[:-5]+'.exr'); L=L['RGB'] if 'RGB' in L else np.stack([L[q] for q in 'RGB'],-1); L=L if L.shape[1]==W else cv2.resize(L.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); f.write((enc(light(L))*65535+.5).astype(np.uint16).tobytes())
dec=lambda e:(np.exp2(e*np.log2(1+A_*M_))-1)/A_; add=n=='lamps'
S=np.fromfile(raw,np.uint16).reshape(-1,H,W,3); T=lambda F:(np.clip(1-np.exp(-(sum(dec(f[y:y+h,x:x+w].astype(np.float32)/65535) for f in F) if add else dec(F[-1][y:y+h,x:x+w].astype(np.float32)/65535))*1.5),0,1)**(1/2.2)*255)
ref=T(S); rows=[ref]; hp=lambda i:i-cv2.GaussianBlur(i,(0,0),2.2)
for s in sys.argv[5:]:
    cs=1.
    if s[0]=='c': cs=float(s[1:s.index('/')]); s0=s; s=s[s.index('/')+1:]
    v,pre,crf,par=(s.split(':',3)+[''])[:4]; src=raw
    if cs!=1.:
        src='/tmp/_rawc.rgb'; Y=S.astype(np.float32); l=(Y@np.array([.2126,.7152,.0722],np.float32))[...,None]; q=l+(Y-l)*cs; print('   clipped %.3f%%'%(100*np.mean((q<0)|(q>65535)))); np.clip(q+.5,0,65535).astype(np.uint16).tofile(src)
    f=NEW if v=='new' else 'ffmpeg'; out='/tmp/_t.ivf'; t=time.time()
    r=subprocess.run([f,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s','%dx%d'%(W,H),'-r','24','-color_range','pc','-i',src,'-vf','scale=out_color_matrix=bt709:out_range=limited:flags=accurate_rnd+full_chroma_int+bicubic,format=yuv420p10le','-c:v','libsvtav1','-preset',pre,'-crf',crf,'-g',str(c),'-svtav1-params',par or 'tune=0:scd=0:enable-overlays=0:keyint=%d'%c,'-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv','-f','ivf',out],capture_output=True,text=True); t=time.time()-t
    if r.returncode: print(s,'FAILED',r.stderr[-300:]); continue
    d=subprocess.run(['ffmpeg','-v','error','-i',out,'-vf','scale=in_color_matrix=bt709:in_range=limited:flags=accurate_rnd+full_chroma_int+bicubic,format=rgb48le','-f','rawvideo','-'],capture_output=True).stdout; D=np.frombuffer(d,np.uint16).reshape(-1,H,W,3)
    if cs!=1.: Y=D.astype(np.float32); l=(Y@np.array([.2126,.7152,.0722],np.float32))[...,None]; D=np.clip(l+(Y-l)/cs,0,65535)
    o=T(D); z=[len(q) for q in ivf(open(out,'rb').read())]
    e=hp(ref).std(); k=hp(o).std(); bl=lambda i:cv2.GaussianBlur(i,(0,0),6); cd=bl(o)-bl(ref); cd=cd-cd.mean(-1,keepdims=True); hue=np.abs(cd).max(-1); print('%-60s %6.0f KB  psnr %.2f  fine detail kept %.0f%%  corr %.3f  hue off mean %.2f max %.2f  %.0fs'%((('c%.1f/'%cs if cs!=1. else '')+s)[:60],sum(z)/1024,10*np.log10(255**2/np.mean((ref-o)**2)),100*k/e,np.corrcoef(hp(ref).ravel(),hp(o).ravel())[0,1],hue.mean(),hue.max(),t)); rows.append(o)
cv2.imwrite('look/enc2.png',np.hstack([np.hstack([q,np.zeros((h,4,3))]) for q in rows]).astype(np.uint8)[...,::-1])
