# pictures -> bytes: ten bit AV1 for light and film, whole steps for distance
import numpy as np,subprocess,struct,zlib,os,tempfile,cv2
K=600.;LG=15.230
def E(x): return (np.log2(1+K*np.maximum(np.nan_to_num(x,nan=0,posinf=60,neginf=0),0))/LG).astype(np.float32)
def yuv(e):
    """e: display or log values 0..1, h w 3 -> three planes of ten bits, full range"""
    R,G,B=e[...,0],e[...,1],e[...,2]; Y=.2126*R+.7152*G+.0722*B; b=(B-Y)/1.8556; r=(R-Y)/1.5748; h,w=Y.shape; hf=lambda p:cv2.resize(p,(w//2,h//2),interpolation=cv2.INTER_AREA); q=lambda p,o:np.clip(np.rint(p*1023+o),0,1023).astype('<u2'); return q(Y,0),q(hf(b),512),q(hf(r),512)
def mono(y): h,w=y.shape; c=np.full((h//2,w//2),512,'<u2'); return np.clip(np.rint(y*1023),0,1023).astype('<u2'),c,c
def av1(frames,crf,gop=1,cpu=4,still=False,extra=()):
    h,w=frames[0][0].shape; t=tempfile.mktemp('.ivf'); a=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','yuv420p10le','-s','%dx%d'%(w,h),'-r','24','-color_range','pc','-i','-','-c:v','libaom-av1','-crf',str(crf),'-b:v','0','-cpu-used',str(cpu),'-row-mt','1','-tiles','2x1' if w>1000 else '1x1','-threads','2','-color_range','pc','-pix_fmt','yuv420p10le']
    a+=['-still-picture','1'] if still else ['-g',str(gop),'-keyint_min',str(gop),'-lag-in-frames','19' if gop>4 else '0','-aom-params','sb-size=64:enable-fwd-kf=0'+''.join(':'+x for x in extra)]
    p=subprocess.run(a+['-f','ivf',t],input=b''.join(q.tobytes() for f in frames for q in f),capture_output=True); 
    if p.returncode: raise RuntimeError(p.stderr.decode()[-800:])
    d=open(t,'rb').read(); os.remove(t); o=32; F=[]
    while o<len(d): n,=struct.unpack('<I',d[o:o+4]); F.append(d[o+12:o+12+n]); o+=12+n
    assert len(F)==len(frames),(len(F),len(frames)); return F
def far(z,bits=14):
    """distance as 1/z, told from three neighbours"""
    z=np.maximum(z,1e-3); zn=float(z.min()); q=np.rint(zn/z*((1<<bits)-1)).astype(np.int64); p=np.zeros_like(q); p[:,1:]+=q[:,:-1]; p[1:,:]+=q[:-1,:]; p[1:,1:]-=q[:-1,:-1]; r=((q-p+32768)&65535)-32768; g=((r<<1)^(r>>63))&65535; b=(g>>8).astype(np.uint8).tobytes()+(g&255).astype(np.uint8).tobytes(); c=zlib.compressobj(9,zlib.DEFLATED,-15,9); return c.compress(b)+c.flush(),zn
