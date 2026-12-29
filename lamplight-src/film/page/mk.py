# takes -> what the page carries. mk.py px|real [H V .. HV VC ..]
import sys,os,json,time,glob,numpy as np,cv2
sys.path[:0]=['/home/claude/work/film','/home/claude/film']; import enc
from devlab import Lab
import OpenEXR
R='/home/claude/work/film/raw/'; MODE=sys.argv[1] if len(sys.argv)>1 else 'px'; ONLY=sys.argv[2:]; PX=MODE=='px'
SRC='/home/claude/px/' if PX else '/home/claude/shot/'; ZS='/home/claude/px/' if PX else '/home/claude/zed/'
C=json.load(open('/home/claude/film/cams.json')); F=json.load(open(R+'film.json')) if os.path.exists(R+'film.json') else dict(pl={},mv={})
def layers(p):
    f=OpenEXR.File(p,separate_channels=True); c={k:v.pixels for q in f.parts for k,v in q.channels.items()}; o={}
    for k in c:
        n,_,x=k.rpartition('.')
        if x=='R' and n+'.G' in c: o[n.split('.')[-1] if '.' in n else n]=np.nan_to_num(np.stack([c[n+'.'+q] for q in 'RGB'],-1).astype(np.float32),posinf=1e3,neginf=0)
        if k in('z.V','z') or k.startswith('z.'): o['z']=c[k].astype(np.float32)
    return o
def pick(z,w,h): H,W=z.shape; return np.minimum(z,250)[H//h//2::H//h,W//w//2::W//w][:h,:w] if H%h==0 else cv2.resize(np.minimum(z,250),(w,h),interpolation=cv2.INTER_NEAREST)
BASE=['sky','lamps','shop','sign','drums']
SP=dict(H=dict(base=['sky','lamps','shop','drums'],sign=['sign'],skin=['skin']),V=dict(base=BASE,bounce=['beam'],skin=['skin'],white=['white']),M=dict(base=['sky','lamps','shop','sign'],drums=['drums'],kg=['kg'],kl=['kl'],skin=['skin']),T=dict(base=BASE,candle=['candle']),F=dict(base=BASE,win=['w%d'%i for i in range(8)]),X=dict(base=['sky','lamps','shop','drums'],sign=['sign'],win=['w'],white=['white']))
for k in 'CGR': SP[k]=SP['V']
ORDER=dict(H=['base','sign'],V=['base','bounce'],C=['base','bounce'],G=['base','bounce'],R=['base','bounce'],M=['base','drums','kg','kl'],T=['base','candle'],F=['base','win'],X=['base','sign','win'])
SC=dict(base=1,sign=1,win=1,drums=1,kg=.5,kl=.5,candle=.5,bounce=.5,skin=.5,white=.6667)
CRF=dict(base=22,sign=24,win=24,drums=24,kg=26,kl=26,candle=26,bounce=28,skin=26,white=26)
MIST=dict(H=0,V=.030,C=.030,G=.030,R=.030,M=0,T=0,F=0,X=.05)
def beams(k,a,on=1): return [dict(yaw=y,pit=p,hw=h,k=1,th=q/4) for y,p,h,q in C['four']] if k=='X' else [dict(yaw=a[0],pit=a[1],hw=a[2],k=1)] if a[3]>0 else []
def even(n): return int(round(n/2))*2
def plate(k):
    t=time.time(); L=layers(SRC+'pl_%s.exr'%k); z=layers(ZS+'zp_%s.exr'%k)['z']; H,W=next(iter(L.values())).shape[:2]; m=C['pl'][k]; o=dict(w=W,h=H,cam=m,focus=m['focus'],order=ORDER[k],layers=[],extra=[],mist=MIST[k],beams=beams(k,m['aim'])); zw,zh=(1440,810) if k in 'VCGRX' else (960,540); d,zn=enc.far(pick(z,zw,zh),14); open(R+k+'_z.bin','wb').write(d); o['z']=dict(f=k+'_z.bin',w=zw,h=zh,bits=14,zn=zn); tot=len(d); rep='z %d'%(len(d)/1e3)
    for n,g in SP[k].items():
        x=sum(L[q] for q in g); s=SC[n]; w,h=even(W*s),even(H*s); 
        if s<1: x=cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA)
        e=enc.E(x); mono=n=='skin'; y=enc.mono(enc.E(x.mean(-1))) if mono else enc.yuv(e); b=enc.av1([y],CRF[n],still=True,cpu=4)[0]; f='%s_%s.obu'%(k,n); open(R+f,'wb').write(b); o['layers'].append(dict(n=n,f=f,w=w,h=h,mono=mono)); tot+=len(b); rep+=' %s %d'%(n,len(b)/1e3)
    if k=='F':
        W8=np.stack([L['w%d'%i].sum(-1) for i in range(8)],-1); W8=cv2.resize(W8,(480,270),interpolation=cv2.INTER_AREA); f=W8/np.maximum(W8.sum(-1,keepdims=True),1e-6); f=np.dstack([f,np.zeros((270,480,1),np.float32)]); im=np.vstack([f[...,i*3:i*3+3] for i in range(3)]); cv2.imwrite('/tmp/fr.png',(im[...,::-1]*255+.5).astype(np.uint8)); from PIL import Image; Image.open('/tmp/fr.png').save(R+'F_fr.webp',quality=92,method=6); o['extra'].append(dict(n='fr',f='F_fr.webp')); rep+=' fr %d'%(os.path.getsize(R+'F_fr.webp')/1e3)
    F['pl'][k]=o; print(k,'%.0f KB'%(tot/1e3),rep,'%.0fs'%(time.time()-t),flush=True)
def move(k,B):
    t=time.time(); M=C['mv'][k]; n=len(M); fr=[];df=[]; w,h=(960,540) if PX else (1920,1080)
    for i in range(n):
        L=layers(SRC+'cl_%s_%02d.exr'%(k,i)); z=layers(ZS+'zc_%s_%02d.exr'%(k,i))['z']; a=M[i]['aim']; on='white' in L and a[3]>0; mi=lambda q:MIST[q] or MIST[k[1] if q==k[0] else k[0]]; bm=beams('X' if k=='FX' else k,a) if on else []; lay=[('rest',L['rest'])]+([('beam',L['beam'])] if 'beam' in L else []); s=pick(z,1920,1080)
        if L['rest'].shape[0]<h: lay=[(q,cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC).clip(0)) for q,x in lay]; wh=cv2.resize(L['white'],(w,h),interpolation=cv2.INTER_CUBIC).clip(0) if on else None
        else: wh=L['white'] if on else None
        x=B.dev(k+str(i),lay,s,M[i],beams=bm,white=wh,out=(w,h),mist=(.05 if k=='FX' else .030) if on else 0); fr.append(enc.yuv(np.clip(x,0,1))); df.append(enc.mono(np.clip((np.log2(np.clip(pick(z,480,270),.25,220))+2)/9.8,0,1)))
    c=enc.av1(fr,30 if PX else 27,gop=12,cpu=5 if PX else 4); d=enc.av1(df,24,gop=12,cpu=5); open(R+k+'.obu','wb').write(b''.join(c)); open(R+k+'_z.obu','wb').write(b''.join(d)); F['mv'][k]=dict(n=n,w=w,h=h,gop=12,f=k+'.obu',sizes=[len(q) for q in c],df=k+'_z.obu',dsizes=[len(q) for q in d],dw=480,dh=270,cams=M); print(k,'%d frames %.0f KB + %.0f KB'%(n,sum(map(len,c))/1e3,sum(map(len,d))/1e3),'%.0fs'%(time.time()-t),flush=True)
XS='/tmp/rt/O2/film/' if PX else SRC
def rgba(p):
    f=OpenEXR.File(p,separate_channels=True); c={k:v.pixels for q in f.parts for k,v in q.channels.items()}; k=[q[:-2] for q in c if q.endswith('.A') and 'all' in q][0]; return np.nan_to_num(np.stack([c[k+'.'+q] for q in 'RGBA'],-1).astype(np.float32))
def cutout(b,W,H,align=2): x0,y0=int(b[0]*W)//align*align,int(b[1]*H)//align*align; w=int(np.ceil((b[2]*W-x0)/align))*align; h=int(np.ceil((b[3]*H-y0)/align))*align; return x0,y0,min(w,W-x0),min(h,H-y0)
def solid(a):
    m=(a[...,3]>.35).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); k=1+np.argmax(st[1:,4]) if n>1 else 0; keep=cv2.dilate((l==k).astype(np.uint8),np.ones((5,5),np.uint8)); return a*keep[...,None]
def extras(k):
    from PIL import Image
    o=F['pl'][k]
    if k=='T' and os.path.exists(XS+'bare_T.json'):
        b=json.load(open(XS+'bare_T.json'))['box']; L=layers(XS+'bare_T.exr'); x=sum(L[q] for q in L if q!='z'); H,W=x.shape[:2]; x0,y0,w,h=cutout(b,W,H); d=enc.av1([enc.yuv(enc.E(x[y0:y0+h,x0:x0+w]))],16,still=True)[0]; open(R+'T_rev.obu','wb').write(d); o['layers']=[q for q in o['layers'] if q['n']!='rev']+[dict(n='rev',f='T_rev.obu',w=w,h=h,mono=False)]; o['rev']=[x0/W,y0/H,w/W,h/H]; print('rev %d KB'%(len(d)/1e3),w,h)
    if k=='T' and os.path.exists(XS+'coin_T.json'):
        import lab as LB
        b=json.load(open(XS+'coin_T.json'))['box']; a=solid(rgba(XS+'coin_T.exr')); H,W=a.shape[:2]; x0,y0,w,h=cutout(b,W,H); a=a[y0:y0+h,x0:x0+w]; al=np.clip(a[...,3:],0,1); c=LB.film(a[...,:3]/np.maximum(al,1e-3),2.45,(1,1,1),(1.0,1.28,1.38),0); im=Image.fromarray((np.dstack([np.clip(c,0,1),al])*255+.5).astype(np.uint8),'RGBA'); im.save(R+'coin.webp',quality=92,method=6); F['coinw']=w/W; print('coin %d KB'%(os.path.getsize(R+'coin.webp')/1e3),w,h)
    if k in 'HVCGR' and all(os.path.exists(XS+'arm_%s_%d.json'%(k,j)) for j in range(9)):
        b=json.load(open(XS+'arm_%s_0.json'%k))['box']; S=[]
        for j in range(9): a=solid(rgba(XS+'arm_%s_%d.exr'%(k,j))); H,W=a.shape[:2]; x0,y0,w,h=cutout(b,W,H); a=a[y0:y0+h,x0:x0+w]; al=np.clip(a[...,3:],0,1); S.append(np.dstack([enc.E(a[...,:3]/np.maximum(al,1e-3))*al,al]))
        im=Image.fromarray((np.clip(np.hstack(S),0,1)*255+.5).astype(np.uint8),'RGBA'); im.save(R+k+'_arm.webp',quality=93,method=6,exact=True); o['extra']=[q for q in o['extra'] if q['n']!='arm']+[dict(n='arm',f=k+'_arm.webp')]; o['arm']=dict(r=[x0/W,y0/H,w/W,h/H],n=9); print(k,'arm %d KB'%(os.path.getsize(R+k+'_arm.webp')/1e3),im.size)
def save():
    j=json.load(open('/home/claude/film/sign.json')) if False else None
    for k in C['mv']:
        if k not in F['mv']: F['mv'][k]=dict(n=len(C['mv'][k]),w=960,h=540,gop=12,f=None,cams=C['mv'][k])
        else: F['mv'][k]['cams']=C['mv'][k]
    F['sign']=dict(c=[-18.05,-5.4,3.9],r=[.817,-.577],w=4.6,h=1.7); F['tickets']=C['tickets']; F['windows']=C['windows']; F['coin']=C['coin']; json.dump(dict(F,pl={k:v for k,v in F['pl'].items()}),open(R+'film.json','w'))
if __name__=='__main__':
    P=[k for k in 'HVCGRMTFX' if (not ONLY or k in ONLY)]; M=[k for k in C['mv'] if (not ONLY or k in ONLY)]
    for k in P:
        if os.path.exists(SRC+'pl_%s.json'%k) and os.path.exists(ZS+'zp_%s.exr'%k): plate(k); extras(k); save()
    M=[k for k in M if all(os.path.exists(SRC+'cl_%s_%02d.json'%(k,i)) and os.path.exists(ZS+'zc_%s_%02d.exr'%(k,i)) for i in range(len(C['mv'][k])))]
    if M:
        B=Lab()
        for k in M: move(k,B); save()
        B.close()
    save()
