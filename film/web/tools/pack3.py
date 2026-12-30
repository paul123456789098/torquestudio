# everything the page needs, in one file (version 3): sets as small meshes, frames as a calm part with sixteen bits and a sharp part over it, plants with the light of every leaf
import sys,os,json,zlib,io,math,pickle,numpy as np,cv2; sys.path[:0]=['/home/claude/og/film/lab','/home/claude/og/film/geo','/home/claude/og/film/web/tools']
import exr,haze
from PIL import Image
F='/home/claude/og/film/'; SRC=[F+'final4/',F+'final3/',F+'draft3/']; OUT=F+'web/dev/assets.bin'; Q=int(os.environ.get('Q','72')); CACHE=F+'web/dev/cache3/'; os.makedirs(CACHE,exist_ok=True)
D=bytearray(); ix={}; size={}
def put(k_,b,**m):
    global D; D+=b'\0'*((-len(D))%4); ix[k_]=dict(m,o=len(D),n=len(b)); D+=b; g=k_.split(':')[0]; size[g]=size.get(g,0)+len(b)
z=lambda a: zlib.compress(np.ascontiguousarray(a).tobytes(),9)
S0,LM=24.,16.
def enc(L): return np.log2(1+np.clip(L,0,LM)*S0)/np.log2(1+LM*S0)
def lum(c): return c@np.array([.2126,.7152,.0722],np.float32)
def find(n,k):
    for s in SRC:
        if (os.path.exists(s+n+'/'+k+'.exr') or os.path.exists(s+n+'/'+k+'.npz')) and os.path.exists(s+n+'/'+k+'.npy'): return s+n+'/'+k
K2=8.; BW,BH=160,88
def grey_(a,q): s=io.BytesIO(); Image.fromarray(a).save(s,'AVIF',quality=q,speed=int(os.environ.get('SP','6')),subsampling='4:0:0'); return s.getvalue()
def frame(F_,q,size=None):
    """light -> [calm part, zlib][sharp part, avif]"""
    F_=np.maximum(np.nan_to_num(F_),0).astype(np.float32); F_=cv2.resize(F_,size,interpolation=cv2.INTER_AREA) if size and size!=F_.shape[1::-1] else F_; F_=F_[:F_.shape[0]//2*2,:F_.shape[1]//2*2]; y=enc(lum(F_)).astype(np.float32); H,W=y.shape; hh,hw=H//2,W//2
    b=cv2.resize(cv2.GaussianBlur(y,(0,0),W/BW*.55),(BW,BH),interpolation=cv2.INTER_AREA); bq=np.clip(np.round(b*65535),0,65535).astype(np.uint16); up=cv2.resize(bq.astype(np.float32)/65535,(W,H),interpolation=cv2.INTER_LINEAR); d=y-up; o=np.zeros((H+hh,W),np.float32); o[:H]=np.sign(d)*np.sqrt(np.abs(d))*.5*254+127
    for j,c in enumerate((0,2)): t=np.tanh(K2*(enc(F_[...,c])-y))*.5+.5; o[H:,j*hw:(j+1)*hw]=cv2.resize(t,(hw,hh),interpolation=cv2.INTER_AREA)*255
    p=grey_((np.clip(o,0,255)+.5).astype(np.uint8),q); u=bq[::-1].ravel().astype(np.int32); dl=np.diff(u,prepend=0).astype(np.int64)&65535; c=zlib.compress(np.concatenate([(dl&255).astype(np.uint8),(dl>>8).astype(np.uint8)]).tobytes(),9); return c,p
def putframe(name,F_,q,size=None,**m): c,p=frame(F_,q,size); put(name,c+p,a=len(c),bw=BW,bh=BH,**m)
def key(name,n,k,q_=Q,w=None,exp=None,pas='Combined'):
    f=find(n,k)
    if not f: return None
    src_=f+('.npz' if os.path.exists(f+'.npz') else '.exr'); cf=CACHE+name.replace(':','_')+'_%d_%d_%s_%s.npz'%(os.path.getmtime(src_),q_,w,pas[:3])
    if os.path.exists(cf): d=np.load(cf,allow_pickle=True)
    else:
        if src_[-3:]=='npz': z_=np.load(src_); e={'ViewLayer.con.X':z_['con']}; c=np.nan_to_num(z_['c']).astype(np.float32)
        else: e=exr.read(src_); c=np.nan_to_num(exr.rgb(e,'Combined' if pas in('IND','INF') else pas)).astype(np.float32)
        M=np.load(f+'.npy'); mk=b''
        if n=='bay' and k=='6' and 'final4' not in f: import pool; c=pool.water(c)
        if pas in('IND','INF'):
            al=np.nan_to_num(exr.rgb(e,'Diffuse Color')).astype(np.float32); a=(al.sum(-1)>1e-3).astype(np.float32); al=al+(1-a[...,None]); s_=c.shape[1]/480.; B=lambda x: cv2.GaussianBlur(x,(0,0),1.5*s_); c=B(c*a[...,None])/np.maximum(B(al*a[...,None]),1e-3); c=cv2.bilateralFilter(c.astype(np.float32),0,.35*float(np.median(c)+1e-4),2.5*s_)
        if pas=='INF': c=fill(c)
        l=lum(c); q=l[(l>1e-4)&(l<.9)]; xg=float(.20/np.exp(np.log(q).mean())) if q.size>99 else 1.; g=exp or float(np.clip(.20/np.exp(np.log(np.clip(l,1e-4,8)).mean()),.05,40.)); H,W=c.shape[:2]; s=None if not w or w>=W else (w,round(w*H/W/2)*2); a,b=frame(c*g,q_,s)
        if n=='bay' and 'ViewLayer.con.X' in e: mk=grey_((np.clip(cv2.resize(np.clip(np.nan_to_num(e['ViewLayer.con.X']),0,1).astype(np.float32),(768,420),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8),50)
        m=dict(m=[round(float(x),5) for x in M[:3].ravel()],e=round(g,5),x=round(xg,4),w=s[0] if s else W,h=s[1] if s else H,a=len(a),bw=BW,bh=BH,**({k:round(v,6) for k,v in json.load(open(f+'.json')).items()} if os.path.exists(f+'.json') else {})); np.savez(cf,b=np.frombuffer(a+b,np.uint8),m=json.dumps(m),k=np.frombuffer(mk,np.uint8)); d=np.load(cf,allow_pickle=True)
    m=json.loads(str(d['m'])); put(name,d['b'].tobytes(),**m)
    if n=='bay' and len(d['k']): put('mask:'+k,d['k'].tobytes())
    return m
HOLE=None
def fill(c):
    """the wall without the letters: what lies in the openings is filled from the concrete round them"""
    global HOLE
    if HOLE is None:
        a,b=(exr.rgb(exr.read(find(q,'0.000')+'.exr'),'Normal') for q in('hall_a','hall_s')); HOLE=(np.abs(a-b).max(-1)>.08).astype(np.float32); HOLE=cv2.dilate(HOLE,np.ones((int(.016*HOLE.shape[1])|1,)*2))
    m_=1-(cv2.resize(HOLE,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA)>.01).astype(np.float32); s_=c.shape[1]/480.; m_=cv2.erode(m_,np.ones((int(3*s_)|1,)*2)); o_=c*m_[...,None]; w_=m_.copy(); x_=c.copy(); done=m_.copy()
    for r_ in(3,7,15,31,60):
        A_=cv2.GaussianBlur(o_,(0,0),r_*s_); W_=cv2.GaussianBlur(w_,(0,0),r_*s_); k_=(done<.5)&(W_>.12); x_[k_]=(A_/np.maximum(W_,1e-4)[...,None])[k_]; done[k_]=1
    B_=cv2.GaussianBlur(x_,(0,0),5*s_); f_=cv2.GaussianBlur(1-m_,(0,0),2*s_)[...,None]; return x_*(1-f_)+B_*f_
put('field',open(F+'tex/out3/field.avif','rb').read())   # the skin of the walls, see tex/real.py
# ---- sets. colour of the concrete as in Blender; panels: width, height, how much they differ, tie holes
exec([l for l in open(F+'bl/fl.py').read().split('\n') if l.startswith('CLEAN=')][0]); CLEAN['soil']=(.075,.060,.046); CLEAN['water']=(.105,.112,.100)
IDS=dict(lw=1,reveal=2,floor=3,water=4,bw=5,fin=5,ceil=5,sl=6,sr=5,rib=7,ribd=7,drum=8,cap=5,sf=9,sfw=9,ceilw=5,fa=10,fas=10,bk=11,cf=9,rf=5,lw2=5,plate=12,stand=13,ledge=14,soil=15)
PAN=dict(lw=(1.8,.9,.011,.9),lw2=(1.8,.9,.011,.9),bw=(2.0,2.9,.010,.0),sr=(2.4,1.2,.010,.9),fin=(9.,2.9,.008,0),ceil=(2.4,1.2,.010,0),sl=(1.8,.9,.011,.9),rib=(2.6,9.,.008,0),drum=(1.885,1.4,.010,.9),sf=(2.6,2.6,.008,0),sfw=(0,0,0,0),cf=(3.5,3.5,.008,0),fa=(2.4,1.2,.011,.9),fas=(2.4,9.,.0,0),bk=(1.8,.9,.011,.9),floor=(0,0,0,0),reveal=(0,0,0,0),cap=(0,0,0,0),ceilw=(0,0,0,0),stand=(0,0,0,0),plate=(0,0,0,0))
# in the house every joint has its place: under the middle of the wall between two windows, and through back wall, ceiling and floor of a room in one line
for a_,b_ in dict(jamb='reveal',jambt='reveal',rw='bw',rc='ceil',rs='sf',rw2='fas',rc2='fas').items(): CLEAN[a_]=CLEAN[b_]; IDS[a_]=IDS[b_]
PAN.update(jamb=(1.6,.9,.011,.9),jambt=(1.8,1.6,.011,.9),bk=(2.,1.15,.011,.9),rw=(2.9,1.15,.010,0),rc=(2.,2.9,.010,0),rs=(2.,2.9,.008,0),rw2=(2.9,1.15,.010,0),rc2=(2.,2.9,.010,0),fa=(2.25,1.4,.011,.9))
def house(nm,mt,v,f,u):
    c=np.clip(np.floor((v[:,0]+27.)/9.),0,5); r=np.clip(np.floor((v[:,2]-.5)/5.6),0,3); a=-27.+9.*c+.5; z_=1.+5.6*r; flatp=lambda q: np.stack([v[:,0]-a,q],1)
    if nm in('front','wing'): return [(mt,v,f,np.stack([v[:,0]+27.,v[:,2]-.36],1))]
    if nm[:4]=='back' and nm[-5:]!='_side' or nm[:3]=='num': return [('bk',v,f,flatp(v[:,2]-z_))]
    if nm[:4]=='side': return [('rw',v,f,np.stack([v[:,1],v[:,2]-z_],1))]
    if nm[:2] in('cl','fl') and nm[2:].isdigit(): return [('rc' if nm[:2]=='cl' else 'rs',v,f,flatp(v[:,1]))]
    if nm=='front_side':
        n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); h=np.abs(n[:,2])>np.abs(n[:,0]); m=v[f].mean(1); cz=np.floor((m[:,2]-.5)/5.6); o=[]
        for q,k_ in((h,'rc2'),(~h,'rw2')):
            F_=f[q].ravel(); V_=v[F_]; c_=np.repeat(m[q],3,0); a_=-27.+9.*np.clip(np.floor((c_[:,0]+27.)/9.),0,5)+.5; z0=1.+5.6*np.clip(np.floor((c_[:,2]-.5)/5.6),0,3); U_=np.stack([V_[:,0]-a_,V_[:,1]],1) if k_=='rc2' else np.stack([V_[:,1],V_[:,2]-z0],1); o.append((k_,V_,np.arange(len(V_)).reshape(-1,3),U_))
        return o
    return [(mt,v,f,u)]
def jamb(v,f):
    """the way through the wall at the end of the canyon was cast in panels like the wall itself: its joints go round the corner"""
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); h=np.abs(n[:,2])>np.abs(n[:,0]); o=[]
    for q,k_ in((h,'jambt'),(~h,'jamb')):
        V_=v[f[q].ravel()]; o.append((k_,V_,np.arange(len(V_)).reshape(-1,3),np.stack([V_[:,0]+2.6,V_[:,1]-46.],1) if k_=='jambt' else np.stack([V_[:,1]-46.,V_[:,2]],1)))
    return o
def meshset(k,fn,skip=(),bay=False,add=()):
    G={}
    for src,only,ox in [(fn,None,(0,0,0))]+list(add):
        d=np.load(F+'geo/'+src)
        for i,q in enumerate(d['names']):
            nm,mt,sm,bv,hd=str(q).split('|')
            if nm in skip or (only and nm not in only): continue
            v=d['V%d'%i]+np.array(ox,np.float32); f=d['F%d'%i]; u=d['U%d'%i]; t=IDS.get(mt,5) if nm[:4]!='tray' else 12
            if nm[:9]=='ribbon_in': mt='ribd'
            t=17 if nm=='ribbon_side' else 18 if nm=='left_side' else t   # the sides of pressed letters are thin: their light is taken from the middle of their depth
            if bay and nm[:-2] in('back','num','side','fl','cl'): t=100+int(nm[-2:])
            if bay and nm.endswith('_side') and nm[:4]=='back': t=100+int(nm[4:6])
            if only: t=13
            for mt,v,f,u in (house(nm,mt,v,f,u) if bay and not only else jamb(v,f) if nm=='end_side' else [(mt,v,f,u)]): g=G.setdefault(mt,[[],[],[],[],0]); g[0].append(v); g[1].append(f.ravel()+g[4]); g[2].append(np.full(len(v),t)); g[3].append(u); g[4]+=len(v)
    A=np.concatenate([np.concatenate(g[0]) for g in G.values()]); lo,hi=A.min(0),A.max(0); VV=[];II=[];P_=[];n=0;ni=0
    for mt,g in G.items():
        V=np.concatenate(g[0]); I=np.concatenate(g[1]).astype(np.uint32); T_=np.concatenate(g[2]); U=np.concatenate(g[3]).astype(np.float64); ul,uh=U.min(0),U.max(0); us=np.maximum(uh-ul,1e-3)
        a=np.concatenate([np.round((V-lo)/(hi-lo)*65535).astype(np.uint16),T_[:,None].astype(np.uint16),np.round((U-ul)/us*65535).astype(np.uint16)],1); u,inv=np.unique(a,axis=0,return_inverse=True); I=inv.ravel()[I].astype(np.uint32); t=I.reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]; I=t.ravel()
        _,first=np.unique(I,return_index=True); order=I[np.sort(first)]; rm=np.empty(len(u),np.uint32); rm[order]=np.arange(len(order)); VV.append(u[order]); II.append(rm[I]+n); p=dict(k=mt,i=ni,n=len(I),ul=[round(float(x),5) for x in ul],us=[round(float(x),5) for x in us],c=[round(float(v),4) for v in CLEAN.get(mt,(.5,.5,.48))])
        if mt in PAN: p['pan']=list(PAN[mt])
        P_.append(p); n+=len(order); ni+=len(I)
    V=np.concatenate(VV); I=np.concatenate(II); dv=np.diff(V.astype(np.int32),axis=0,prepend=0).astype(np.int16).T; di=np.diff(I.astype(np.int64),prepend=0).astype(np.int32); b=z(dv)+b''; c=z(di)
    put('mesh:'+k,b+c,nv=len(V),ni=len(I),a=len(b),lo=[float(x) for x in lo],hi=[float(x) for x in hi],p=P_); print('mesh',k,len(V),len(I)//3,(len(b)+len(c))//1024,'KB')
def solid(fn):
    d=dict(np.load(fn)); nm=[str(x) for x in d['names']]; keep=[i for i,n in enumerate(nm) if n.split('|')[0] not in('letters','letters_side')]; o={}; o['names']=np.array([nm[i] for i in keep]+['solid|lw|0|0.0|'])
    for j,i in enumerate(keep): o['U%d'%j]=d['U%d'%i]; o['V%d'%j]=d['V%d'%i]; o['F%d'%j]=d['F%d'%i]
    j=len(keep); o['U%d'%j]=np.array([(0,0),(30,0),(30,17.4),(0,17.4)],np.float32); o['V%d'%j]=np.array([(-15,0,0),(15,0,0),(15,0,17.4),(-15,0,17.4)],np.float32); o['F%d'%j]=np.array([(0,1,2),(0,2,3)],np.int32); np.savez(F+'geo/hero_solid.npz',**o)
meshset('hall','hero_tall.npz'); solid(F+'geo/hero_tall.npz'); meshset('hallS','hero_solid.npz'); meshset('slit','slit.npz',skip=('near',),add=[('sill.npz',None,(0,0,0))]); meshset('well','well.npz'); PJ=json.load(open(F+'web/src/paths.json')); _c=PJ['bay']['c'][16]; _n=PJ['lan']; meshset('court','court.npz',bay=True,add=[('lantern.npz',('stand','stand_side'),(_c[0]+_n[0],_n[1],_c[1]+_n[2]))]); meshset('lantern','lantern.npz',skip=('stand','stand_side'))
# the person in the hall: twelve frames of half a step, and standing
p=np.load(F+'geo/walk.npz')
for q in [str(i) for i in range(12)]+['s']:
    V,Fa=p['V_'+q],p['F_'+q]; lo,hi=V.min(0),V.max(0); vq=np.round((V-lo)/(hi-lo)*65535).astype(np.uint16); _,first=np.unique(Fa.ravel(),return_index=True); od=Fa.ravel()[np.sort(first)]; rm=np.zeros(len(V),np.int32); rm[od]=np.arange(len(od)); vq=vq[od]; I=rm[Fa.ravel()]
    put('mesh:w'+q,z(np.diff(vq.astype(np.int32),axis=0,prepend=0).astype(np.int16).T),nv=len(vq),lo=[round(float(x),4) for x in lo],hi=[round(float(x),4) for x in hi],raw=1); put('mesh:w'+q+'I',z(np.diff(I.astype(np.int64),prepend=0).astype(np.int16)),ni=len(I))
# ---- plants
exec('import math\n'+open(F+'bl/green.py').read()[open(F+'bl/green.py').read().index('LEAF={'):].split('\nWOOD=')[0]); WOOD=dict(olive=(.150,.128,.100),vine=(.110,.080,.055))
par=np.load(F+'geo/well_par.npz'); wp={k:float(par[k]) for k in('R','RW','PH','Z0','P','A0','E')}
def hangtop(k,P):
    if k=='slit': return np.full(len(P),6.4)
    if k=='court': return np.full(len(P),24.4)
    a=np.mod(np.arctan2(P[:,0],P[:,1]),2*math.pi); T=2*math.pi; best=np.full(len(P),1e9)
    for t in range(0,8): q=a+t*T; h=wp['Z0']+wp['P']*(q-wp['A0'])/T+wp['PH']; ok=(q>wp['A0'])&(q<wp['E'])&(h>P[:,2]-.25); best=np.where(ok&(h<best),h,best)
    return np.where(best>1e8,P[:,2]+.3,best)
def flex(k,n,P,kd):
    """how far the wind can move it"""
    z_=P[:,2]; h=hangtop(k,P); hang=np.clip((h-z_)/3.2,.02,1)**1.2; foot={'hall':.3,'court':24.35,'slit':4.3}.get(k,0.); tr=np.clip((z_-foot-.5)/4.5,0,1)**1.4; g0=np.where(z_>20,24.35,-.1); gr=np.clip((z_-g0)/1.3,0,1)**1.5*1.2
    if kd is None: return tr if (n in('hall1','hall2','slit_t')) else np.where(z_>24.45,tr,hang) if k=='court' else hang
    return np.where((kd==0)|(kd==5),tr,np.where((kd==4)|(kd==6),np.minimum(gr,1),hang))
def chains(k,n,L,kd):
    """which piece of which blade a leaf of grass is: place in the chain + 8 x number of pieces + 128 where a plume sits on the end; and how far the wind moves its end"""
    from scipy.spatial import cKDTree
    sg=np.zeros(len(L),np.uint8); fe=np.zeros(len(L),np.uint8); i=np.nonzero(kd==4)[0]
    ch=[]
    if not len(i): return sg,fe,ch
    P=L[i,:3].astype(np.float64); E=P+L[i,3:6].astype(np.float64)*(L[i,9:10]/1.10); T=cKDTree(P); d,q=T.query(E,k=3,distance_upper_bound=3e-3); nx=np.full(len(i),-1)
    for c in range(3): ok=(nx<0)&np.isfinite(d[:,c]); qq=np.where(ok,q[:,c],0); ok&=(np.abs(L[i][qq,11]-L[i,11])<1e-5)&(qq!=np.arange(len(i))); nx[ok]=qq[ok]
    J=np.zeros(len(i),int); N=np.ones(len(i),int);
    for h in np.setdiff1d(np.arange(len(i)),nx[nx>=0]):
        c=[h]
        while nx[c[-1]]>=0 and len(c)<8: c.append(nx[c[-1]])
        J[c]=np.arange(len(c)); N[c]=len(c)
        if len(c)>1: ch.append(i[c])
    pl=np.nonzero(kd==6)[0]; f=np.zeros(len(i),bool)
    if len(pl): dd,_=cKDTree(L[pl,:3]).query(E); f=(dd<.03)&(nx<0)
    m=N>1; sg[i[m]]=(J+8*N+128*f)[m].astype(np.uint8); fe[i]=u8(flex(k,n,E.astype(np.float32),kd[i])*255); print('  blades',n,int((J==0).sum()),'pieces',np.unique(N),'with a plume',int(f.sum())); return sg,fe,ch
def octa(v): v=v/np.abs(v).sum(1,keepdims=True); x,y=v[:,0],v[:,1]; s=lambda a: np.where(a>=0,1.,-1.); n=v[:,2]<0; return np.stack([np.where(n,(1-np.abs(y))*s(x),x),np.where(n,(1-np.abs(x))*s(y),y)],1)*.5+.5
def deocta(e): e=e*2-1; v=np.stack([e[:,0],e[:,1],1-np.abs(e[:,0])-np.abs(e[:,1])],1); t=np.maximum(-v[:,2],0); v[:,0]+=np.where(v[:,0]>=0,-t,t); v[:,1]+=np.where(v[:,1]>=0,-t,t); return v/np.linalg.norm(v,axis=1,keepdims=True)
def morton(q):
    q=q.astype(np.uint64); m=np.zeros(len(q),np.uint64)
    for b in range(12):
        for c in range(3): m|=((q[:,c]>>np.uint64(b+4))&np.uint64(1))<<np.uint64(3*b+c)
    return m
u8=lambda a: np.clip(np.round(a),0,255).astype(np.uint8)
def dcode(q): o=[]; 
def thick(k,n,L,E,V,Fc,W,NN):
    """a cypress is dense: a dark heart that no sky is seen through, more and smaller sprays over it, and a leader at the top. light and tone come from the sprays that were counted in Blender"""
    from scipy.spatial import cKDTree
    kd=L[:,12].astype(int); ci=np.nonzero(kd==8)[0]
    if not len(ci): return L,E,V,Fc,W,NN
    sizes={'slit_t':(5000,5000,4500),'court_t':(4200,)*9}[n]; assert sum(sizes)==len(ci); r=np.random.default_rng(4); nl=[L]; ne=[E]; nv=[V]; nf=[Fc]; nw=[W]; nn_=[NN]; o0=len(V); at=0; base=np.array(LEAF[8][0],np.float32)*.55+np.array(LEAF[8][1],np.float32)*.45; wc=np.array(WOOD['olive'],np.float32); q0=[]
    for sz in sizes:
        I=ci[at:at+sz]; at+=sz; A=L[I]; Ea=E[I]; ax=A[:,:2].mean(0); d=A[:,:2]-ax; rr=np.hypot(d[:,0],d[:,1]); an=np.arctan2(d[:,1],d[:,0]); z0,z1=A[:,2].min(),A[:,2].max(); H=z1-z0; R=float(np.quantile(rr,.95)); sl=float(np.median(A[:,9]))
        T=cKDTree(np.concatenate([np.stack([np.cos(an)*R,np.sin(an)*R,A[:,2]*.55],1)])); S_,G_=26,44; zz=np.linspace(z0-.12,z1-.02,G_); aa=np.arange(S_)/S_*2*math.pi; gz,ga=[x.ravel() for x in np.meshgrid(zz,aa,indexing='ij')]; _,nb=T.query(np.stack([np.cos(ga)*R,np.sin(ga)*R,gz*.55],1),k=22); rc=np.quantile(rr[nb],.45,axis=1)*.80; cv=np.stack([ax[0]+np.cos(ga)*rc,ax[1]+np.sin(ga)*rc,gz],1); cv=np.concatenate([cv,[[*ax,z1+.02]]]).astype(np.float32); i=np.arange((G_-1)*S_); j=(i//S_)*S_+(i+1)%S_; f=np.concatenate([np.stack([i,j,j+S_],1),np.stack([i,j+S_,i+S_],1)]); top=(G_-1)*S_; s=np.arange(S_); f=np.concatenate([f,np.stack([top+s,top+(s+1)%S_,np.full(S_,len(cv)-1)],1)]).astype(np.int32)
        li=np.concatenate([Ea[nb].mean(1),Ea[nb[-1:]].mean(1)]); lt=(li[:,0]*.75+li[:,1]*.25)[:,:]*.34*base/wc; cn=np.concatenate([np.stack([np.cos(ga),np.sin(ga),0*ga+.15],1),[[0,0,1.]]]); nv.append(cv); nf.append(f+o0); o0+=len(cv); nw.append(lt.astype(np.float32)); nn_.append(cn.astype(np.float32))
        m=int(sz*.85); p_=r.integers(0,sz,m); B=A[p_].copy(); out=np.stack([np.cos(an[p_]),np.sin(an[p_]),0*p_],1); B[:,:3]+=r.normal(0,.42*sl,(m,3))*np.array([1,1,1.3])+out*r.uniform(-.05,.05,(m,1)); D=B[:,3:6]+r.normal(0,.20,(m,3)); B[:,3:6]=D/np.linalg.norm(D,axis=1,keepdims=True); N=B[:,6:9]+r.normal(0,.30,(m,3)); N-=B[:,3:6]*(N*B[:,3:6]).sum(1,keepdims=True); B[:,6:9]=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6); B[:,9]*=r.uniform(.55,.90,m); B[:,11]=np.clip(B[:,11]+r.normal(.04,.08,m),0,1); nl.append(B); ne.append(Ea[p_]*np.exp(r.normal(0,.13,(m,1,1))).astype(np.float32))
        m=84; p_=np.argsort(-A[:,2])[:60][r.integers(0,60,m)]; B=A[p_].copy(); u=np.sort(r.random(m))**.9; rt=np.quantile(rr[A[:,2]>z1-.55],.80); a_=r.uniform(0,6.283,m); rs=rt*(1-u)**1.25*r.uniform(.35,1.,m); B[:,0]=ax[0]+np.cos(a_)*rs; B[:,1]=ax[1]+np.sin(a_)*rs; B[:,2]=z1-.50+u*(.62+.085*H); D=np.stack([np.cos(a_)*.35*(1-u)+r.normal(0,.16,m),np.sin(a_)*.35*(1-u)+r.normal(0,.16,m),np.ones(m)],1); B[:,3:6]=D/np.linalg.norm(D,axis=1,keepdims=True); N=np.stack([np.cos(a_),np.sin(a_),0*a_],1)+r.normal(0,.35,(m,3)); N-=B[:,3:6]*(N*B[:,3:6]).sum(1,keepdims=True); B[:,6:9]=N/np.linalg.norm(N,axis=1,keepdims=True); B[:,9]=sl*(1.05-.35*u); nl.append(B); ne.append(Ea[p_])
    return np.concatenate(nl).astype(np.float32),np.concatenate(ne),np.concatenate(nv),np.concatenate(nf),np.concatenate(nw),np.concatenate(nn_)
def plants():
    G=np.load(F+'geo/garden.npz')
    for k in('hall','slit','well','court'):
        bf=F+'bake/'+k+'.npz'
        if not os.path.exists(bf): print('no light for',k); continue
        B=np.load(bf)
        for n in sorted({q.split('|')[1] for q in G.files if q.split('|')[0]==k}):
            L,V,Fc=[G['%s|%s|%s'%(k,n,a)] for a in 'LVF']
            if n+'|E' not in B.files or len(B[n+'|E'])!=len(L): print('light is of another garden:',n); continue
            L,E,V,Fc,VW,VN=thick(k,n,L,B[n+'|E'].astype(np.float32),V,Fc,B[n+'|W'].astype(np.float32),B[n+'|N'].astype(np.float64)) if n in('slit_t','court_t') else (L,B[n+'|E'].astype(np.float32),V,Fc,B[n+'|W'].astype(np.float32) if len(V) else None,B[n+'|N'].astype(np.float64) if len(V) else None); kd=L[:,12].astype(int); tn=L[:,11]; f0,f1,b0,b1,t0,t1=[np.array([LEAF[q][j] for q in range(9)],np.float32) for j in range(6)]; mx=lambda a,b: a[kd]+(b[kd]-a[kd])*tn[:,None]
            rf=mx(f0,f1)*E[:,0]+mx(t0,t1)*E[:,1]; rb=mx(b0,b1)*E[:,1]+mx(t0,t1)*E[:,0]; g=float(max(np.quantile(rf,.998),np.quantile(rb,.998))); co=lambda x: u8(np.log2(1+63*np.clip(x/g,0,1))/6*255)
            P=L[:,:3]; lo,hi=P.min(0),P.max(0); q=np.round((P-lo)/(hi-lo)*65535).astype(np.int64); od=np.lexsort((morton(q),kd)); D_=octa(L[:,3:6]); dq=u8(D_*255); Dd=deocta(dq.astype(np.float64)/255); a=np.where(np.abs(Dd[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); s0=np.cross(Dd,a); s0/=np.linalg.norm(s0,axis=1,keepdims=True); n0=np.cross(s0,Dd); N=L[:,6:9]; an=np.mod(np.arctan2((N*s0).sum(1),(N*n0).sum(1))/(2*math.pi),1); ln=float(L[:,9].max())
            planes=[]; qs=q[od]
            for c in range(3): d=np.diff(qs[:,c],prepend=0)&65535; planes+= [(d&255).astype(np.uint8),(d>>8).astype(np.uint8)]
            sg,fe,ch=chains(k,n,L,kd); R=np.concatenate([co(rf),co(rb)],1); RE=np.zeros_like(R)
            for c in ch: # the light runs along a blade without steps: at a joint both pieces have the same
                q_=R[c].astype(np.float32); md=.5*(q_[:-1]+q_[1:]); R[c]=u8(np.concatenate([q_[:1]*.6+md[:1]*.4,md])); RE[c]=u8(np.concatenate([md,q_[-1:]]))
            oth=[(np.round(an*256).astype(int)%256).astype(np.uint8),u8(L[:,9]/ln*255),dq[:,0],dq[:,1],u8(flex(k,n,P,kd)*255),u8(tn*255)]+[R[:,j] for j in range(6)]+[sg,fe]+([RE[:,j] for j in range(6)] if ch else []); planes+=[x[od] for x in oth]; b=zlib.compress(np.concatenate(planes).tobytes(),9); K=[]; ks=kd[od]
            for c in np.unique(ks): i=int(np.argmax(ks==c)); m_=int((ks==c).sum()); K.append(dict(d=int(c),i=i,n=m_,w=round(float(np.median(L[kd==c][:,10]))*(2.3 if c==8 else 1),3),c=[[round(float(v),4) for v in LEAF[int(c)][j]] for j in range(6)]))
            e=dict(**(dict(rb=1) if ch else {}),nl=len(L),lo=[round(float(v),4) for v in lo],hi=[round(float(v),4) for v in hi],ln=round(ln,4),g=round(g,5),k=K,a=len(b)); w=b''
            if len(V):
                wl,wh=V.min(0),V.max(0); q=np.round((V-wl)/np.maximum(wh-wl,1e-4)*65535).astype(np.int64); t=Fc.ravel(); _,fi=np.unique(t,return_index=True); o2=t[np.sort(fi)]; rm=np.zeros(len(V),np.int64); rm[o2]=np.arange(len(o2)); q=q[o2]; I=rm[t]; pl=[]
                for c in range(3): d=np.diff(q[:,c],prepend=0)&65535; pl+=[(d&255).astype(np.uint8),(d>>8).astype(np.uint8)]
                Wc=np.array(WOOD['vine' if n in('slit_b','slit_g','well_g') else 'olive'],np.float32); W_=VW[o2]*Wc; nn=VN[o2]; nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6); oc=u8(octa(nn+1e-9)*255); r=np.random.default_rng(1); tone=np.full(len(o2),.5); C_=np.log2(1+63*np.clip(W_*(tone*2)[:,None]/g,0,1))/6*255; pl+=[u8(flex(k,n,V[o2],None)*255),u8(C_[:,0]),u8(C_[:,1]),u8(C_[:,2]),u8(tone*255),oc[:,0],oc[:,1]]
                nv=len(o2); pad=np.zeros((-13*nv)%4,np.uint8); w=zlib.compress(np.concatenate(pl).tobytes()+np.diff(I,prepend=0).astype(np.int32).tobytes(),9); e.update(nv=nv,wlo=[round(float(v),4) for v in wl],whi=[round(float(v),4) for v in wh],wr=[float(v) for v in Wc])
            put('plant:'+n,b+w,**e); print('plant',n,len(L),len(V),len(b)//1024,len(w)//1024,'KB gain %.3f'%g)
plants()
# ---- fields
g=pickle.load(open(F+'geo/hero_tall.pkl','rb')); fl=haze.field(g,-15,0,15,17.4,.02); put('sdf:hall',z(np.clip(np.round((fl/.8+.5)*255),0,255).astype(np.uint8)),w=fl.shape[1],h=fl.shape[0],r=.8)
fl=np.load(F+'geo/lantern_sdf.npy'); put('sdf:lantern',z(np.clip(np.round((fl/.12*.5+.5)*255),0,255).astype(np.uint8)),w=fl.shape[2],h=fl.shape[1],d=6,r=.12)
# coloured glass in the windows of the six sheets; the sky over them stays open
PAL=np.array([(1,.50,.10),(1,.20,.12),(1,.22,.46),(.16,.50,1.),(.06,.66,.62),(1,.80,.16),(.50,.30,1.),(.28,.78,.26)],np.float32); T=[]; r=np.random.default_rng(8); wht=(1/1.35)**.5
gz=np.load(F+'geo/lantern_glass.npz'); gz=np.unpackbits(gz['open'],axis=1)[:,:fl[0].size].reshape(fl.shape) # where the glazier found his windows. crowns of trees carry no glass
CROWN={2:(.25,.62,.60,1.1),3:(-.185,.50,.185,1.1),4:(.30,.03,.64,.6),5:(.0,.56,.62,1.1)}
for k in range(6):
    op=gz[k].astype(np.uint8); n,lb,st,ce=cv2.connectedComponentsWithStats(op,connectivity=4); hz_,wz_=op.shape; tiny=[i for i in range(1,n) if st[i,4]<=40]; op[np.isin(lb,tiny)]=0; cw=CROWN.get(k,(9,9,9,9)); free=lambda i: cw[0]<ce[i,0]/wz_*1.32-.66<cw[2] and cw[1]<ce[i,1]/hz_*1.09-.05<cw[3]; C=np.full((*op.shape,3),wht,np.float32); m=np.zeros(op.shape,bool)
    for i in range(1,n):
        if 40<st[i,4]<.05*op.size:
            c=PAL[r.integers(0,8)] if r.random()<.62 else np.array([1,.92,.78]); C[lb==i]=wht if free(i) else np.sqrt(np.clip(c,0,1)/1.35*(1.25 if c.min()<.5 else 1)).clip(0,1); m|=lb==i
    src=(op==0)|0>1; sh=np.where(op>0,0,1).astype(np.uint8); _,near=cv2.distanceTransformWithLabels(sh,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(op); lut=np.zeros(near.max()+1,np.int64); lut[near[ys,xs]]=ys*op.shape[1]+xs; C=C.reshape(-1,3)[lut[near]]; T.append(cv2.resize(C,(op.shape[1]//2,op.shape[0]//2),interpolation=cv2.INTER_AREA))
G_=np.vstack(T); o=io.BytesIO(); Image.fromarray((np.clip(G_,0,1)*255+.5).astype(np.uint8)).save(o,'AVIF',quality=82,speed=4,subsampling='4:4:4'); put('glass',o.getvalue(),w=G_.shape[1],h=G_.shape[0])
# ---- frames
L=json.load(open(F+'todo3.json')); film={}; FW=int(os.environ.get('FW','2560'))
for it in L:
    n=it['name']
    if n in('hall_a','hall_s','bay16a'):
        if not key(n+':a',n,it['keys'][0],q_=Q,w=FW): print('no',n)
    elif n=='court_o':
        f=find(n,'1.000')
        if f:
            key('court:o',n,'1.000',w=FW); d_=exr.read(f+'.exr'); t=np.clip(d_['ViewLayer.tau.X'],0,1).astype(np.float32); cv=np.clip(d_.get('ViewLayer.cov.X',(t>.05).astype(np.float32)),0,1).astype(np.float32); sz=(min(1920,t.shape[1]),min(1920,t.shape[1])*t.shape[0]//t.shape[1]//2*2); A_=t.copy(); W_=cv.copy(); out=np.where(cv>.6,t/np.maximum(cv,1e-3),0); ok=cv>.6
            for r_ in(1.5,4,12,40): g_=cv2.GaussianBlur(A_,(0,0),r_*t.shape[1]/1280)/np.maximum(cv2.GaussianBlur(W_,(0,0),r_*t.shape[1]/1280),1e-4); w_=cv2.GaussianBlur(W_,(0,0),r_*t.shape[1]/1280)>.02; k_=(~ok)&w_; out[k_]=g_[k_]; ok|=k_
            q3=np.stack([out,cv,np.clip(np.nan_to_num(d_['ViewLayer.con.X']),0,1)],-1); im=Image.fromarray((np.clip(cv2.resize(q3.astype(np.float32),sz,interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8)); o_=io.BytesIO(); im.save(o_,'AVIF',quality=74,speed=4,subsampling='4:4:4'); put('court:t',o_.getvalue(),w=sz[0],h=sz[1])
    elif n[:6]=='hall_i' or n=='bay16l':
        if find(n,it['keys'][0]): # light that has bounced, without the colour of the wall it lies on
            key(n,n,it['keys'][0],q_=74,w=640,pas='IND',exp=.8 if n[0]=='h' else 1.)
            if n[0]=='h' and find('hall_s','0.000'): key('hall_j'+n[6:],n,it['keys'][0],q_=74,w=640,pas='INF',exp=.8)
    else:
        ks=[]
        for k in it['keys']:
            if key('%s:%s'%(n,k),n,k,q_=Q+(14 if n=='bay' else 0),w=FW if n not in('well_w','well_x','well_u') else 1920): ks.append(k)
        film[n]=ks
        if n=='bay' and find('bay16a','0.000') and find('bay16l','0.000'): # ten in the evening as one picture, for the whole house and for the way there
            cf=CACHE+'b16_%d_%d.npz'%(os.path.getmtime(find('bay16a','0.000')+'.exr'),Q)
            if not os.path.exists(cf):
                fa_,fl_=find('bay16a','0.000'),find('bay16l','0.000'); A_=exr.read(fa_+'.exr'); B_=exr.read(fl_+'.exr'); Po=exr.rgb(B_,'Position').astype(np.float32); hh,ww=Po.shape[:2]; rs=lambda x: cv2.resize(x.astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA); am=rs(exr.rgb(A_,'Combined')); al=rs(exr.rgb(A_,'Diffuse Color')); nn=rs(exr.rgb(A_,'Normal')); al2=exr.rgb(B_,'Diffuse Color').astype(np.float32); bo=exr.rgb(B_,'Combined').astype(np.float32); Gs=lambda x: cv2.GaussianBlur(x,(0,0),2.); irr=Gs(bo)/np.maximum(Gs(al2),1e-3)
                c16=PJ['bay']['c'][16]; ln=PJ['lan']; Lp=np.array([c16[0]+ln[0],ln[1],c16[1]+ln[2]+.13],np.float32); d_=Po-Lp; r2=(d_**2).sum(-1)+1e-6; turn=-math.radians(ln[3]); a_=np.arctan2(d_[...,0],d_[...,1])+turn; k_=np.floor(a_/(math.pi/3)+.5); b_=a_-k_*math.pi/3; AP_,UN_=.4572614,.40; s_=AP_/(np.hypot(d_[...,0],d_[...,1])*np.cos(b_)); u_=np.tan(b_)*AP_/UN_; v_=(d_[...,2]*s_+.13)/UN_; qx,qy=-u_/1.32+.5,(v_+.05)/1.09; H_,W_=fl.shape[1:]; ki=(k_.astype(int)%6); iy,ix_=np.clip((qy*H_).astype(int),0,H_-1),np.clip((qx*W_).astype(int),0,W_-1); f_=fl[ki,iy,ix_]*UN_; V_=np.clip(f_/.003+.5,0,1); V_[(qy<0)]=0; V_[qy>1]=1; V_[(s_>1)&(d_[...,2]<-.04)]=0; gg=np.stack(T)[ki,iy//2%T[0].shape[0],ix_//2%T[0].shape[1]]**2*1.35; gg[(qy<0)|(qy>1)]=1
                L_=-d_/np.sqrt(r2)[...,None]; nl=np.maximum((nn*L_).sum(-1),0); col=am+al*(irr*1.+30*np.array([1.,.80,.58],np.float32)*gg*(nl*V_/r2/math.pi)[...,None])*(Po[...,1:2]>.02); mk=rs(np.clip(np.nan_to_num(A_['ViewLayer.con.X']),0,1)); st_=((np.abs(Po[...,0]-Lp[0])<.46)&(np.abs(Po[...,1]-Lp[1])<.46)&(Po[...,2]<Lp[2]+.02)&(np.abs(nn[...,2])<.5)).astype(np.float32); st_=cv2.dilate(st_,np.ones((5,5),np.uint8)); mk=np.minimum(mk,1-st_); M_=np.load(fa_+'.npy'); l=lum(col); g=float(np.clip(.20/np.exp(np.log(np.clip(l,1e-4,8)).mean()),.05,40.)); a,b=frame(col*g,Q+4); np.savez(cf,b=np.frombuffer(a+b,np.uint8),k=np.frombuffer(grey_((np.clip(cv2.resize(mk,(768,420),interpolation=cv2.INTER_AREA),0,1)*255+.5).astype(np.uint8),50),np.uint8),m=json.dumps(dict(m=[round(float(x),5) for x in M_[:3].ravel()],e=round(g,5),x=round(g,4),w=ww,h=hh,a=len(a),bw=BW,bh=BH,**{k:round(v,6) for k,v in json.load(open(fa_+'.json')).items()})))
            d=np.load(cf,allow_pickle=True); put('mask:16',d['k'].tobytes()); put('bay:16',d['b'].tobytes(),**json.loads(str(d['m']))); ks.append('16')
ix['film']=film; j=json.dumps(ix,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); open(OUT,'wb').write(len(j).to_bytes(4,'little')+j+D); print('assets %.2f MB'%(len(D)/1e6),{k:len(v) for k,v in film.items()}); print({k:v//1024 for k,v in size.items()})
