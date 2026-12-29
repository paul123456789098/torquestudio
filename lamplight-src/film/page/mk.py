# takes -> what the page carries. mk.py px|real [H V .. HV VC ..]
import sys,os,json,time,glob,math,numpy as np,cv2
sys.path[:0]=['/home/claude/work/film','/home/claude/film']; import enc
from devlab import Lab
import OpenEXR
R='/home/claude/work/film/raw/'; MODE=sys.argv[1] if len(sys.argv)>1 else 'px'; ONLY=sys.argv[2:]; PX=MODE in('px','rough'); BIG=not PX or os.environ.get('BIG')=='1'; R=R if not(PX and BIG) else '/home/claude/work/film/big/'; os.makedirs(R,exist_ok=True)
NLIM=int(os.environ.get('NLIM','0')); SRC='/home/claude/rough/film/' if MODE=='rough' else '/home/claude/shot7/' if NLIM else '/home/claude/px/' if PX else '/home/claude/shot/'; ZS='/home/claude/px/' if PX else '/home/claude/zed/'
C=json.load(open('/home/claude/film/cams.json'))
if NLIM:
    for _q in C['mv']: C['mv'][_q]=C['mv'][_q][:NLIM]; C['u'][_q]=C['u'][_q][:NLIM]
F=json.load(open(R+'film.json')) if os.path.exists(R+'film.json') else dict(pl={},mv={})
def layers(p):
    f=OpenEXR.File(p,separate_channels=True); c={k:v.pixels for q in f.parts for k,v in q.channels.items()}; o={}
    for k in c:
        n,_,x=k.rpartition('.')
        if x=='R' and n+'.G' in c: o[n.split('.')[-1] if '.' in n else n]=np.nan_to_num(np.stack([c[n+'.'+q] for q in 'RGB'],-1).astype(np.float32),posinf=1e3,neginf=0)
        if k in('z.V','z') or k.startswith('z.'): o['z']=c[k].astype(np.float32)
        if k=='m' or k.startswith('m.') or k.endswith('.m.V'): o['m']=c[k].astype(np.float32)
    return o
def near(z,r=3): return cv2.erode(z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r)))   # things in front keep their soft edge when the camera shifts
FN=dict(H=2.0,V=2.2,C=2.2,G=2.8,R=2.8,M=2.8,T=2.8,F=2.8,X=4.0)
def soft(z,mm,zf,N):
    """what the lens has melted together moves together: far things out of focus get one smooth distance, without edges"""
    h,w=z.shape; f=mm/1000; c=f/N*np.abs(z-zf)/z*f/max(zf-f,1e-3)/.036*w; far=(z>zf*1.25)&(c>3.0*w/1440)
    if far.mean()<.02: return z
    d=1/z; M=far.astype(np.float32); out=d.copy(); lv=[(k*w/1440) for k in (3,7,15,30)]; B=[]
    for s_ in lv:
        q=max(1,int(s_/3)); m=cv2.resize(M,(w//q,h//q),interpolation=cv2.INTER_AREA); x=cv2.resize((d*M).astype(np.float32),(w//q,h//q),interpolation=cv2.INTER_AREA); g=lambda v:cv2.GaussianBlur(v,(0,0),s_/q); B.append(cv2.resize(g(x),(w,h))/np.maximum(cv2.resize(g(m),(w,h)),1e-4))
    t=np.clip(np.interp(c*.62,lv,range(4)),0,3); i=np.minimum(t.astype(int),2); u=t-i; B=np.stack(B); yy,xx=np.mgrid[0:h,0:w]; b=B[i,yy,xx]*(1-u)+B[i+1,yy,xx]*u; k=np.clip((c/(w/1440)-3)/4,0,1); return (1/np.where(far,d*(1-k)+b*k,d)).astype(np.float32)
def pool(z,w,h,m=2):
    """distance for a coarser grid: the nearest thing in every cell and a little beyond, so that soft edges stay with the thing they belong to"""
    H,W=z.shape; k=W//w; r=k+2*m+(1-(k%2)); r|=1; return pick(cv2.erode(np.minimum(z,250),np.ones((r,r),np.uint8)),w,h)
def pick(z,w,h): H,W=z.shape; return np.minimum(z,250)[H//h//2::H//h,W//w//2::W//w][:h,:w] if H%h==0 else cv2.resize(np.minimum(z,250),(w,h),interpolation=cv2.INTER_NEAREST)
BASE=['sky','lamps','shop','sign','drums']
SP=dict(H=dict(base=['sky','lamps','shop','drums'],sign=['sign'],skin=['skin']),V=dict(base=BASE,bounce=['beam'],skin=['skin'],white=['white']),M=dict(base=['sky','lamps','shop','sign'],drums=['drums'],kg=['kg'],kl=['kl'],skin=['skin']),T=dict(base=BASE,candle=['candle']),F=dict(base=BASE,win=['w%d'%i for i in range(8)]),X=dict(base=['sky','lamps','shop','drums'],sign=['sign'],win=['w'],white=['white']))
for k in 'CGR': SP[k]=SP['V']
ORDER=dict(H=['base','sign'],V=['base','bounce'],C=['base','bounce'],G=['base','bounce'],R=['base','bounce'],M=['base','drums','kg','kl'],T=['base','candle'],F=['base','win'],X=['base','sign','win'])
SC=dict(base=1,sign=1,win=1,drums=1,kg=.5,kl=.5,candle=.5,bounce=.5,skin=.5,white=.6667)
CRF=dict(base=8,sign=10,win=10,drums=10,kg=12,kl=12,candle=14,bounce=18,skin=14,white=14)
MIST=dict(H=0,V=.030,C=.030,G=.030,R=.030,M=0,T=0,F=0,X=.02); LEAK=dict(X=.1)
def beams(k,a,on=1): return [dict(yaw=y,pit=p,hw=h,k=1,th=q/4) for y,p,h,q in C['four']] if k=='X' else [dict(yaw=a[0],pit=a[1],hw=a[2],k=1)] if a[3]>0 else []
def even(n): return int(round(n/2))*2
def through(v): return np.maximum(np.exp(-.9163*np.clip(v,0,1)),.4)[...,None].astype(np.float32)   # what is left of the light behind so much air (1 = 91.63 m)
def veil(x):
    """the light of the whole street that hangs in the air: very soft"""
    H,W=x.shape[:2]; y=cv2.resize(np.minimum(x,4),(60,34),interpolation=cv2.INTER_AREA); y=cv2.GaussianBlur(y,(0,0),4.3,borderType=cv2.BORDER_REPLICATE); return cv2.resize(y,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
def airy(x,T): return x*T+veil(x)*(1-T)
def plate(k):
    t=time.time(); L=layers(SRC+'pl_%s.exr'%k); L.pop('m',0); z=layers(ZS+'zp_%s.exr'%k)['z']; mi=SRC+'mi_%s.exr'%k; v=layers(mi)['m'] if os.path.exists(mi) else np.minimum(z/91.63,1).astype(np.float32); L={q:cv2.resize(v,(2880,1620),interpolation=cv2.INTER_CUBIC).clip(0) if BIG and v.shape[1]<2880 else v for q,v in L.items() if q!='z'}; H,W=next(iter(L.values())).shape[:2]; Tr=through(v if v.shape==(H,W) else cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA if v.shape[1]>W else cv2.INTER_LINEAR)); m=C['pl'][k]; o=dict(w=W,h=H,cam=m,focus=m['focus'],order=ORDER[k],layers=[],extra=[],mist=MIST[k],leak=LEAK.get(k,1),beams=beams(k,m['aim'])); zw,zh=(1440,810); d,zn=enc.far(soft(pool(z,zw,zh,1 if k=='M' else 2),m['mm'],m['focus'],FN[k]),13); open(R+k+'_z.bin','wb').write(d); o['z']=dict(f=k+'_z.bin',w=zw,h=zh,bits=13,zn=zn); tot=len(d); rep='z %d'%(len(d)/1e3)
    for n,g in SP[k].items():
        x=sum(L[q] for q in g); s=SC[n]; w,h=even(W*s),even(H*s); x=x*Tr if n=='white' else x if n=='skin' else airy(x,Tr)
        if s<1: x=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA)
        e=enc.E(x); mono=n=='skin'; y=enc.mono(enc.E(x.mean(-1))) if mono else enc.yuv(e); b=enc.av1([y],CRF[n],still=True,cpu=4)[0]; f='%s_%s.obu'%(k,n); open(R+f,'wb').write(b); o['layers'].append(dict(n=n,f=f,w=w,h=h,mono=mono)); tot+=len(b); rep+=' %s %d'%(n,len(b)/1e3)
    if k=='F':
        W8=np.stack([L['w%d'%i].sum(-1) for i in range(8)],-1); W8=cv2.resize(W8,(480,270),interpolation=cv2.INTER_AREA); f=W8/np.maximum(W8.sum(-1,keepdims=True),1e-6); f=np.dstack([f,np.zeros((270,480,1),np.float32)]); im=np.vstack([f[...,i*3:i*3+3] for i in range(3)]); cv2.imwrite('/tmp/fr.png',(im[...,::-1]*255+.5).astype(np.uint8)); from PIL import Image; Image.open('/tmp/fr.png').save(R+'F_fr.webp',quality=92,method=6); o['extra'].append(dict(n='fr',f='F_fr.webp')); rep+=' fr %d'%(os.path.getsize(R+'F_fr.webp')/1e3)
    F['pl'][k]=o; print(k,'%.0f KB'%(tot/1e3),rep,'%.0fs'%(time.time()-t),flush=True)
# a place in two pictures: the street without the near thing, and the near thing with its soft edge
UN=dict(H=dict(base=['sky','lamps','shop','drums'],sign=['sign']),V=dict(base=BASE,bounce=['beam'],white=['white']),M=dict(base=BASE),T=dict(base=BASE)); OV=dict(H=dict(base=['sky','lamps','shop','drums'],sign=['sign'],skin=['skin']),V=dict(base=BASE,bounce=['beam'],skin=['skin']),M=dict(base=['sky','lamps','shop','sign'],drums=['drums'],kg=['kg'],kl=['kl'],skin=['skin']),T=dict(base=BASE,candle=['candle']))
for _k in 'CGR': UN[_k]=UN['V']; OV[_k]=OV['V']
two=lambda k:k in UN and all(os.path.exists(SRC+'%s_%s.json'%(q,k)) for q in('un','ov'))
def matte(A):
    """only the thing itself and its soft edge: leaves and twigs of the street leave crumbs in the cut-out"""
    H,W=A.shape; n,l,st,_=cv2.connectedComponentsWithStats((A>.35).astype(np.uint8),connectivity=8); K=np.isin(l,[j for j in range(1,n) if st[j,4]>.0004*H*W]).astype(np.uint8); d=int(W*.012)*2+1; K=cv2.dilate(K,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d))); A=np.clip(A,0,1)*K; return np.where(A<.004,0,A).astype(np.float32)
def spread(ok):
    """for every pixel the nearest one that is known"""
    bad=(~ok).astype(np.uint8); _,l=cv2.distanceTransformWithLabels(bad,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); y,x=np.nonzero(ok); m=np.zeros((l.max()+1,2),int); m[l[y,x]]=np.stack([y,x],-1); q=m[l]; return q[...,0],q[...,1]
def calmz(z,s):
    """the distance of a body without its steps: averaged over its neighbourhood, and carried on past its edge"""
    q=int(round(s*2.2))*2+1; z=cv2.erode(np.where(z<240,z,250).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q))); ok=(z<240).astype(np.float32); d=np.where(ok>0,1/z,0).astype(np.float32); o=None     # a near thing stays rigid, what gives way is what lies behind its edge
    for f in(1,3,9,27,81):                                  # where nothing is near, ask further away
        g=lambda v:cv2.resize(cv2.GaussianBlur(cv2.resize(v,(v.shape[1]//4,v.shape[0]//4),interpolation=cv2.INTER_AREA),(0,0),s*f/4),(v.shape[1],v.shape[0])); w=g(ok); x=g(d)/np.maximum(w,1e-6); k=np.clip(w/.12,0,1)*(w>1e-5); o=(x*k,k) if o is None else (o[0]+x*k*(1-o[1]),o[1]+k*(1-o[1]))
    return (np.maximum(o[1],1e-6)/np.maximum(o[0],1e-6)).astype(np.float32)
def lay(k,n,x,scale,crf,mono=False):
    w,h=even(x.shape[1]*scale),even(x.shape[0]*scale); x=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) if scale<1 else x; b=enc.av1([enc.mono(x) if mono else enc.yuv(enc.E(x))],crf,still=True,cpu=4)[0]; f='%s_%s.obu'%(k,n); open(R+f,'wb').write(b); return dict(n=n,f=f,w=w,h=h,mono=mono),len(b)
def places(k):
    t=time.time(); L=layers(SRC+'un_%s.exr'%k); m=C['pl'][k]; H,W=L['sky'].shape[:2]; zu=np.minimum(2.0**layers(SRC+'zun_%s.exr'%k)['z'],250); Tr=through(L.pop('m')); zw,zh=1440,810; B=beams(k,m['aim'])
    if BIG and W<2880: L={q:cv2.resize(v,(2880,1620),interpolation=cv2.INTER_CUBIC).clip(0) for q,v in L.items()}; Tr=cv2.resize(Tr,(2880,1620))[...,None]; H,W=1620,2880
    o=dict(w=W,h=H,cam=m,focus=m['focus'],order=[q for q in UN[k] if q!='white'],layers=[],extra=[],mist=MIST[k],leak=LEAK.get(k,1),beams=B); rep=''; tot=0
    d,zn=enc.far(soft(pool(zu,zw,zh,1 if k=='M' else 2),m['mm'],m['focus'],FN[k]),13); open(R+k+'_z.bin','wb').write(d); o['z']=dict(f=k+'_z.bin',w=zw,h=zh,bits=13,zn=zn); tot+=len(d); rep+='z %d'%(len(d)/1e3); air=0
    for n,g in UN[k].items():
        x=sum(L[q] for q in g); air=air+(0 if n=='white' else x); q,z=lay(k,n,x*Tr if n=='white' else airy(x,Tr),SC[n],CRF[n]); o['layers'].append(q); tot+=z; rep+=' %s %d'%(n,z/1e3)
    air=veil(air); L=layers(SRC+'ov_%s.exr'%k); A=matte(rgba(SRC+'ov_%s.exr'%k)[...,3]); b=json.load(open(SRC+'ov_%s.json'%k))['box']; al=W//360; x0,y0,w,h=cutout([max(0,b[0]-.004),max(0,b[1]-.004),min(1,b[2]+.004),min(1,b[3]+.004)],W,H,al); cut=lambda v:v[y0:y0+h,x0:x0+w]
    ys,xs=np.nonzero(A>.004); x0,y0,w,h=cutout([max(0,xs.min()/W-.006),max(0,ys.min()/H-.006),min(1,xs.max()/W+.006),min(1,ys.max()/H+.006)],W,H,al)
    zo=2.0**layers(SRC+'zov_%s.exr'%k)['z']; zo=cv2.resize(calmz(zo,(8 if k in 'MT' else 10)*zo.shape[1]/1440),(zw,zh),interpolation=cv2.INTER_AREA); kz=W/zw; zc=zo[round(y0/kz):round((y0+h)/kz),round(x0/kz):round((x0+w)/kz)]; zc=cv2.resize(zc,(even(zc.shape[1]/6),even(zc.shape[0]/6)),interpolation=cv2.INTER_AREA); d,zn=enc.far(zc,13); open(R+k+'o_z.bin','wb').write(d); v=dict(r=[x0/W,y0/H,w/W,h/H],order=[q for q in OV[k] if q!='skin'],layers=[],z=dict(f=k+'o_z.bin',w=zc.shape[1],h=zc.shape[0],bits=13,zn=zn)); tot+=len(d); rep+=' | near %dx%d z %d'%(w,h,len(d)/1e3)
    a=cut(A); T_=through(np.minimum(cv2.resize(zc,(w,h),interpolation=cv2.INTER_LINEAR)/91.63,1)); iy,ix=spread(a>=.06); fill=(a<.06)[...,None]; q,z=lay(k+'o','alpha',a,1,12,True); v['layers'].append(q); tot+=z; rep+=' alpha %d'%(z/1e3)
    for n,g in OV[k].items():
        x=cut(sum(L[q] for q in g))
        if n=='skin': q,z=lay(k+'o',n,enc.E(x.mean(-1)),1,14,True)
        else:
            x=x/np.maximum(a,.03)[...,None]; e=x[iy,ix]; x=np.where(fill,cv2.GaussianBlur(e,(0,0),2.5),x)*T_+(cut(air)*(1-T_) if n=='base' else 0); q,z=lay(k+'o',n,x,1 if n in('base','drums') else .5,CRF[n])
        v['layers'].append(q); tot+=z; rep+=' %s %d'%(n,z/1e3)
    o['over']=v; F['pl'][k]=o; print(k,'%.0f KB'%(tot/1e3),rep,'%.0fs'%(time.time()-t),flush=True)
LCx=np.array([-18.9,-12.6,.62])
def rays(m,W,H): s=36/m['mm']; X,Y=np.meshgrid(((np.arange(W)+.5)/W-.5+m['sx'])*s,(.5-(np.arange(H)+.5)/H)*s*H/W+m['sy']*s); return np.stack([X,Y,-np.ones_like(X)],-1).astype(np.float32)@np.array(m['m'],np.float32).T
def calm(i,X,Z,M,span=2,sg=.028):
    """what stays where it is in the street must not flicker from frame to frame: every frame is averaged with its neighbours, each bent to its own view"""
    H,W=Z[i].shape; m=M[i]; P=np.array(m['p'],np.float32)+rays(m,W,H)*Z[i][...,None]; d=P-LCx.astype(np.float32); lan=((d[...,0]**2+d[...,1]**2)<1.05)&(P[...,2]>.64)&(P[...,2]<3.7); out=X[i].copy(); ws=np.ones((H,W,1),np.float32)
    for j in range(max(0,i-span),min(len(M),i+span+1)):
        if j==i or X[j] is None: continue
        n=M[j]; Q=P.copy(); a=math.radians(n['turn']-m['turn'])
        if abs(a)>1e-5: c,s=math.cos(a),math.sin(a); x,y=d[lan,0],d[lan,1]; Q[lan,0]=LCx[0]+x*c-y*s; Q[lan,1]=LCx[1]+x*s+y*c
        q=(Q-np.array(n['p'],np.float32))@np.array(n['m'],np.float32); z=np.maximum(-q[...,2],1e-3); s=36/n['mm']; u=((q[...,0]/z/s+.5-n['sx'])*W-.5).astype(np.float32); v=((.5-(q[...,1]/z/s-n['sy'])*W/H)*H-.5).astype(np.float32); zj=cv2.remap(Z[j],u,v,cv2.INTER_NEAREST,borderValue=-9); ok=(np.abs(zj-z)<.02*z+.01)[...,None]; c=cv2.remap(X[j],u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); w=ok*np.exp(-(np.abs(cv2.blur(c,(5,5))-cv2.blur(X[i],(5,5))).max(-1,keepdims=True)/sg)**2)*(.85 if abs(j-i)==1 else .55); out+=c*w; ws+=w
    return out/ws
DW,DH=960,540; GOP=10
def S(x):
    """close to how the finished picture spends its steps; very bright things keep their colour and give up only some of their strength"""
    x=np.clip(np.nan_to_num(x,nan=0,posinf=60,neginf=0),0,60); m=x.max(-1,keepdims=True); g=np.where(m>2,2+6*(1-np.exp(-(m-2)/12)),m); r=(x*g/np.maximum(m,1e-6)/.0490365)**.84; return (r/(1+r)).astype(np.float32)
def dist(k,i):
    """exact distance of a frame: the Mac writes it in log steps next to the light"""
    f='zc_%s_%02d.exr'%(k,i); return 2.0**layers(SRC+f)['z'] if not PX and os.path.exists(SRC+f) else layers(ZS+f)['z']
def move(k):
    """a move as the page wants it: light without the throw, what the throw would find, distance, and where the drums show"""
    t=time.time(); M=C['mv'][k]; n=len(M); U=C['u'][k]; sm=k in('MT','TF','FX'); w,h=((1920,1080) if sm else (2304,1296)) if BIG else (960,540); ww,wh=((960,540) if sm else (1152,648)) if BIG else (960,540); up=lambda x,w,h:x if x.shape[1]==w else cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC if x.shape[1]<w else cv2.INTER_AREA).clip(0); RE={};WH={};SK={};ZZ={};ZW={}; out=dict(c=[],w=[],z=[],k=[]); un=lambda e:(2**(e*enc.LG)-1)/enc.K
    def load(i):
        if i in RE or i<0 or i>=n: return
        L=layers(SRC+'cl_%s_%02d.exr'%(k,i)); z=dist(k,i); v=L['m'] if 'm' in L else np.minimum(z/91.63,1).astype(np.float32); tr=lambda w,h:through(cv2.resize(v,(w,h),interpolation=cv2.INTER_AREA if v.shape[1]>w else cv2.INTER_LINEAR)); r=L['rest']+(L['beam'] if 'beam' in L else 0); RE[i]=enc.E(airy(up(r,w,h),tr(w,h))); s=M[i]['aim'][3]; WH[i]=enc.E(up(L['white'],ww,wh)*tr(ww,wh)/s) if 'white' in L and s>0 else None; SK[i]=up(L['skin'].mean(-1),w,h) if 'skin' in L else None; ZZ[i]=cv2.resize(np.minimum(z,250),(w,h),interpolation=cv2.INTER_NEAREST); ZW[i]=ZZ[i] if ww==w else cv2.resize(np.minimum(z,250),(ww,wh),interpolation=cv2.INTER_NEAREST)
        N_=FN[k[0]]+(FN[k[1]]-FN[k[0]])*U[i]; return out['z'].append(enc.mono(np.clip((np.log2(np.clip(soft(pool(z,DW,DH,1),M[i]['mm'],M[i]['focus'],N_),.25,220))+2)/9.8,0,1)))
    for i in range(n):
        for j in range(i-2,i+3): load(j)
        for D in(RE,WH,ZZ,ZW):
            for j in [q for q in D if q<i-2]: del D[j]
        g=lambda D,Z:[D.get(j) for j in range(n)]; out['c'].append(enc.yuv(S(un(calm(i,g(RE,0),g(ZZ,0),M))))); s=M[i]['aim'][3]
        out['w'].append(enc.yuv(S(un(calm(i,g(WH,0),g(ZW,0),M))*s)) if WH[i] is not None else enc.yuv(np.zeros((wh,ww,3),np.float32)))
    o=dict(n=n,gop=GOP,cams=M,u=U,path=C['path'][k]); rep=''
    def put(q,fr,crf,W_,H_,**e):
        c=enc.av1(fr,crf,gop=GOP,cpu=5 if PX else 4); f='%s_%s.obu'%(k,q); open(R+f,'wb').write(b''.join(c)); o[q]=dict(f=f,w=W_,h=H_,sizes=[len(x) for x in c],**e); return ' %s %.0f KB'%(q,sum(map(len,c))/1e3)
    rep+=put('c',out['c'],30 if PX else int(os.environ.get('CC','33')),w,h)+put('z',out['z'],24,DW,DH)
    if any(m['aim'][3]>0 for m in M): rep+=put('w',out['w'],32 if PX else int(os.environ.get('CW','30')),ww,wh)
    if all(SK[i] is not None for i in range(n)):
        B=[]
        for i in range(n): ys,xs=np.nonzero(SK[i]>.02); B.append((xs.min(),ys.min(),xs.max()+1,ys.max()+1) if len(xs) else None)
        bw=int(min(w,max(b[2]-b[0] for b in B if b)+12)+15)//16*16; bh=int(min(h,max(b[3]-b[1] for b in B if b)+12)+15)//16*16; last=next(b for b in B if b); fr=[];bx=[]
        for i in range(n):
            b=B[i] or last; last=b; x=int(np.clip((b[0]+b[2])//2-bw//2,0,w-bw)); y=int(np.clip((b[1]+b[3])//2-bh//2,0,h-bh)); fr.append(enc.mono(np.sqrt(np.clip(SK[i][y:y+bh,x:x+bw]/1.2,0,1)).astype(np.float32))); bx.append([round(v,6) for v in(x/w,y/h,bw/w,bh/h)])
        rep+=put('k',fr,30 if PX else 26,bw,bh,box=bx)
    F['mv'][k]=o; print(k,n,'frames',rep,'%.0fs'%(time.time()-t),flush=True)
XS='/home/claude/shot/' if MODE=='rough' else '/tmp/rt/O2/film/' if PX else SRC
def rgba(p):
    f=OpenEXR.File(p,separate_channels=True); c={k:v.pixels for q in f.parts for k,v in q.channels.items()}; k=[q[:-2] for q in c if q.endswith('.A') and 'all' in q][0]; return np.nan_to_num(np.stack([c[k+'.'+q] for q in 'RGBA'],-1).astype(np.float32))
def cutout(b,W,H,align=2): x0,y0=int(b[0]*W)//align*align,int(b[1]*H)//align*align; w=int(np.ceil((b[2]*W-x0)/align))*align; h=int(np.ceil((b[3]*H-y0)/align))*align; return x0,y0,min(w,W-x0),min(h,H-y0)
def solid(a):
    m=(a[...,3]>.35).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); k=1+np.argmax(st[1:,4]) if n>1 else 0; keep=cv2.dilate((l==k).astype(np.uint8),np.ones((5,5),np.uint8)); return a*keep[...,None]
def beyond(c,al):
    """the colour goes on past the edge, so that nothing foreign shines through at the rim"""
    bad=(al[...,0]<.6).astype(np.uint8); _,l=cv2.distanceTransformWithLabels(bad,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); y,x=np.nonzero(bad==0); m=np.zeros((l.max()+1,2),int); m[l[y,x]]=np.stack([y,x],-1); q=m[l]; e=c[q[...,0],q[...,1]]; return np.where(bad[...,None]>0,cv2.GaussianBlur(e,(0,0),2),c)
def extras(k):
    from PIL import Image
    o=F['pl'][k]
    if k=='T' and os.path.exists(XS+'bare_T.json'):
        b=json.load(open(XS+'bare_T.json'))['box']; L=layers(XS+'bare_T.exr'); x=sum(L[q] for q in L if q!='z'); H,W=x.shape[:2]; x0,y0,w,h=cutout(b,W,H); d=enc.av1([enc.yuv(enc.E(x[y0:y0+h,x0:x0+w]))],8,still=True)[0]; open(R+'T_rev.obu','wb').write(d); o['layers']=[q for q in o['layers'] if q['n']!='rev']+[dict(n='rev',f='T_rev.obu',w=w,h=h,mono=False)]; o['rev']=[x0/W,y0/H,w/W,h/H]; print('rev %d KB'%(len(d)/1e3),w,h)
    if k=='T' and os.path.exists(XS+'coin_T.json'):
        import lab as LB
        b=json.load(open(XS+'coin_T.json'))['box']; a=solid(rgba(XS+'coin_T.exr')); H,W=a.shape[:2]; x0,y0,w,h=cutout(b,W,H); a=a[y0:y0+h,x0:x0+w]; al=np.clip(a[...,3:],0,1); c=LB.film(a[...,:3]/np.maximum(al,1e-3),2.45,(1,1,1),(1.0,1.28,1.38),0); im=Image.fromarray((np.dstack([np.clip(c,0,1),al])*255+.5).astype(np.uint8),'RGBA'); im.save(R+'coin.webp',quality=92,method=6); F['coinw']=w/W; print('coin %d KB'%(os.path.getsize(R+'coin.webp')/1e3),w,h)
    if k in 'HVCGR' and all(os.path.exists(XS+'arm_%s_%d.json'%(k,j)) for j in range(9)):
        b=json.load(open(XS+'arm_%s_0.json'%k))['box']; S=[]
        for j in range(9): a=solid(rgba(XS+'arm_%s_%d.exr'%(k,j))); H,W=a.shape[:2]; x0,y0,w,h=cutout(b,W,H); a=a[y0:y0+h,x0:x0+w]; al=np.clip(a[...,3:],0,1); S.append(np.dstack([beyond(enc.E(a[...,:3]/np.maximum(al,1e-3)),al),al]))
        im=Image.fromarray((np.clip(np.hstack(S),0,1)*255+.5).astype(np.uint8),'RGBA'); im.save(R+k+'_arm.webp',quality=93,method=6,exact=True); o['extra']=[q for q in o['extra'] if q['n']!='arm']+[dict(n='arm',f=k+'_arm.webp')]; o['arm']=dict(r=[x0/W,y0/H,w/W,h/H],n=9); print(k,'arm %d KB'%(os.path.getsize(R+k+'_arm.webp')/1e3),im.size)
def save():
    j=json.load(open('/home/claude/film/sign.json')) if False else None
    for k,M in C['mv'].items():
        A,B=k; wa,wb=C['pl'][A]['aim'][3],C['pl'][B]['aim'][3]; ma,mb=MIST[A] if wa else MIST[B],MIST[B] if wb else MIST[A]
        U,Q=C['u'][k],C['path'][k]
        for i,m in enumerate(Q):
            u=i/(len(Q)-1); nom=(wa or wb)*(1-u)+(wb or wa)*u; m['mist']=round((ma*(1-u)+mb*u)*m['aim'][3]/nom,5) if nom else 0
        lean=[{q:m[q] for q in('p','m','mm','sx','sy','turn')} for m in M]; new=dict(n=len(M),gop=GOP,u=U,cams=lean,path=Q)
        if F['mv'].get(k,{}).get('u')!=U or 'c' not in F['mv'][k]: F['mv'][k]=new
        else: F['mv'][k].update(new)
    F['sign']=dict(c=[-18.05,-5.4,3.9],r=[.817,-.577],w=4.6,h=1.7); F['tickets']=C['tickets']; F['windows']=C['windows']; F['coin']=C['coin']; json.dump(dict(F,pl={k:v for k,v in F['pl'].items()}),open(R+'film.json','w'),separators=(',',':'))
if __name__=='__main__':
    P=[k for k in 'HVCGRMTFX' if (not ONLY or k in ONLY)]; M=[k for k in C['mv'] if (not ONLY or k in ONLY)]
    for k in P:
        if two(k): places(k); extras(k); save()
        elif k in 'FX' and os.path.exists(SRC+'pl_%s.json'%k) and os.path.exists(ZS+'zp_%s.exr'%k): plate(k); extras(k); save()
    M=[k for k in M if all(os.path.exists(SRC+'cl_%s_%02d.json'%(k,i)) and (os.path.exists(ZS+'zc_%s_%02d.exr'%(k,i)) or os.path.exists(SRC+'zc_%s_%02d.exr'%(k,i))) for i in range(len(C['mv'][k])))]
    for k in M: move(k); save()
    save()
