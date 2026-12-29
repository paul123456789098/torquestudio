# developed frames -> one packed reel: AV1 pictures the browser opens one by one, how things move between neighbours, a strip of small pictures, a strip of distances
# python3 encode.py A src_dir [--crf 27 --key 8 --w 1280] ; writes out/film/A.reel
import sys,os,json,struct,subprocess,numpy as np,cv2,glob,io,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import grade
from PIL import Image
OUT=os.environ.get('UMBRA_OUT','/home/claude/umbra/out/film/'); os.makedirs(OUT,exist_ok=True); TMP='/tmp/enc/'; os.makedirs(TMP,exist_ok=True)
LOOK=dict(A=dict(e=1.05,mist=.007),B=dict(e=1.1),C=dict(e=.82),D=dict(e=.92),E=dict(e=1.05,vig=0.),F=dict(e=1.),H=dict(e=1.05),G=dict(e=1.),Z=dict(e=.74,mist=.007))
# a black flag in front of the lamps where the words stand
FADEU=[1.]
FA=[0.]
FLAG=dict(A=lambda x,y: 1-np.maximum(.97*(1-grade_ss(.24,.44,x))*(1-grade_ss(.58,.74,y)),FA[0]*.93*(1-grade_ss(.27,.43,x))*grade_ss(.46,.66,y)),B=lambda x,y: 1-.95*grade_ss(.60,.74,x),C=lambda x,y: 1-.85*(1-grade_ss(.18,.34,x)),H=lambda x,y: 1-.98*grade_ss(.55,.69,x)*FADEU[0],Z=lambda x,y: 1-np.maximum(.975*(1-grade_ss(.635,.725,x-.09*(1-grade_ss(.21,.29,y))))*(1-grade_ss(.46,.60,y)),(.93+.066*grade_ss(.50,.70,x))*grade_ss(.58,.74,y+.085*grade_ss(.56,.72,x))))
def developed(shot,f,**k):
    o=dict(LOOK.get(shot[0],{})); o.update(k); e=o.pop('e',1.)
    if shot[0] in FLAG: h,w=f.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); k=np.clip(1-FLAG[shot[0]](x/w,y/h),0,1).astype(np.float32); L=(f*[.25,.6,.15]).sum(-1).astype(np.float32); f=f*(1-k*(1-1/(1+L/(.016 if shot[0]=='H' else .04))))[...,None]
    if shot[0]=='Z': h,w=f.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); x/=w; y/=h; f=f*(1-grade_ss(.54,.78,y)*(.45*(1-grade_ss(.10,.48,x))+.86*grade_ss(.44,.74,x)))[...,None]
    return grade.film(f,e,grain=0,**o)
def sources(shot,src): return [(int(os.path.basename(f)[len(shot)+1:-4]),f) for f in sorted(glob.glob(f'{src}/{shot}_*.exr'))]
def ivf(path):
    b=open(path,'rb').read(); p=struct.unpack('<H',b[6:8])[0]; r=[]
    while p<len(b): n=struct.unpack('<I',b[p:p+4])[0]; r.append(b[p+12:p+12+n]); p+=12+n
    return r
LAST=[None]
def worst(path,w,h,tiles):
    """open the reel again and find the block that came out worst in every picture; tiles: the same pictures before packing, 16 times smaller, grey"""
    q=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-i',path,'-vf','scale=in_range=full:out_range=full,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); r=[]
    for t in tiles: b=np.frombuffer(q.stdout.read(w*h),np.uint8).reshape(h,w).astype(np.float32); d=np.abs(cv2.resize(b,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA)-t); r.append(float(d.max()))
    q.kill(); return r
def av1(frames,w,h,crf,key,name,gray=False,preset=3):
    """frames: iterator of float pictures 0..1"""
    p=TMP+name+'.ivf'; c=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','gray16le' if gray else 'rgb48le','-s',f'{w}x{h}','-r','24','-i','-','-vf','scale=in_range=full:out_range=full:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p10le','-c:v','libsvtav1','-preset',str(preset),'-crf',str(crf),'-g',str(key),'-svtav1-params',f'keyint={key}:irefresh-type=2:scd=0:enable-overlays=0:pred-struct=2:tune=0:color-range=1:color-primaries=1:transfer-characteristics=13:matrix-coefficients=1','-color_range','pc','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-f','ivf',p]
    q=subprocess.Popen(c,stdin=subprocess.PIPE,stderr=open(TMP+name+'.log','w'))
    for f in frames: q.stdin.write((np.clip(f,0,1)*65535+.5).astype('<u2').tobytes())
    q.stdin.close(); assert q.wait()==0,open(TMP+name+'.log').read(); LAST[0]=p; return ivf(p)
def pack(name,head,blobs):
    off=0; out=[]
    for k,v in blobs.items():
        if isinstance(v,list): head[k]=[]
        for x in (v if isinstance(v,list) else [v]):
            if isinstance(v,list): head[k].append([off,len(x)])
            else: head[k]=[off,len(x)]
            off+=len(x); out.append(x)
    j=json.dumps(head,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(OUT+name+'.reel','wb').write(struct.pack('<I',len(j))+j+b''.join(out))
    print(name,head['n'],'frames',f"{head['w']}x{head['h']}",'KB',os.path.getsize(OUT+name+'.reel')>>10,{k:sum(len(x) for x in (v if isinstance(v,list) else [v]))>>10 for k,v in blobs.items()},flush=True)
def avif(a,q): b=io.BytesIO(); Image.fromarray(a).save(b,'AVIF',quality=q,subsampling='4:2:0',speed=4); return b.getvalue()
def strip(ims,cols):
    h,w=ims[0].shape[:2]; r=-(-len(ims)//cols); s=np.zeros((r*h,cols*w)+ims[0].shape[2:],ims[0].dtype)
    for i,m in enumerate(ims): s[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=m
    return s
def grade_ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def zmap(z,near,far): return np.clip((1/np.clip(z,near,far)-1/far)/(1/near-1/far),0,1)
def dis(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(12); d.setPatchStride(4); d.setGradientDescentIterations(40); d.setVariationalRefinementIterations(8); return d.calc(a,b,None)
def lum(c): g=(np.clip(c,0,1)*[.3,.55,.15]).sum(-1); return (np.clip(g**.8,0,1)*255+.5).astype(np.uint8)
def warp(im,fl): h,w=fl.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); return cv2.remap(im,X+fl[...,0],Y+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
GW,NEAR,FAR=533,8.6,430.
def solid(Z,i):
    """distances of picture i of the flight, simplified to what the eye can check: the shoe with its true shape and edge, the road and the lamps behind"""
    from between import cam,LENS
    H,W=Z.shape; f=LENS/36*W; q=cv2.medianBlur(1/np.minimum(Z,FAR).astype(np.float32),5); Y,X=np.mgrid[0:H,0:W].astype(np.float32); p,R=cam(i); c=np.stack([(X-W/2+.5)/f/q,-(Y-H/2+.5)/f/q,-1/q],-1); hgt=(c@R.T)[...,2]+p[2]; near=q>1/17.
    ray=np.stack([Y[:,0]*0,-(Y[:,0]-H/2+.5)/f,Y[:,0]*0-1],-1)@R.T; t=np.where(ray[:,2]<-1e-4,-p[2]/np.minimum(ray[:,2],-1e-4),FAR); t=np.clip(t,1,FAR); k=grade_ss(14.,19.,t); bg=np.repeat((1/t*(1-k)+k/FAR)[:,None],W,1).astype(np.float32)
    o=bg
    shoe=(near&(hgt>=2.3)).astype(np.uint8); shoe=cv2.morphologyEx(shoe,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,L,st,_=cv2.connectedComponentsWithStats(shoe); big=L==(1+np.argmax(st[1:,4])); qs=cv2.dilate(np.where(big,q,0).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); o=np.where(qs>0,qs,o)
    gh=int(round(GW*H/W/2)*2); o=o[np.clip(((np.arange(gh)+.5)*H/gh).astype(int),0,H-1)][:,np.clip(((np.arange(GW)+.5)*W/GW).astype(int),0,W-1)]; return np.clip((o-1/FAR)/(1/NEAR-1/FAR),0,1)
def reel(shot,src,crf=27,key=8,w=None,sw=240,hook=None,flow='dis',fw=320,ids=None,name=None,loop=False):
    S=sources(shot,src); S=[s for s in S if ids is None or s[0] in ids]; S=S+S[:1] if loop else S; f0=grade.load(S[0][1]); H,W=f0.shape[:2]; w=int(w or W)//2*2; h=int(round(H*w/W/2))*2; sh=int(round(sw*h/w/2)*2); fh=int(round(fw*h/w/2)*2); sm=[];zs=[];L=[]
    Z=[grade.depth(f) for _,f in S[::max(1,len(S)//8)]]; med=np.concatenate([z[z<1e4].ravel()[::97] for z in Z]) if any((z<1e4).any() for z in Z) else np.array([1.,10.]); near=float(np.percentile(med,.5)); far=float(max(np.percentile(med,97),near*6))
    tiles=[]
    def gen():
        for k,(i,f) in enumerate(S):
            im=grade.load(f); im=hook(im,k) if hook else im; FADEU[0]=1-grade_ss(.50,.74,k/max(1,len(S)-1)); FA[0]=float(grade_ss(28.4,33.5,k)) if shot=='A' and len(S)>40 else 0.; c=developed(shot,im)
            if c.shape[1]!=w or c.shape[0]!=h: c=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA if c.shape[1]>w else cv2.INTER_LANCZOS4)
            sm.append((np.clip(cv2.resize(c,(sw,sh),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)); z=zmap(grade.depth(f),near,far); zs.append((cv2.resize(cv2.medianBlur(z.astype(np.float32),5),(sw,sh),interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8)); L.append(lum(c)) if flow else None; tiles.append(cv2.resize((np.clip(c,0,1)*[.2126,.7152,.0722]).sum(-1).astype(np.float32)*255,(w//16,h//16),interpolation=cv2.INTER_AREA)); yield c
    fr=av1(gen(),w,h,crf,key,shot); bad=worst(LAST[0],w,h,tiles); print('worst block',round(max(bad),1),'in picture',int(np.argmax(bad)),'median',round(float(np.median(bad)),1)); assert len(fr)==len(S),(len(fr),len(S)); cols=min(max(1,4096//sw),16); hd=dict(n=len(S),ids=[i for i,_ in S],w=w,h=h,key=key,codec='av01.0.08M.10',sw=sw,sh=sh,cols=cols,near=near,far=far); bl=dict(f=fr)
    if flow and len(S)>1:
        def pair(a,b):
            g=dis(a,b)
            if flow!='plane': return g
            h_,w_=a.shape; ys,xs=np.mgrid[12:h_-12:14,12:w_-12:14]; p=np.stack([xs,ys],-1).reshape(-1,2).astype(np.float32); d=g[ys,xs].reshape(-1,2); M,_=cv2.findHomography(p,p+d,cv2.RANSAC,1.2,maxIters=6000,confidence=.999); Y,X=np.mgrid[0:h_,0:w_].astype(np.float32); t=M[2,0]*X+M[2,1]*Y+M[2,2]; return np.stack([(M[0,0]*X+M[0,1]*Y+M[0,2])/t-X,(M[1,0]*X+M[1,1]*Y+M[1,2])/t-Y],-1).astype(np.float32) # one flat cloth that drifts; the lamp behind it is another matter
        q=[]
        for k in range(len(S)-1): q.append([cv2.resize(cv2.medianBlur(g,5),(fw,fh),interpolation=cv2.INTER_AREA)/w for g in (pair(L[k],L[k+1]),pair(L[k+1],L[k]))])
        fr_=float(min(.09,max(.004,np.percentile(np.abs(np.array(q)),99.9)*1.08))); fl=av1((np.clip(.5+np.vstack([np.hstack([a[...,0],a[...,1]]),np.hstack([b[...,0],b[...,1]])])/(2*fr_),0,1) for a,b in q),fw*2,fh*2,36,key,shot+'_flow',gray=True); hd.update(fw=fw*2,fh=fh*2,fr=round(fr_,5)); bl['m']=fl
    if shot=='E':
        dz=[solid(grade.depth(f),i) for i,f in S]; gh=dz[0].shape[0]; pad=[np.pad(d,((0,0),(0,1)),mode='edge') for d in dz]; dl=av1(pad,GW+1,gh,14,key,'E_depth',gray=True); hd.update(dw=GW+1,dh=gh,near=NEAR,far=FAR); bl['d']=dl
    bl['s']=avif(strip(sm,cols),52); bl['z']=avif(np.dstack([strip(zs,cols)]*3),62); pack(name or shot,hd,bl)
CRF=dict(A=27,B=29,C=28,D=27,E=29,F=30,G=26,H=36,Z=26,A1=30)
def make(shot,src,crf=None,key=8,w=None,**k):
    if shot=='F': # each picture holds every flash so far
        st={'s':None}
        def h(im,i): # a flash lights only a pool round the shoe
            m=np.where(im.max((0,2))>1e-5)[0]; W=im.shape[1]; x=np.arange(W); L=m.min() if len(m) else 0; R=m.max() if len(m) else W; c=(L+R)/2 if L>4 and R<W-5 else (R-.150*W if L<=4 else L+.150*W); q=1-grade_ss(.085,.142,np.abs(x-c)/W); im=im*q[None,:,None].astype(np.float32); st['s']=im.copy() if st['s'] is None else st['s']+im; return st['s']
        k=dict(hook=h,flow=None,**k)
    if shot=='G': # every box gets a little of its own lamp, so that all ten can be found in the dark
        S=sources(shot,src); rest=sum(grade.load(f) for i,f in S if i>0); k=dict(hook=lambda im,i: im+rest*.036 if i==0 else im,**k)
    if shot in 'DG': k=dict(flow=None,**k)
    if shot=='E': k=dict(flow=None,**k)
    if shot=='H': k=dict(flow='plane',**k)
    reel(shot,src,int(crf or CRF[shot]),int(key),w,**k)
if __name__=='__main__':
    a=sys.argv; o={a[i][2:]:float(a[i+1]) for i in range(3,len(a)-1,2)}; make(a[1],a[2],o.get('crf'),o.get('key',8),o.get('w'))
