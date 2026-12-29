"""frames -> reel. python3 encode.py shot [--src dir] [--w 2560] [--crf 30] [--gop 6]
colour: scene light with exposure, bloom, halation and lens colour error, written in a log curve as 10 bit av1. aux: inverse depth (and flow) in the luma of a small av1"""
import sys,os,json,glob,subprocess,struct,argparse,zlib,numpy as np,cv2
sys.path.insert(0,'/home/claude/film'); from grade import load
A_,M_=120.,8.
enc=lambda x:np.log2(1+A_*np.clip(x,0,M_))/np.log2(1+A_*M_)
WB=np.array([.95,1.,1.06],np.float32)
def light(L,ev=0.,bloom=1.,wb=WB,ca=.00055,clip=14.):
    L=np.nan_to_num(L.astype(np.float32),posinf=clip)*wb*np.float32(2**ev); L=np.clip(L,0,clip); h,w=L.shape[:2]; k=w/1920.
    hi=np.minimum(np.maximum(L-.9,0),10); s=cv2.resize(hi,(w//4,h//4),interpolation=cv2.INTER_AREA); b=0
    for r,a in ((3,.10),(10,.055),(30,.032),(80,.022),(170,.012)): b=b+a*cv2.GaussianBlur(s,(0,0),max(.3,r*k))
    red=cv2.GaussianBlur(s,(0,0),max(.3,5*k))*np.array([.06,.013,.002],np.float32); L=L+bloom*cv2.resize(b+red,(w,h),interpolation=cv2.INTER_LINEAR)
    if ca:
        for c,z in ((0,1+ca),(2,1-ca)): M=np.float32([[z,0,(1-z)*w/2],[0,z,(1-z)*h/2]]); L[...,c]=cv2.warpAffine(L[...,c],M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return np.maximum(L,0)
def ivf(b):
    n=[];o=32
    while o<len(b): z=struct.unpack_from('<I',b,o)[0]; n.append(b[o+12:o+12+z]); o+=12+z
    return n
def av1(gen,w,h,pix,crf,gop,preset=4,fmt='rgb48le',extra=''):
    vf='scale=out_color_matrix=bt709:out_range=limited:flags=accurate_rnd+full_chroma_int+bicubic,format=yuv420p10le' if fmt=='rgb48le' else 'format=yuv420p10le'; rg='tv' if fmt=='rgb48le' else 'pc'
    p=subprocess.Popen(['env','SVT_LOG=1','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt',fmt,'-s','%dx%d'%(w,h),'-r','24','-color_range','pc','-i','-','-vf',vf,'-c:v','libsvtav1','-preset',str(preset),'-crf',str(crf),'-g',str(gop),'-svtav1-params','tune=0:scd=0:enable-overlays=0:keyint=%d%s'%(gop,extra),'-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range',rg,'-f','ivf','/tmp/_e%d.ivf'%os.getpid()],stdin=subprocess.PIPE)
    for f in gen: p.stdin.write(f)
    p.stdin.close(); assert p.wait()==0; b=open('/tmp/_e%d.ivf'%os.getpid(),'rb').read(); return ivf(b)
def plane(k,w,h,y0):
    """inverse depth of the plane the lamp ring stands in: glow, ring and wall move as one"""
    m=np.array(k['m']).reshape(3,4); fx=k['mm']/36.; as_=16/9; u=(np.arange(w)+.5)/w; v=1-(np.arange(h)+.5)/h; X,Y=np.meshgrid((u-.5+k['sx'])/fx,(v-.5+k['sy']*as_)/(fx*as_)); d=m[1,0]*X+m[1,1]*Y-m[1,2]; return np.clip(d/(y0-m[1,3]),1e-4,None)
def near(j,w,h,bare=False):
    """depth of a key at the wanted size, the nearest of every block: from the sharp one if it was taken, else from what the frame left. j: path without ending"""
    p=j+'_b.npz' if bare else j+'_m.npz' if os.path.exists(j+'_m.npz') else j+'_z.npz'
    if os.path.exists(p):
        f=np.load(p); z,o=f['z'],f['id']; H,W=z.shape; q=W//w
        if q>1: B=z.reshape(h,q,w,q).transpose(0,2,1,3).reshape(h,w,-1); O=o.reshape(h,q,w,q).transpose(0,2,1,3).reshape(h,w,-1); i=B.argmin(-1)[...,None]; z=np.take_along_axis(B,i,-1)[...,0]; o=np.take_along_axis(O,i,-1)[...,0]
        return z,o,True
    f=np.load(j+'.npz'); z=f['z']; o=f['id'] if 'id' in f else np.zeros(z.shape,np.uint8)
    if z.shape!=(h,w): z=cv2.resize(z,(w,h),interpolation=cv2.INTER_NEAREST); o=cv2.resize(o,(w,h),interpolation=cv2.INTER_NEAREST)
    return z,o,False
def soft(k,z,w,top):
    """how far, in pixels of a picture w wide, the lens smears the outline of what stands at z"""
    A=k['mm']/(10.*k['fs']); return np.clip(A*np.abs(z-k['fd'])/z*k['mm']/36./k['fd']*w/2,0,top)
def swell(x,R,e,ID=None,ei=None):
    """the same as grow, every point with its own reach R; with numbers of objects a neighbour of another number counts from a smaller step ei"""
    q=np.round(np.clip(x,0,1)*4095)*32+(0 if ID is None else ID); q=q.astype(np.float32); b=q.copy()
    for r in range(1,int(np.ceil(R.max()))+1):
        m=np.where(R>=r-.5,q,-1.).astype(np.float32); b=np.maximum(b,cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))))
    v=np.floor(b/32); n=b-v*32; far=v>np.floor(q/32)+e*4095
    if ei: far|=(n!=ID)&(v>np.floor(q/32)+ei*4095)
    y=np.where(far,v/4095,x).astype(np.float32); return y,(None if ID is None else np.where(far,n,ID).astype(np.uint8))
def grow(x,F,r,e):
    """what stands in front reaches a little over its own outline: the outline itself is then drawn by the picture, not by the coarse depth"""
    if not r: return x,F
    b=x.copy(); G=None if F is None else [f.copy() for f in F]; O=sorted(((dx*dx+dy*dy,dx,dy) for dx in range(-r,r+1) for dy in range(-r,r+1) if 0<dx*dx+dy*dy<=r*r+.5)); h,w=x.shape
    for _,dx,dy in O:
        ys=slice(max(0,dy),h+min(0,dy)); xs=slice(max(0,dx),w+min(0,dx)); yd=slice(max(0,-dy),h+min(0,-dy)); xd=slice(max(0,-dx),w+min(0,-dx)); q=x[ys,xs]; m=(q>b[yd,xd]+1e-9)&(q>x[yd,xd]+e); b[yd,xd][m]=q[m]
        if G is not None:
            for g,f in zip(G,F): g[yd,xd][m]=f[ys,xs][m]
    return b,G
def reel(name,src,out,w,crf,gop,ev=0.,bloom=1.,auxcrf=20,flow=False,preset=4,sel=None,back=22.,edge=2,aw=640,reuse=None,leaf=False,lens=True,mask=False,every=1,bare=False):
    J=sorted(glob.glob(src+'/[0-9]*.json')); J=[j for j in J if not sel or int(os.path.basename(j)[:-5]) in sel]; K=[json.load(open(j)) for j in J]; h=w*9//16; evs=ev if callable(ev) else (lambda k,u:ev)
    def col():
        for j,k in zip(J,K):
            L=load(j[:-5]+'.exr'); L=L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1)
            if L.shape[1]!=w: L=cv2.resize(L.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC if L.shape[1]<w else cv2.INTER_AREA)
            e=enc(light(L,evs(k,k['u']),bloom)); yield (e*65535+.5).astype(np.uint16).tobytes()
    C=None
    if reuse and os.path.exists('%s/%s.json'%(reuse,name)):   # the colour is already there, only the depth is new
        o=json.load(open('%s/%s.json'%(reuse,name)))
        if o['w']==w and o['gop']==gop and [k['m'] for k in o['keys']]==[k['m'] for k in K]: b=open('%s/%s.bin'%(reuse,name),'rb').read(); q=np.cumsum([0]+o['c']); C=[b[q[i]:q[i+1]] for i in range(len(K))]
    C=C or av1(col(),w,h,None,crf,gop,preset); ah=aw*9//16; KA=K[::every]; Z=[near(j[:-5],aw,ah,bare) for j in J[::every]]; sharp=[q[2] for q in Z]; W=[1./np.clip(q[0],3.,400.) for q in Z]; W=[np.maximum(x,plane(k,x.shape[1],x.shape[0],back)) for x,k in zip(W,KA)] if back else W; lo=min(float(np.percentile(x,.05)) for x in W); hi=max(float(np.percentile(x,99.95)) for x in W)
    if flow:
        fl=[np.load(j[:-5]+'_f.npy') for j in J]; S=max(1e-4,max(float(np.abs(f[:4]).max()) for f in fl))*1.02; flow=dict(s=S,f=fl)
    IDS=[]
    def aux():
        for i,x in enumerate(W):
            x=x.astype(np.float32); x=x if sharp[i] else cv2.medianBlur(x,5); x=np.clip((x-lo)/(hi-lo),0,1)
            if back and lens and sharp[i] and not flow:
                R=(max(1,edge*aw//1280)+soft(KA[i],np.clip(Z[i][0],3.,400.),aw,14)).astype(np.float32); x,o=swell(x,R,.035,Z[i][1] if leaf else None); leaf and IDS.append(o); Y=(x*1023+.5).astype(np.uint16); yield Y.tobytes()+np.full((ah//2)*(aw//2)*2,512,np.uint16).tobytes(); continue
            if leaf: IDS.append(Z[i][1])
            FL=[cv2.resize(q,(aw,ah),interpolation=cv2.INTER_NEAREST) for q in flow['f'][i]] if flow else None; x,FL=grow(x,FL,(max(1,edge*aw//1280) if sharp[i] else edge) if back else 0,.035); P=[x]
            if flow: P+=[np.clip(.5+q/flow['s']*.5,0,1) for q in FL[:4]]+[FL[4]]
            Y=(np.vstack(P)*1023+.5).astype(np.uint16); H=Y.shape[0]; yield Y.tobytes()+np.full((H//2)*(aw//2)*2,512,np.uint16).tobytes()
    D=av1(aux(),aw,ah*(6 if flow else 1),None,auxcrf,gop,preset,'yuv420p10le'); assert len(C)==len(J) and len(D)==len(KA),(len(C),len(J),len(D))
    meta=dict(w=w,h=h,gop=gop,e=every,aw=aw,ah=ah,lo=lo,hi=hi,flow=round(flow['s'],6) if flow else 0,keys=[dict(u=round(k['u'],5),m=k['m'],mm=k['mm'],sx=k['sx'],sy=k['sy'],fd=k['fd'],**{q:k[q] for q in ('zc',) if q in k}) for k in K],c=[len(x) for x in C],a=[len(x) for x in D]); os.makedirs(out,exist_ok=True); X=[]
    if leaf:   # which leaf stands where, and how each of them goes
        for o in IDS: c=zlib.compressobj(9,zlib.DEFLATED,-15); X.append(c.compress(o.tobytes())+c.flush())
        meta['i']=[len(x) for x in X]; X.append(np.stack([np.load(j[:-5]+'_l.npy') for j in J]).astype('<f4').tobytes()); meta['leaf']=12
    if mask:   # what the page may colour: soft outlines, 16 steps, full size; 0 where there is nothing of it
        M=[]
        for j in J:
            p=j[:-5]+'_c.png'; M.append(b'')
            if os.path.exists(p): c=zlib.compressobj(9,zlib.DEFLATED,-15); M[-1]=c.compress(((cv2.imread(p,0).astype(np.int32)*15+127)//255*17).astype(np.uint8).tobytes())+c.flush()
        meta['v']=[len(x) for x in M]; X+=M
    open(out+'/%s.bin'%name,'wb').write(b''.join(C)+b''.join(D)+b''.join(X)); json.dump(meta,open(out+'/%s.json'%name,'w'),separators=(',',':')); print(name,len(C),'keys colour %.0f KB (%.1f each) aux %.0f KB'%(sum(meta['c'])/1024,sum(meta['c'])/1024/len(C),sum(meta['a'])/1024),'more %.0f KB'%(sum(len(x) for x in X)/1024) if X else '')
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('name'); a.add_argument('--src',default=''); a.add_argument('--out',default='/home/claude/vera/reel'); a.add_argument('--w',type=int,default=2560); a.add_argument('--crf',type=int,default=30); a.add_argument('--gop',type=int,default=6); a.add_argument('--ev',type=float,default=0.); a.add_argument('--preset',type=int,default=4); a=a.parse_args(); reel(a.name,a.src or '/home/claude/film/frames/final/'+a.name,a.out,a.w,a.crf,a.gop,a.ev,preset=a.preset)
