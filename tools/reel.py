"""Film lab: linear frames -> developed picture -> encoded reel the page can wind both ways.
reel.py NAME out.reel --dir frames --f 0:104 --ev -1 [--codec hevc|av1]
A reel is: u32 length of the json head, head, picture chunks, motion chunks. Every eighth frame stands on its own."""
import sys,os,json,struct,subprocess,argparse,numpy as np,cv2
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','blender','film')); import post
import OpenImageIO as oi
G=dict(contrast=1.10,tint=(.94,.985,1.07))
def rd(p): x=oi.ImageBuf(p).get_pixels(oi.FLOAT); return x
def glass(x,place,ca=.0008,vig=.22):
    """what the front lens does towards the edge of the plate: red and blue are drawn a hair apart, light falls off. place: (region of the plate, height/width of the plate)"""
    (l,t,rw,rh),asp=place; h,w=x.shape[:2]; j,i=np.mgrid[0:h,0:w].astype(np.float32); u=l+(i+.5)/w*rw-.5; v=(t+(j+.5)/h*rh-.5)*asp; r2=u*u+v*v; q=ca*4*r2*w/rw; y=x[...,:3].copy()
    for c,k in ((0,-1.),(2,1.)): y[...,c]=np.maximum(cv2.remap(x[...,c],i+u*q*k,j+v*q*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)
    return y*(1/(1+r2*vig)**2)[...,None]
def dev(p,ev,place=None,**k):
    x=rd(p); g=dict(G); g.update(k); y=post.develop(glass(x,place) if place else x[...,:3],ev=ev,raw=True,**g)
    if x.shape[2]==4: y=np.clip(y+(1-np.clip(x[...,3:],0,1)),0,1) # the picture is premultiplied: white paper goes under it
    return y
def split_hevc(b):
    """access units: each starts with a delimiter (nal 35)"""
    pos=[]; i=b.find(b'\0\0\1'); 
    while i>=0:
        if (b[i+3]>>1)&63==35: pos.append(i-1 if i and b[i-1]==0 else i)
        i=b.find(b'\0\0\1',i+3)
    pos.append(len(b)); return [b[a:c] for a,c in zip(pos[:-1],pos[1:])]
def split_avc(b):
    pos=[]; i=b.find(b'\0\0\1')
    while i>=0:
        if b[i+3]&31==9: pos.append(i-1 if i and b[i-1]==0 else i)
        i=b.find(b'\0\0\1',i+3)
    pos.append(len(b)); return [b[a:c] for a,c in zip(pos[:-1],pos[1:])]
def split_av1(b):
    out=[]; i=0; st=0
    while i<len(b):
        h=b[i]; t=(h>>3)&15; ext=(h>>2)&1; j=i+1+ext; sz=0; s=0
        while True:
            c=b[j]; j+=1; sz|=(c&127)<<s; s+=7
            if not c&128: break
        if t==2 and i>st: out.append(b[st:i]); st=i
        i=j+sz
    out.append(b[st:]); return out
def encode(frames,w,h,codec,crf,gop,ten=True,gray=False,preset=None):
    """frames: iterator of uint16 rgb (or gray) arrays"""
    pf='yuv420p10le' if ten else 'yuv420p'; inp='yuv420p10le' if gray else 'rgb48le' # numbers must come through untouched, so motion is handed over as ready luma
    if codec=='hevc': v=['-c:v','libx265','-preset',preset or 'slow','-pix_fmt',pf,'-x265-params',f'crf={crf}:keyint={gop}:min-keyint={gop}:bframes=0:scenecut=0:open-gop=0:repeat-headers=1:aud=1:info=0:log-level=error:aq-mode=3:rc-lookahead={gop}','-f','hevc']
    elif codec=='avc': v=['-c:v','libx264','-preset','medium','-pix_fmt','yuv420p','-x264-params',f'crf={crf}:keyint={gop}:min-keyint={gop}:bframes=0:scenecut=0:aud=1:repeat-headers=1:sei=0','-f','h264']
    else: v=['-c:v','libsvtav1','-preset',preset or '6','-crf',str(int(crf*1.45)),'-pix_fmt',pf,'-svtav1-params',f'keyint={gop}:pred-struct=1:tune=0:scd=0:lookahead=0','-f','obu']
    vf=[] if gray else ['-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int']; meta=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
    p=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt',inp,'-s',f'{w}x{h}','-r','30','-i','-',*vf,*meta,*v,'-'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    import threading; res=[]; t=threading.Thread(target=lambda:res.append(p.stdout.read())); t.start(); n=0
    for f in frames: p.stdin.write(f.tobytes()); n+=1
    p.stdin.close(); t.join(); p.wait(); u={'hevc':split_hevc,'avc':split_avc,'av1':split_av1}[codec](res[0]); assert len(u)==n,(len(u),n); return u
def luma(q): h,w=q.shape; return np.concatenate([(np.clip(q,0,1)*876+64+.5).astype('<u2').ravel(),np.full(h*w//2,512,'<u2')])
def even(a): return a[:a.shape[0]//2*2,:a.shape[1]//2*2]
CAL=16
CODEC={'hevc':'hev1.2.4.L153.B0','avc':'avc1.640033','av1':'av01.0.12M.10'}
def reel(out,files,evs,crf=22,gop=8,codec='hevc',flow=True,fcrf=14,meta=None,crop=None,scale=1.,grade={}):
    """files: exr paths in order; motion comes from the npz beside them"""
    a=even(dev(files[0],evs[0],**grade)); 
    if crop: a=even(a[crop[1]:crop[3],crop[0]:crop[2]])
    h,w=a.shape[:2]; W,H=(int(w*scale)//2*2,int(h*scale)//2*2)
    def pics():
        for p,e in zip(files,evs):
            y=dev(p,e,**grade); 
            if crop: y=y[crop[1]:crop[3],crop[0]:crop[2]]
            y=y[:h,:w]
            if scale!=1.: y=cv2.resize(y,(W,H),interpolation=cv2.INTER_AREA)
            yield (np.clip(y,0,1)*65535+.5).astype('<u2')
    pc=encode(pics(),W,H,codec,crf,gop); head=dict(w=W,h=H,n=len(files),gop=gop,codec=CODEC[codec],sz=[len(x) for x in pc]); fc=[]
    if flow:
        V=[np.load(p[:-4]+'.npz')['v'].astype(np.float32)/64 for p in files]
        if crop: V=[v[crop[1]//4:crop[3]//4,crop[0]//4:crop[2]//4] for v in V]
        S=max(2.,float(max(np.abs(v).max() for v in V))*1.02); fh,fw=V[0].shape[:2]; fh=fh//2*2; fw=fw//2*2
        def flows(): # four fields in one grey picture: to the next frame x, y above, to the previous one x, y below
            for v in V: # on the set the second pair is written as the way from the previous frame
                v=v[:fh,:fw]; q=np.concatenate([np.concatenate([v[...,0],v[...,1]],1),np.concatenate([-v[...,2],-v[...,3]],1)],0)/S; c=np.concatenate([np.full((CAL,fw),.1),np.full((CAL,fw),.9)],1); yield luma(np.concatenate([q*.5+.5,c],0)) # two known levels below, the page finds out from them what its decoder does to numbers
        fc=encode(flows(),fw*2,fh*2+CAL,codec,fcrf,gop,gray=True); head.update(fw=fw,fh=fh,cal=CAL,S=S*W/w/W,Sy=S*H/h/H,fsz=[len(x) for x in fc])
    if meta: head.update(meta)
    j=json.dumps(head,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(out,'wb').write(struct.pack('<I',len(j))+j+b''.join(pc)+b''.join(fc)); print(os.path.basename(out),f'{W}x{H}',len(files),'frames',round(sum(map(len,pc))/len(files)/1024,1),'KB picture',round(sum(map(len,fc))/len(files)/1024,1) if fc else 0,'KB motion, total',round(os.path.getsize(out)/1e6,2),'MB',flush=True); return head
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('out'); A('--dir'); A('--f'); A('--ev',type=float,default=-1.); A('--codec',default='hevc'); A('--crf',type=float,default=22); A('--flow',type=int,default=1); A('--fcrf',type=float,default=14); a=p.parse_args(); r=[int(x) for x in a.f.split(':')]; F=[f'{a.dir}/{i:04d}.exr' for i in range(*r)]; reel(a.out,F,[a.ev]*len(F),codec=a.codec,crf=a.crf,flow=bool(a.flow),fcrf=a.fcrf)
