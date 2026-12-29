# everything the page needs, in one file: sets as small meshes, frames as AVIF in a log curve, fields of light
import sys,os,json,zlib,io,math,pickle,numpy as np,cv2; sys.path[:0]=['/home/claude/og/film/lab','/home/claude/og/film/geo']
import exr,haze
from PIL import Image
F='/home/claude/og/film/'; SRC=[F+'final/',F+'mid/',F+'draft/']; OUT=F+'web/dev/assets.bin'; Q=int(os.environ.get('Q','60')); CACHE=F+'web/dev/cache/'; os.makedirs(CACHE,exist_ok=True)
D=bytearray(); ix={}
def put(k,b,**m):
    global D; D+=b'\0'*((-len(D))%4); ix[k]=dict(m,o=len(D),n=len(b)); D+=b
z=lambda a: zlib.compress(np.ascontiguousarray(a).tobytes(),9)
S0,LM=24.,16.
def enc(L): return np.log2(1+np.clip(L,0,LM)*S0)/np.log2(1+LM*S0)
def lum(c): return c@np.array([.2126,.7152,.0722],np.float32)
ALLK={q['name']:q['keys'] for q in json.load(open(F+'todo.json'))}
def rich(n):
    """a set takes its frames from one level only, once that level has at least every second of them (the last one belongs to it too)"""
    K=ALLK.get(n,[]); h=[[os.path.exists(s+n+'/'+k+'.done') for k in K] for s in SRC]
    for i in range(len(SRC)):
        g=[any(h[j][q] for j in range(i+1)) for q in range(len(K))]
        if K and len(K)>4 and n!='bay' and all(g[q] or (q>0 and q<len(K)-1 and g[q-1] and g[q+1]) for q in range(len(K))): return SRC[:i+1]
    return SRC
def find(n,k):
    for s in rich(n):
        if os.path.exists(s+n+'/'+k+'.done') and os.path.exists(s+n+'/'+k+'.exr'): return s+n+'/'+k
def avif(rgb,q,size=None):
    im=Image.fromarray((np.clip(rgb,0,1)*255+.5).astype(np.uint8)); im=im.resize(size,Image.LANCZOS) if size and size!=im.size else im; o=io.BytesIO(); im.save(o,'AVIF',quality=q,speed=4,subsampling='4:2:0'); return o.getvalue()
# a frame of light as one grey picture: how bright on top, below it how warm and how blue at half the size, with their contrast opened up. colour stays clean at any size of file
K2=8.
def planes(F):
    F=np.maximum(F,0).astype(np.float32); y=enc(lum(F)); H,W=y.shape; hh,hw=H//2,W//2; o=np.zeros((H+hh,W),np.float32); o[:H]=y
    for j,c in enumerate((0,2)): d=np.tanh(K2*(enc(F[...,c])-y))*.5+.5; o[H:,j*hw:(j+1)*hw]=cv2.resize(d,(hw,hh),interpolation=cv2.INTER_AREA)
    return o
def grey_(a,q): s=io.BytesIO(); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(s,'AVIF',quality=q,speed=int(os.environ.get('SP','6')),subsampling='4:0:0'); return s.getvalue()
def light(F,q,size=None): F=cv2.resize(F.astype(np.float32),size,interpolation=cv2.INTER_AREA) if size and size!=F.shape[1::-1] else F; F=F[:F.shape[0]//2*2,:F.shape[1]//2*2]; return grey_(planes(F),q)
HOLE=None
def skin(f,e,shape):
    """how light the sheet is at every pixel of a frame, and which part of the pixel is concrete"""
    q=e if 'ViewLayer.tex.R' in e else exr.read(f+'.t.exr') if os.path.exists(f+'.t.exr') else None
    if q is None: return None
    d=np.nan_to_num(np.stack([q['ViewLayer.tex.'+c] for c in 'RGB'],-1)).astype(np.float32); m=np.clip(np.nan_to_num(q['ViewLayer.con.X']),0,1).astype(np.float32)
    if d.shape[:2]!=shape[:2]: d=cv2.resize(d,shape[1::-1],interpolation=cv2.INTER_AREA); m=cv2.resize(m,shape[1::-1],interpolation=cv2.INTER_AREA)
    return np.maximum(d+(1-m)[...,None],.02),m
def key(name,n,k,q_=Q,w=None,exp=None,pas='Combined',raw=False,gain=1.):
    """one frame. returns meta: camera, exposure used for the code"""
    f=find(n,k)
    if not f: return None
    cf=CACHE+name.replace(':','_')+'_5_%s_%d_%s_%s_%d.npz'%(os.path.getmtime(f+'.exr'),q_,w,pas[:3],os.path.exists(f+'.t.exr'))
    if os.path.exists(cf): d=np.load(cf,allow_pickle=True); b=d['b'].tobytes(); m=json.loads(str(d['m']))
    else:
        e=exr.read(f+'.exr'); c=np.nan_to_num(exr.rgb(e,'Combined' if pas in('IND','INF') else pas)); M=np.load(f+'.npy'); al_=None
        if pas=='Combined':
            sk=skin(f,e,c.shape); al_=np.zeros(c.shape[:2],np.float32) if sk is None else sk[1]; c=c if sk is None else c/sk[0]
        if pas in('IND','INF'):
            al=np.nan_to_num(exr.rgb(e,'Diffuse Color')).astype(np.float32); a=(al.sum(-1)>1e-3).astype(np.float32); al=al+(1-a[...,None]); s_=c.shape[1]/480.; B=lambda x: cv2.GaussianBlur(x,(0,0),1.5*s_); c=B(c.astype(np.float32)*a[...,None])/np.maximum(B(al*a[...,None]),1e-3); c=cv2.bilateralFilter(c.astype(np.float32),0,.35*float(np.median(c)+1e-4),2.5*s_)
        if pas=='INF': # the wall without the letters: what lies in the openings is filled from the concrete round them
            global HOLE
            if HOLE is None:
                a,b=(exr.rgb(exr.read(find(q,'0.000')+'.exr'),'Normal') for q in('hall_a','hall_s')); HOLE=(np.abs(a-b).max(-1)>.08).astype(np.float32); HOLE=cv2.dilate(HOLE,np.ones((int(.016*HOLE.shape[1])|1,)*2))
            m_=1-(cv2.resize(HOLE,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA)>.01).astype(np.float32); s_=c.shape[1]/480.; m_=cv2.erode(m_,np.ones((int(3*s_)|1,)*2)); o_=c*m_[...,None]; w_=m_.copy(); x_=c.copy(); done=m_.copy()
            for r_ in(3,7,15,31,60):
                A_=cv2.GaussianBlur(o_,(0,0),r_*s_); W_=cv2.GaussianBlur(w_,(0,0),r_*s_); k_=(done<.5)&(W_>.12); x_[k_]=(A_/np.maximum(W_,1e-4)[...,None])[k_]; done[k_]=1
            B_=cv2.GaussianBlur(x_,(0,0),5*s_); f_=cv2.GaussianBlur(1-m_,(0,0),2*s_)[...,None]; c=x_*(1-f_)+B_*f_
        if raw=='n': v=c*.5+.5; g=1.
        else: l=lum(c); q=l[(l>1e-4)&(l<.9)]; xg=float(.20/np.exp(np.log(q).mean())) if q.size>99 else 1.; g=exp or float(np.clip(.20/np.exp(np.log(np.clip(l,1e-4,8)).mean()),.05,40.)); v=enc(c*g)
        H,W=c.shape[:2]; s=None if not w or w>=W else (w,round(w*H/W/2)*2); b=avif(v,q_,s) if raw else light(c*g,q_,s); mk=None if al_ is None or n!='bay' else grey_(cv2.resize(al_,(768,420),interpolation=cv2.INTER_AREA),50); m=dict(m=[round(float(x),5) for x in M[:3].ravel()],e=round(g,5),**({} if raw else dict(x=round(xg,4))),w=s[0] if s else W,h=s[1] if s else H,**({k:round(v,6) for k,v in json.load(open(f+'.json')).items()} if os.path.exists(f+'.json') else {})); np.savez(cf,b=np.frombuffer(b,np.uint8),m=json.dumps(m),k=np.frombuffer(mk or b'',np.uint8)); d=dict(k=np.frombuffer(mk or b'',np.uint8))
    put(name,b,**m)
    if n=='bay' and 'k' in d and len(d['k']): put('mask:'+k,d['k'].tobytes())
    return m
# ---- sets
IDS=dict(lw=1,reveal=2,floor=3,water=4,bw=5,fin=5,ceil=5,sl=6,sr=5,rib=7,drum=8,cap=5,sf=9,sfw=9,ceilw=5,fa=10,fas=10,bk=11,cf=9,rf=5,lw2=5,plate=12,stand=13,ledge=14)
MAT=dict(lw=('lw_tall',0,0,(1.16,1.15,1.13)),lw2=('lw_tall',0,0,(1,1,1)),bw=('bw',0,0,(1.16,1.15,1.13)),sr=('bw',0,0,(1,1,1)),fin=('fin',0,0,(1.16,1.15,1.13)),ceil=('ceil',0,0,(1,1,1)),reveal=('g8',0,0,(1,1,1)),cap=('g8',3,2,(1,1,1)),floor=('floor',0,0,(1.25,1.23,1.2)),sl=('sl',0,0,(1,1,1)),sf=('sf',0,0,(1,1,1)),sfw=('sfw',0,0,(1.6,1.58,1.54)),plate=('rib',0,0,(.9,.9,.9)),stand=('g8',0,0,(1,1,1)),ledge=('lg',2.6,-.355,(.80,.72,.63)),drum=('bw',0,0,(1.45,1.45,1.43)),fa=('fa',0,0,(1,1,1)),fas=('rib',0,0,(1,1,1)),bk=('bk',0,0,(1,1,1)),cf=('cf',0,0,(1,1,1)),rf=('sfw',0,0,(1,1,1)),rib=('rib',0,0,(1.5,1.5,1.48)),ribd=('rib',3,0,(.36,.33,.30)),ceilw=('ceil',0,0,(1.4,1.4,1.38)))
SHIP=json.load(open(F+'tex/ship/ship.json'))
def meshset(k,fn,skip=(),bay=False,add=()):
    G={}
    for src,only,ox in [(fn,None,(0,0,0))]+list(add):
        d=np.load(F+'geo/'+src)
        for i,q in enumerate(d['names']):
            nm,mt,sm,bv,hd=str(q).split('|')
            if nm in skip or (only and nm not in only): continue
            v=d['V%d'%i]+np.array(ox,np.float32); f=d['F%d'%i]; u=d['U%d'%i]; t=IDS.get(mt,5) if nm[:4]!='tray' else 12
            if nm[:9]=='ribbon_in': mt='ribd'
            if bay and nm[:-2] in('back','num','side','fl','cl'): t=100+int(nm[-2:])
            if bay and nm.endswith('_side') and nm[:4]=='back': t=100+int(nm[4:6])
            if only: t=13
            g=G.setdefault(mt,[[],[],[],[],0]); g[0].append(v); g[1].append(f.ravel()+g[4]); g[2].append(np.full(len(v),t)); g[3].append(u); g[4]+=len(v)
    A=np.concatenate([np.concatenate(g[0]) for g in G.values()]); lo,hi=A.min(0),A.max(0); VV=[];II=[];P_=[];n=0;ni=0
    for mt,g in G.items():
        V=np.concatenate(g[0]); I=np.concatenate(g[1]).astype(np.uint32); T_=np.concatenate(g[2]); U=np.concatenate(g[3]).astype(np.float64); ul,uh=U.min(0),U.max(0); us=np.maximum(uh-ul,1e-3)
        a=np.concatenate([np.round((V-lo)/(hi-lo)*65535).astype(np.uint16),T_[:,None].astype(np.uint16),np.round((U-ul)/us*65535).astype(np.uint16)],1); u,inv=np.unique(a,axis=0,return_inverse=True); I=inv.ravel()[I].astype(np.uint32); t=I.reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]; I=t.ravel()
        _,first=np.unique(I,return_index=True); order=I[np.sort(first)]; rm=np.empty(len(u),np.uint32); rm[order]=np.arange(len(order)); VV.append(u[order]); II.append(rm[I]+n); m=MAT.get(mt); p=dict(i=ni,n=len(I),ul=[round(float(x),5) for x in ul],us=[round(float(x),5) for x in us])
        if m: s=SHIP[m[0]]; p.update(s=m[0],o=[m[1],m[2]],c=[round(a_*b_,4) for a_,b_ in zip(s['mean'],m[3])])
        P_.append(p); n+=len(order); ni+=len(I)
    V=np.concatenate(VV); I=np.concatenate(II); dv=np.diff(V.astype(np.int32),axis=0,prepend=0).astype(np.int16).T; di=np.diff(I.astype(np.int64),prepend=0).astype(np.int32); b=z(dv)+b''; c=z(di)
    put('mesh:'+k,b+c,nv=len(V),ni=len(I),a=len(b),lo=[float(x) for x in lo],hi=[float(x) for x in hi],p=P_); print('mesh',k,len(V),len(I)//3,(len(b)+len(c))//1024,'KB',[(mt,len(g[0])) for mt,g in G.items()])
meshset('hall','hero_tall.npz')
_l=np.load
def solid(fn):
    d=dict(_l(fn)); nm=[str(x) for x in d['names']]; keep=[i for i,n in enumerate(nm) if n.split('|')[0] not in('letters','letters_side')]; o={}; o['names']=np.array([nm[i] for i in keep]+['solid|lw|0|0.0|'])
    for j,i in enumerate(keep): o['U%d'%j]=d['U%d'%i]; o['V%d'%j]=d['V%d'%i]; o['F%d'%j]=d['F%d'%i]
    j=len(keep); o['U%d'%j]=np.array([(0,0),(30,0),(30,17.4),(0,17.4)],np.float32); o['V%d'%j]=np.array([(-15,0,0),(15,0,0),(15,0,17.4),(-15,0,17.4)],np.float32); o['F%d'%j]=np.array([(0,1,2),(0,2,3)],np.int32); np.savez(F+'geo/hero_solid.npz',**o)
solid(F+'geo/hero_tall.npz'); meshset('hallS','hero_solid.npz'); meshset('slit','slit.npz',skip=('near',)); meshset('well','well.npz'); PJ=json.load(open(F+'web/src/paths.json')); _c=PJ['bay']['c'][16]; _n=PJ['lan']; meshset('court','court.npz',bay=True,add=[('lantern.npz',('stand','stand_side'),(_c[0]+_n[0],_n[1],_c[1]+_n[2]))]); meshset('lantern','lantern.npz',skip=('stand','stand_side'))
# the person in the hall: twelve frames of half a step, and standing
p=np.load(F+'geo/walk.npz')
for q in [str(i) for i in range(12)]+['s']:
    V,Fa=p['V_'+q],p['F_'+q]; lo,hi=V.min(0),V.max(0); vq=np.round((V-lo)/(hi-lo)*65535).astype(np.uint16)
    _,first=np.unique(Fa.ravel(),return_index=True); od=Fa.ravel()[np.sort(first)]; rm=np.zeros(len(V),np.int32); rm[od]=np.arange(len(od)); vq=vq[od]; I=rm[Fa.ravel()]
    put('mesh:w'+q,z(np.diff(vq.astype(np.int32),axis=0,prepend=0).astype(np.int16).T),nv=len(vq),lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],raw=1); put('mesh:w'+q+'I',z(np.diff(I.astype(np.int64),prepend=0).astype(np.int16)),ni=len(I))
# ---- fields
g=pickle.load(open(F+'geo/hero_tall.pkl','rb')); fl=haze.field(g,-15,0,15,17.4,.02); put('sdf:hall',z(np.clip(np.round((fl/.8+.5)*255),0,255).astype(np.uint8)),w=fl.shape[1],h=fl.shape[0],r=.8)
fl=np.load(F+'geo/lantern_sdf.npy'); put('sdf:lantern',z(np.clip(np.round((fl/.12*.5+.5)*255),0,255).astype(np.uint8)),w=fl.shape[2],h=fl.shape[1],d=6,r=.12)
# ---- sheets of concrete, bottom row first, in tiles that the browser opens side by side
SQ=int(os.environ.get('SQ','55'))
def sheet(k,q=SQ,tw=2048,th=1024):
    a=cv2.imread(F+'tex/ship/'+k+'.png',0)[::-1]; H,W=a.shape; o=b''; tl=[]; cf=CACHE+'sheet_%s_%d_%d.npz'%(k,q,os.path.getmtime(F+'tex/ship/'+k+'.png'))
    if os.path.exists(cf): d=np.load(cf); o=d['o'].tobytes(); tl=json.loads(str(d['t']))
    else:
        for y in range(0,H,th):
            for x in range(0,W,tw): p=a[y:y+th,x:x+tw]; s=io.BytesIO(); Image.fromarray(p.copy()).save(s,'AVIF',quality=q,speed=4,subsampling='4:0:0'); b=s.getvalue(); tl.append([x,y,p.shape[1],p.shape[0],len(o),len(b)]); o+=b
        np.savez(cf,o=np.frombuffer(o,np.uint8),t=json.dumps(tl))
    s=SHIP[k]; put('sheet:'+k,o,w=W,h=H,t=tl,**({} if k=='micro' else dict(W=s['W'],H=s['H'],u=s['u']))); return len(o)
print('sheets',{k:sheet(k)//1024 for k in list(SHIP)})
# ---- small pictures
def grey(name,a,q=60): im=Image.fromarray(a); o=io.BytesIO(); im.save(o,'AVIF',quality=q,speed=4); put(name,o.getvalue(),w=im.size[0],h=im.size[1])
a=cv2.imread(F+'tex/out/floor_w.png',0); grey('pud',cv2.cvtColor(cv2.resize(a,(640,1621),interpolation=cv2.INTER_AREA),cv2.COLOR_GRAY2RGB),50)
a=cv2.imread(F+'tex/out/g8_a.jpg')[300:1324,300:1324,::-1]; grey('tile',cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA).copy(),50)
import subprocess
if not os.path.exists(CACHE+'eve.npy'):
    open(CACHE+'eve.py','w').write("import bpy,numpy as np\ni=bpy.data.images.load('/home/claude/og/film/scans/EveningSkyHDRI022B_2K_HDR.exr'); W,H=i.size; np.save('%seve.npy',np.array(i.pixels[:],np.float32).reshape(H,W,-1)[...,:3])"%CACHE); subprocess.run(['python3.13',CACHE+'eve.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
a=np.load(CACHE+'eve.npy'); H,W=a.shape[:2]; a=a[H//2:]   # upper half, horizon first
# the photographed sky is small: enlarged, its edges are frayed again by fine noise. it is kept as a round map with the zenith in the middle, so it has neither a seam nor a pinch overhead
if not os.path.exists(CACHE+'eve6.npy'):
    sys.path.insert(0,F+'tex'); from conc import noise
    x=np.roll(a,-W//4,1).astype(np.float32); hh=x.shape[0]; N_=2048; K_=.985; c=((np.arange(N_)+.5)/N_*2-1).astype(np.float32)/K_; X,Y=np.meshgrid(c,-c); n=lambda s,sd,o: noise(N_,N_,s,s,sd,o,.62)
    X=X+.0052*n(56,3,5); Y=Y+.0052*n(56,4,5); r=np.hypot(X,Y); el=np.clip(1-r,0,1); u=np.mod(np.arctan2(X,Y)/(2*np.pi),1)
    q=np.concatenate([x[:,-8:],x,x[:,:8]],1); S=cv2.remap(q,(u*W-.5+8).astype(np.float32),np.clip(el*hh-.5,0,hh-1).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); S=np.maximum(S,1e-4)
    # the source itself is pulled out along the last degrees under the zenith: there it is smoothed round the ring
    l=lum(S); bl=cv2.GaussianBlur(l,(0,0),50); cl=np.clip((l/bl-1)*3+.35,0,1); S*=(1+cl*.10*n(80,7,6))[...,None]; np.save(CACHE+'eve6.npy',S.astype(np.float32))
x=np.load(CACHE+'eve6.npy'); g=.35; put('sky:eve',light(x*g,int(os.environ.get('SKQ','90'))),w=x.shape[1],h=x.shape[0],e=g,pad=.985)
# ---- frames
P0_=lambda pj: pj['bay']['c'][16][1]   # the floor of the room with the lamp
L=json.load(open(F+'todo.json')); film={}; FW=int(os.environ.get('FW','2560'))
for it in L:
    n=it['name']
    if n=='well_l': continue   # already in the frames of the well, see lab/letters.py
    if n in('hall_a','hall_s','bay16a'):
        key(n+':a',n,it['keys'][0],q_=Q,w=FW)
        if not find(n,it['keys'][0]): print('no',n)
    elif n=='court_o':
        f=find(n,'1.000')
        if f:
            key('court:o',n,'1.000',w=FW); d_=exr.read(f+'.exr'); t=np.clip(d_['ViewLayer.tau.X'],0,1).astype(np.float32); cv=np.clip(d_.get('ViewLayer.cov.X',(t>.05).astype(np.float32)),0,1).astype(np.float32); sz=(min(1920,t.shape[1]),min(1920,t.shape[1])*t.shape[0]//t.shape[1]//2*2)
            A_=t.copy(); W_=cv.copy(); out=np.where(cv>.6,t/np.maximum(cv,1e-3),0); ok=cv>.6
            for r_ in(1.5,4,12,40): g_=cv2.GaussianBlur(A_,(0,0),r_*t.shape[1]/1280)/np.maximum(cv2.GaussianBlur(W_,(0,0),r_*t.shape[1]/1280),1e-4); w_=cv2.GaussianBlur(W_,(0,0),r_*t.shape[1]/1280)>.02; k_=(~ok)&w_; out[k_]=g_[k_]; ok|=k_
            sk_=skin(f,d_,t.shape); q3=np.stack([out,cv,np.zeros_like(cv) if sk_ is None else sk_[1]],-1); im=Image.fromarray((np.clip(cv2.resize(q3.astype(np.float32),sz,interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)); o_=io.BytesIO(); im.save(o_,'AVIF',quality=78,speed=4,subsampling='4:4:4'); put('court:t',o_.getvalue(),w=sz[0],h=sz[1])
    elif n[:6]=='hall_i' or n=='bay16l':
        f=find(n,it['keys'][0])
        if f: # light that has bounced, without the colour of the wall it lies on
            key(n,n,it['keys'][0],q_=70,w=640,pas='IND',exp=.8 if n[0]=='h' else 1.)
            if n[0]=='h': key('hall_j'+n[6:],n,it['keys'][0],q_=70,w=640,pas='INF',exp=.8)
    else:
        ks=[]
        for k in it['keys']:
            m=key('%s:%s'%(n,k),n,k,w=FW if n not in('well_w','well_x') else 1920)
            if m: ks.append(k)
        film[n]=ks
        if n=='bay' and find('bay16a','0.000') and find('bay16l','0.000'): # ten in the evening as one picture, for the whole house and for the way there
            fa_,fl_=find('bay16a','0.000'),find('bay16l','0.000'); A_=exr.read(fa_+'.exr'); B_=exr.read(fl_+'.exr'); Po=exr.rgb(B_,'Position').astype(np.float32); hh,ww=Po.shape[:2]; rs=lambda x: cv2.resize(x.astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA); am=rs(exr.rgb(A_,'Combined')); al=rs(exr.rgb(A_,'Diffuse Color')); nn=rs(exr.rgb(A_,'Normal')); al2=exr.rgb(B_,'Diffuse Color').astype(np.float32); bo=exr.rgb(B_,'Combined').astype(np.float32); G=lambda x: cv2.GaussianBlur(x,(0,0),2.); irr=G(bo)/np.maximum(G(al2),1e-3)
            pj=json.load(open(F+'web/src/paths.json')); c16=pj['bay']['c'][16]; ln=pj['lan']; Lp=np.array([c16[0]+ln[0],ln[1],c16[1]+ln[2]+.13],np.float32); d_=Po-Lp; r2=(d_**2).sum(-1)+1e-6; turn=-math.radians(ln[3]); a_=np.arctan2(d_[...,0],d_[...,1])+turn; k_=np.floor(a_/(math.pi/3)+.5); b_=a_-k_*math.pi/3; AP_,UN_=.4572614,.40; s_=AP_/(np.hypot(d_[...,0],d_[...,1])*np.cos(b_)); u_=np.tan(b_)*AP_/UN_; v_=(d_[...,2]*s_+.13)/UN_; qx,qy=-u_/1.32+.5,(v_+.05)/1.09; sd=np.load(F+'geo/lantern_sdf.npy'); H_,W_=sd.shape[1:]; ki=(k_.astype(int)%6); f_=sd[ki,np.clip((qy*H_).astype(int),0,H_-1),np.clip((qx*W_).astype(int),0,W_-1)]*UN_; V_=np.clip(f_/.003+.5,0,1); V_[(qy<0)]=0; V_[qy>1]=1; V_[(s_>1)&(d_[...,2]<-.04)]=0
            L_=-d_/np.sqrt(r2)[...,None]; nl=np.maximum((nn*L_).sum(-1),0); room=(al2.sum(-1)>1e-4); col=am+al*(irr*1.+30*np.array([1.,.74,.48],np.float32)*(nl*V_/r2/math.pi)[...,None])*(Po[...,1:2]>.02); np.savez(CACHE+'b16.npz',c=col.astype(np.float32)); sk_=skin(fa_,A_,am.shape) or (np.ones_like(col),np.zeros(col.shape[:2],np.float32)); sk_=(rs(sk_[0]),rs(sk_[1])) if sk_[0].shape!=col.shape else sk_; st_=((np.abs(Po[...,0]-Lp[0])<.46)&(np.abs(Po[...,1]-Lp[1])<.46)&(Po[...,2]<Lp[2]+.02)&(np.abs(nn[...,2])<.5)|(np.abs(Po[...,0]-Lp[0])<.40)&(np.abs(Po[...,1]-Lp[1])<.40)&(Po[...,2]>P0_(pj)+.02)&(Po[...,2]<Lp[2]+.02)).astype(np.float32); st_=cv2.dilate(st_,np.ones((5,5),np.uint8)); sk_=(sk_[0],np.minimum(sk_[1],1-st_)); col=col/sk_[0]; M_=np.load(fa_+'.npy'); l=lum(col); g=float(np.clip(.20/np.exp(np.log(np.clip(l,1e-4,8)).mean()),.05,40.)); put('mask:16',grey_(cv2.resize(sk_[1],(768,420),interpolation=cv2.INTER_AREA),50)); put('bay:16',light(col*g,Q+2),m=[round(float(x),5) for x in M_[:3].ravel()],e=round(g,5),x=round(g,4),w=ww,h=hh,**{k:round(v,6) for k,v in json.load(open(fa_+'.json')).items()}); ks.append('16')
f=find('hall_a','0.000')
if f:
    e=exr.read(f+'.exr'); c=exr.rgb(e,'Combined'); m=exr.rgb(e,'Diffuse Color').sum(-1)<1e-4; ix['skyc']=[round(float(v),4) for v in np.median(c[m],0)]
ix['film']=film; j=json.dumps(ix,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); open(OUT,'wb').write(len(j).to_bytes(4,'little')+j+D); print('assets %.2f MB'%(len(D)/1e6),{k:len(v) for k,v in film.items()})
