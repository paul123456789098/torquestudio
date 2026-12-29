#!/usr/bin/env python3
# frames -> one reel file: small pictures, the way everything moves between them, camera numbers
import sys,os,glob,json,struct,zlib,io,time; sys.path.insert(0,'/home/claude/work/film')
from look import *; from comp import loada; from light import opened,behind; from clean import clean,dots,lacquer; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
W0,H0=1920,1050
LOOK=dict(ev=.35,vig=0,shadow=(0,0,0),ca=0)
def one(a):
    """print one frame: colour over black, coverage under it"""
    src,alpha,w,h,q,cache,look=a; mt=not isinstance(alpha,(bool,int)); key=f'{cache}/{os.path.basename(os.path.dirname(src))}_{os.path.basename(src)[:-4]}_{w}_{q}'+('_m' if mt else '')
    if os.path.exists(key+'.avif') and os.path.getmtime(key+'.avif')>os.path.getmtime(src) and os.path.exists(key+'.g.png'): return key
    if mt: c,al=load(src),alpha.astype(np.float32)/255
    elif alpha: c,al=clean(*loada(src)); c=dots(c,al)
    else: c,al=load(src),None
    c=lacquer(np.asarray(c,np.float32))
    lk=dict(look); op=lk.pop('open',None); vd=lk.pop('void',0.); jr=lk.pop('jar',None); jr=None if jr is None else jr.astype(np.float32)/255; 
    cl=lk.pop('calm',None)
    if cl is not None: # the plaster of the wall is quieter: small streaks go, the figures of light and the outlines stay
        g=np.log2(np.maximum(c,0)+.004); r_=max(4,round(min(c.shape[:2])*.012)); b_=np.dstack([cv2.ximgproc.guidedFilter(g[...,i],g[...,i],r_,.045) for i in range(3)]); y_=np.linspace(0,1,c.shape[0],dtype=np.float32)[:,None,None]; w_=np.clip((cl[0]-y_)/.02,0,1); x_=np.linspace(0,1,c.shape[1],dtype=np.float32)[None,:,None]; e_=.012; j_=np.clip((x_-cl[1])/e_,0,1)*np.clip((cl[2]-x_)/e_,0,1)*np.clip((y_-cl[3])/(e_*c.shape[1]/c.shape[0]),0,1); k_=min(c.shape[:2])*.0052; c=c*(1-w_*(.9-.25*j_))+(np.exp2(cv2.GaussianBlur(b_,(0,0),k_)*(1-j_)+b_*j_)-.004)*w_*(.9-.25*j_); c=c.astype(np.float32)
    if op is not None: c=opened(c,jar=jr,**op)
    sp=lk.pop('spot',None)
    if sp is not None: H_,W_=c.shape[:2]; X_=(np.linspace(0,1,W_,dtype=np.float32)[None,:]-sp[0])*W_/H_/sp[2]; Y_=(np.linspace(0,1,H_,dtype=np.float32)[:,None]-sp[1])/sp[2]; c=c*(1+sp[3]*np.exp(-X_*X_-Y_*Y_)[...,None]*np.array([1.22,1.,.74],np.float32))
    tg=lk.pop('tag',None); p=film(c,**{**LOOK,**lk}); p=behind(p,vd,jr) if vd>.002 else p
    if tg is not None: import grade; m=(grade.tag(tg[0],tg[1],p.shape[1],p.shape[0])*tg[2])[...,None]; b0=behind(np.zeros_like(p),vd); p=p*(1-m)+b0*m; m=((1-grade.alone(tg[0],tg[1],p.shape[1],p.shape[0]))*tg[3])[...,None]; p=p*(1-m)+b0*m

    if p.shape[1]!=w: p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA if p.shape[1]>w else cv2.INTER_CUBIC)
    o=(np.clip(p,0,1)*255+.5).astype(np.uint8); g=p.mean(-1)
    if al is not None:
        al=al if mt else cv2.bilateralFilter(al.astype(np.float32),5,.12,1.6); h2,w2=h//2,w//2; am=(np.clip(cv2.resize(al,(w2,h2),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8); st=np.zeros((h2,w,3),np.uint8); st[:,:w2]=am[...,None]; o=np.vstack([o,st]); g=g+.10*(1-cv2.resize(al,(g.shape[1],g.shape[0])))*.5*(not mt)
    b=io.BytesIO(); Image.fromarray(o).save(b,'AVIF',quality=q,speed=6,subsampling='4:2:0'); open(key+'.avif','wb').write(b.getvalue()); cv2.imwrite(key+'.g.png',(np.clip(cv2.resize(g,(480,round(480*h/w)),interpolation=cv2.INTER_AREA),0,1)**.8*255).astype(np.uint8)); return key
def flows(gs,fw=120,loop=False):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setVariationalRefinementIterations(6); H,W=gs[0].shape; fh=round(fw*H/W); out=[];sc=[]
    for i in range(len(gs)-(0 if loop else 1)):
        a,b=gs[i],gs[(i+1)%len(gs)]; f=d.calc(a,b,None); r=d.calc(b,a,None); m=(f-r)*.5; m=np.dstack([cv2.medianBlur(m[...,0].copy(),5),cv2.medianBlur(m[...,1].copy(),5)]); m=cv2.resize(m,(fw,fh),interpolation=cv2.INTER_AREA)/np.array([W,H],np.float32); k=float(np.abs(m).max())+1e-6; out.append(np.round(m/k*127).astype(np.int8)); sc.append(round(k,6))
    return out,sc,fw,fh
def geo(p,n):
    """motion that was computed from the set; small numbers keep their precision, a few wild ones are cut. Third channel: which of the two frames shows the place"""
    a=np.load(p)['f'].astype(np.float32); assert len(a) in (n-1,n),(p,len(a),n); out=[];sc=[]
    for m in a:
        k=float(np.percentile(np.abs(m[...,:2]),99.6))*1.25+1e-5; o=[np.round(np.clip(m[...,:2]/k,-1,1)*127)]
        if m.shape[2]>2: o.append(np.round(np.clip(m[...,2:],-1,1)*15)*8)
        out.append(np.concatenate(o,2).astype(np.int8)); sc.append(round(k,6))
    return out,sc,a.shape[2],a.shape[1]
def pack(name,srcs,alpha,out,w=W0,h=H0,q=52,look={},meta={},loop=False,cache='/home/claude/work/film/out/cache3',gflow=None,matte=None):
    os.makedirs(cache,exist_ok=True); T=time.time()
    with ProcessPoolExecutor(2) as ex: keys=list(ex.map(one,[(s,alpha if matte is None else matte['a'][i],w,h,q,cache,look[i] if isinstance(look,list) else look) for i,s in enumerate(srcs)]))
    fr=[open(k+'.avif','rb').read() for k in keys]; gs=[cv2.imread(k+'.g.png',0) for k in keys]
    hd=dict(n=len(fr),w=w,h=h,a=2 if matte is not None else int(alpha),loop=int(loop),**meta)
    if matte is not None: hd['wm']=[[float('%.6g'%x) for x in m.ravel()] for m in matte['m']]
    off=0; hd['f']=[]
    for b in fr: hd['f'].append([off,len(b)]); off+=len(b)
    tail=b''
    if len(gs)>1 and gflow!='no':
        F,sc,fw,fh=geo(gflow,len(gs)) if gflow else flows(gs,loop=loop); d=np.stack(F); d=np.concatenate([d[:,:,:1],np.diff(d,axis=2)],2).astype(np.int8); z=zlib.compressobj(9,zlib.DEFLATED,-15); tail=z.compress(np.moveaxis(d,3,1).tobytes())+z.flush(); hd['fl']=dict(w=fw,h=fh,c=int(d.shape[3]),s=sc,o=off,l=len(tail))
    j=json.dumps(hd,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(out,'wb').write(struct.pack('<I',len(j))+j+b''.join(fr)+tail); print(name,len(fr),'frames',round(sum(map(len,fr))/len(fr)/1024,1),'KB each, flow',len(tail)>>10,'KB, reel',round(os.path.getsize(out)/1048576,2),'MB',round(time.time()-T,1),'s')
if __name__=='__main__': pass
