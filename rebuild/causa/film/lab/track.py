# what the player knows about every picture besides the picture: what is where and how far. track.py name -> enc/name.trk + enc/name.json
import math,sys,json,zlib,struct,numpy as np,os,cv2; sys.path.insert(0,'/home/claude/w/blend'); from see import load
A='/home/claude/w/bh/claude-blend/out/re_causa/film/'
CLS={0:2,1:2,2:2,3:2,11:3,10:4,12:4,13:4,14:4,15:4}; CLS.update({20+i:5+i for i in range(12)}); CLS.update({40+i:17+i for i in range(12)}) # renderer's number -> 2 stands still, 3 disc, 4 beam and sign, 5.. slabs, 17.. whatever else moves
def rd(p):
    ch=load(p); z=[v for q,v in ch.items() if 'Depth' in q][0].astype(np.float64); i=np.rint([v for q,v in ch.items() if 'Index' in q][0]).astype(int)
    if BIG and z.shape[0]>z.shape[1] and z.shape[0] not in (1792,448): z=cv2.resize(z,(896,1792),interpolation=cv2.INTER_NEAREST); i=cv2.resize(i.astype(np.int32),(896,1792),interpolation=cv2.INTER_NEAREST).astype(int)
    return z,i
BIG=bool(os.environ.get('RAW')); RAW=os.environ.get('RAW','raw/')
COLS=[5.2,6.6,8.3,7.2,9.6,11.0,9.0,6.1,3.4,4.6,6.9,9.2,11.6]
def shade(m,X,Y): # for a spot of sand: how high above it is the edge that keeps the sun away. The shadow moves by that height
    el,az=np.radians(m['sun'][0]),np.radians(m['sun'][1]); ux,uy=np.sin(az),np.cos(az); T=np.tan(el); best=np.full(X.shape,1e9); h=np.zeros(X.shape)
    B=[(600+6.4+(i-6)*4.15,86.+4.2*np.sin((i-6)*.42),.875,.88,hh) for i,hh in enumerate(COLS)]+([(606.4,51.6,5.2,.5,7.3)] if TALL else [(600-6.4,66.,5.6,.55,7.4),(600+19.4,66.,5.6,.55,7.4)])
    for bx,by,hx,hy,hh in B:
        dx,dy=bx-X,by-Y; al=dx*ux+dy*uy; ac=np.abs(dx*uy-dy*ux); w=abs(hx*uy)+abs(hy*ux)+.45; ok=(al>-.2)&(ac<w)&(al*T<hh+.45*T+.12)&(al<best); best=np.where(ok,al,best); h=np.where(ok,np.maximum(al,0)*T,h)
    return h
_N={}
def tide_line(Y0): # where the edge of the water runs, every four metres across
    if not _N: src=open('lib.py').read(); a=src.index('def _h('); b=src.index('def fbm('); exec('import numpy as np\nf32=np.float32\n'+src[a:b],_N)
    n=_N['noise']; x=614.7+np.arange(-16.,17.,4.); return [round(float(v),2) for v in Y0+1.5*n(x/9.,x*0+Y0*.045,97)+.55*n(x/2.9,x*0+Y0*.09,98)]
def tide_near(m,X,Y): # 1 on the edge of the water, less and less on both sides of it
    if not _N: src=open('lib.py').read(); a=src.index('def _h('); b=src.index('def fbm('); exec('import numpy as np\nf32=np.float32\n'+src[a:b],_N)
    n=_N['noise']; Y0=m['tide']; x=X.astype(np.float64); fr=Y0+1.5*n(x/9.,x*0+Y0*.045,97)+.55*n(x/2.9,x*0+Y0*.09,98)+.12*n(x/.7,x*0+Y0*.2,99); r=Y-fr; s=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1)); return s(-.75,-.25,r)*s(1.9,.45,r)
_G={}
def bed(name): # how high the sand stands at a place, the same functions that made it
    if not _G:
        src=open('lib.py').read(); a=src.index('def _h('); b=src.index('# ---------------------------------------------------------------- meshes'); exec('import numpy as np\nf32=np.float32\n'+src[a:b],_G)
        for fn,k,e in (('world.py','def land(','def ground('),('journey.py','BO=','COLS='),('s_sand.py','def shore(','def dug('),('s_dusk.py','def flats(','c_=CFG')): q=open(fn).read(); a=q.index(k); exec(q[a:q.index(e,a)],_G)
    n=name.replace('pt_',''); return _G['land2'] if n in('bowl','sun','gates') else _G['shore'] if n=='sand' else _G['flats'] if n=='dusk' else _G['land']
def film_(name,X,Y,eye): # a thin sheet of water on the sand, seen from far enough, is a mirror and moves like one
    d=np.hypot(X-eye[0],Y-eye[1]); ok=(d>4*eye[2])&(d<600)&np.isfinite(X); o=np.zeros(X.shape,np.float32)
    if ok.any(): h=bed(name)(X[ok].astype(np.float64),Y[ok].astype(np.float64)); o[ok]=(1-ss_(.0015,.018,h))*ss_(4*eye[2],9*eye[2],d[ok])
    if name.endswith('dusk'): ok=np.isfinite(X)&(d<600); h=bed(name)(X[ok].astype(np.float64),Y[ok].astype(np.float64)); o[ok]=np.maximum(o[ok],1-ss_(-.014,-.002,h)) # at night the bottom is not seen: what is under water is a mirror
    return o
def drift(name,m,X,Y):
    if 'sun' in m and name.endswith('sun') and m.get('s_',0)>0: return shade(m,X,Y)
    if 'tide' in m: return tide_near(m,X,Y)
    return None
TALL=False; WET=not os.environ.get('NOWET')
STEP=2 # 1/64 of an octave is enough
BEAM=('hero2','final','pt_hero','pt_final')
ROD={'hero2':4,'hero':4,'fall':4,'final':4} # thin rods go with what they are welded to
def front(z,c): # in every tile the nearest thing wins, even if only a hair of it is there: so nothing is torn off when the tiles fly apart
    H,W=z.shape; far=np.float32(1e12); bz=np.full((H//4,W//4),far,np.float32); bc=np.zeros((H//4,W//4),np.uint8); K=np.ones((8,8),np.uint8)
    for q in np.unique(c):
        if q<2: continue
        e=cv2.erode(np.where(c==q,z,far).astype(np.float32),K,borderType=cv2.BORDER_REPLICATE)[2::4,2::4]; t=e<bz; bz=np.where(t,e,bz); bc=np.where(t,q,bc)
    m=(c[2::4,2::4]==bc)&(z[2::4,2::4]<bz*1.12); return np.where(m,z[2::4,2::4],bz),bc.astype(np.uint8) # the middle of the tile knows better, if it is the same thing
def ss_(a,b,v): q=np.clip((v-a)/(b-a),0,1); return q*q*(3-2*q)
def wake(m,z,i,down=False): # on the avenue the spray has the number of the wheel that throws it: they are told apart by where they are
    H,W=z.shape; C=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x,y); P=[C[r][3]+(X*C[r][0]+Y*C[r][1]-C[r][2])*z for r in range(3)]; M=np.array(m['obj']['11']); w=np.arctan2(M[1][0],M[0][0]); n=.10*np.sin(2*w)
    q0,q1,q2=P[0]-M[0][3],P[1]-M[1][3],(-P[2] if down else P[2])-2.5; u=q0*np.cos(w)+q1*np.sin(w); v=-q0*np.sin(w)+q1*np.cos(w); return (i==11)&~((np.abs(v*np.cos(n)+q2*np.sin(n))<.53)&(np.hypot(u,q2*np.cos(n)-v*np.sin(n))<2.70))
_J={}
def frozen(raw,k): # the moment stands still: nothing but the camera moves between this picture and its neighbours
    def g(q):
        p=raw+'%04d.json'%q
        if q not in _J: _J[q]=json.load(open(p)).get('t') if os.path.exists(p) else None
        return _J[q]
    return g(k) is not None and (g(k)==g(k-1) or g(k)==g(k+1))
from lab import eyes as EYE
def pack(name,frames=None,clean=0):
    global TALL; TALL=name.startswith('pt_'); AV=name.endswith('avenue'); LO=.3 if AV else 8.; SP,SM=31,127 if AV else 66
    raw,ax=RAW+name+'/',A+name+'_aux/'; has=lambda p:os.path.exists(p); K=frames or sorted({int(f[:4]) for d in ([raw] if os.path.isdir(raw) else [ax]) for f in os.listdir(d) if f.endswith('.json')}); out=[]; meta=[]; pc=pz=None; lut=np.array([CLS.get(v,2) for v in range(64)],np.uint8); lut[50]=ROD.get(name,2)
    for k in K:
        big=has(raw+'%04d.exr'%k); d=raw if big else ax; m=json.load(open(d+'%04d.json'%k)); z,i=rd(d+('%04d.exr' if big else '%04d_a.exr')%k); cp=A+name+'_c/%04d_c.exr'%k
        if has(cp): zc,ic=rd(cp); si=((i>=12)&(i<=15))|(i==50); si=cv2.dilate(si.astype(np.uint8),np.ones((5,5),np.uint8))>0; z=np.where(si,zc,z); i=np.where(si,ic,i)
        if big and name=='fall' and not (i==2).any() and k<=10: # the first pictures of the fall did not number the water yet
            h_,w_=z.shape; C=np.array(m['cam']); a=36/m['lens']; xx=((np.arange(w_)+.5)/w_-.5+m['shift'][0])*a; yy=(.5-(np.arange(h_)+.5)/h_)*a*h_/w_+m['shift'][1]*a; X_,Y_=np.meshgrid(xx,yy); dz=X_*C[2][0]+Y_*C[2][1]-C[2][2]; zg=np.where(dz<-1e-6,-C[2][3]/np.minimum(dz,-1e-6),1e9); i=np.where((i==0)&(np.abs(zg/np.maximum(z,1e-3)-1)<.05),2,i)
        bp=(raw if has(raw+'%04d_b.exr'%k) else ax)+'%04d_b.exr'%k; zb,ib=rd(bp) if has(bp) else (np.full((z.shape[0]//4,z.shape[1]//4),6e4),np.zeros((z.shape[0]//4,z.shape[1]//4),int)); zb,ib=zb[:,::-1],ib[:,::-1]; fz=None
        if has(bp): # the foot of a stone goes on under the ground, and from there the mirrored camera can run into it: an image cannot be nearer than the water it lies in
            h_,w_=zb.shape; C=np.array(m['cam']); a=36/m['lens']; xx=((np.arange(w_)+.5)/w_-.5+m['shift'][0])*a; yy=(.5-(np.arange(h_)+.5)/h_)*a*h_/w_+m['shift'][1]*a; X_,Y_=np.meshgrid(xx,yy); dz=X_*C[2][0]+Y_*C[2][1]-C[2][2]; bad=(dz<-1e-6)&(zb<-C[2][3]/np.minimum(dz,-1e-6)*.96); zb=np.where(bad,6e4,zb); ib=np.where(bad,0,ib)
        if AV and clean: i=np.where(wake(m,z,i),0,i); ib=np.where(wake(m,zb,ib,True),0,ib)
        if big:
            ii=np.clip(i,0,63); cf=np.where((z>5.5e4)|(ii==1)|(ii==2),0,lut[ii]); cf=np.where((ii==0)&(z<clean),0,cf) if clean else cf; fz,fc=front(np.minimum(z,1e9),cf); Z_=z; z,i=z[2::4,2::4],i[2::4,2::4]
        H,W=z.shape
        thick=None
        if clean: # the spray: how much of it is in every tile, how far it is on the average, and what stands behind it
            spf=((ii==0)&(Z_<clean)&(Z_>LO)).astype(np.float32); cov=cv2.resize(spf,(W,H),interpolation=cv2.INTER_AREA); lgz=cv2.resize(spf*np.log(np.clip(Z_,.1,1e4)).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); n_=cv2.GaussianBlur(cov,(0,0),2.6); lz=np.exp(cv2.GaussianBlur(lgz,(0,0),2.6)/np.maximum(n_,1e-5)); thick=ss_(.34,.86,n_) if AV and k<12 else ss_(.10,.60,n_)
        s2=(i==50)|(((i==0)&(z<clean)) if clean else False)
        if s2.any(): # what is behind the rods and the spray
            z2,i2=z.copy(),i.copy()
            for _ in range(60):
                if not s2.any(): break
                for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): a_,b_,c_=np.roll(z2,(dy,dx),(0,1)),np.roll(i2,(dy,dx),(0,1)),np.roll(s2,(dy,dx),(0,1)); t=s2&~c_; z2[t]=a_[t]; i2[t]=b_[t]; s2=s2&~t
            z,i=z2,i2
        cls=np.where(z>5.5e4,0,lut[np.clip(i,0,63)]).astype(np.uint8); wat=i==2; flat=(i==1)|(i==2)
        if fz is not None:
            C=np.array(m['cam']); a=36/m['lens']; xx=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; yy=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X_,Y_=np.meshgrid(xx,yy); dz=X_*C[2][0]+Y_*C[2][1]-C[2][2]; zg=np.where(dz<-1e-6,-C[2][3]/np.minimum(dz,-1e-6),1e6); wx=C[0][3]+(X_*C[0][0]+Y_*C[0][1]-C[0][2])*zg; wy=C[1][3]+(X_*C[1][0]+Y_*C[1][1]-C[1][2])*zg
            s1=cv2.resize((ii==1).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); fm=film_(name,np.where(s1>0,wx,np.inf),wy,(C[0][3],C[1][3],C[2][3])) if WET else 0.
            a_=cv2.GaussianBlur(cv2.resize((ii==2).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)+s1*fm,(0,0),1.7); b_=cv2.GaussianBlur(s1*(1-fm),(0,0),1.7); wat=np.where(flat,a_>.28*(a_+b_),False)&(not(name.endswith('sand') and k>=36)); i=np.where(flat,np.where(wat,2,1),i); cls=np.where(flat,2,cls).astype(np.uint8) # wet sand: whole areas are water or sand, not every grain by itself
        cm=np.where(zb>5.5e4,0,lut[np.clip(ib,0,63)]); cm=np.where((ib==0)&(zb<clean),0,cm) if clean else cm; cm=np.where(cm>2,cm+32,cm); cls=np.where(wat,cm+64,cls).astype(np.uint8); zz=np.where(wat,zb,z)
        C=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x,y); dz=X*C[2][0]+Y*C[2][1]-C[2][2]; zg=np.where(dz<-1e-6,-C[2][3]/np.minimum(dz,-1e-6),1e9); g=(i==1)&(np.abs(zg/z-1)<(.12 if fz is not None else .06)); cls[g]=1 # the plane of the beach needs no numbers
        if fz is not None: base=np.where(((cls&64)>0)|((cls&31)==1),zg,np.where((cls&31)==0,1e9,zz)); t=(fc>1)&(fz<base*.992); cls=np.where(t,fc,cls).astype(np.uint8); zz=np.where(t,fz,zz)
        if thick is not None: # the same spray in the mirror of the water
            sb=((ib==0)&(zb<clean)&(zb>LO)).astype(np.float32); nb=cv2.GaussianBlur(sb,(0,0),3.); tb=ss_(.03,.40,nb)*((cls&64)>0); lb=np.exp(cv2.GaussianBlur(sb*np.log(np.clip(zb,1.,1e4)).astype(np.float32),(0,0),3.)/np.maximum(nb,1e-5)); bg=np.where((cls&63)==0,3900.,np.where((cls&31)==1,20.,zz)); t=tb>.05; zz=np.where(t,1./(tb/lb+(1-tb)/bg),zz); cls=np.where(t,SM,cls).astype(np.uint8)
        if thick is not None: # the spray lies over everything without a seam: class 31 is a cloth, its tiles hold each other by the corners
            bgz=np.where((cls&31)==0,4000.,np.where((cls&31)==1,np.minimum(zg,4000.),zz)); bgz=np.where((cls&64)>0,np.minimum(zg,4000.),bgz); tk=np.where((cls&95)==0,ss_(.34,.86,n_) if AV and k<12 else ss_(.010,.085,n_),thick); mixed=1./(tk/lz+(1-tk)/bgz); thick=np.where((cls&95)==0,np.maximum(thick,np.where(n_>.010,.02,0)),thick); ob=(cls==3)|(cls==4)|((cls<32)&(cls>4))|((cls==2)&(zz<500)); t=np.where(ob|cv2.dilate(ob.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool),thick>.55,thick>.015); zz=np.where(t,mixed,zz); cls=np.where(t,31,cls).astype(np.uint8)
        zf=np.where((cls&31)==0,1e9,np.where((cls&31)==1,zg,zz)); zn,cn=zf.copy(),cls.copy() # whatever stands in front takes a thin rim of what is behind it along, so that no edge is ever cut
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                if dx or dy: a_,b_=np.roll(zf,(dy,dx),(0,1)),np.roll(cls,(dy,dx),(0,1)); t=((b_&31)>=2)&(b_!=31)&(a_<zn*.985)&(((b_^cls)&64)==0); t=t&((cls&64)>0) if fz is not None else t; zn=np.where(t,a_,zn); cn=np.where(t,b_,cn)
        cls=cn.astype(np.uint8); zz=np.where((cls&31)>=2,zn,zz)
        if TALL: # a sliver of something close by on the very edge of the picture: what it is cannot be told from here, it is left to the next picture
            far_=np.where((cls&31)==0,1e9,np.where((cls&31)==1,zg,zz))
            q_=range(13 if name=='pt_final' else 2,-1,-1)
            for a0,b0_ in [((slice(None),c),(slice(None),c+1)) for c in q_]+[((slice(None),W-1-c),(slice(None),W-2-c)) for c in q_]: t=(far_[a0]<4.)&(far_[b0_]>far_[a0]*1.6)&((cls[a0]&31)==2); cls[a0]=np.where(t,cls[b0_],cls[a0]); zz[a0]=np.where(t,zz[b0_],zz[a0]); far_[a0]=np.where(t,far_[b0_],far_[a0])
        if name in BEAM and big and (has(cp) or name.startswith('pt_')): # the face of the beam is a picture of its own: the tiles on its upper edge and at its ends belong to what is behind it
            fr=cv2.resize((ii==10).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); up,dn=np.roll(fr,2,0),np.roll(fr,-2,0); r_=(cls==4)&(fr<.999)&(up<dn-.2); r_|=(cls==4)&(np.roll(fr,1,0)<.001); fl=r_.copy()
            for _ in range(4):
                if not fl.any(): break
                for dy,dx in ((1,0),(0,1),(0,-1)): c1,z1,f1=np.roll(cls,(dy,dx),(0,1)),np.roll(zz,(dy,dx),(0,1)),np.roll(fl,(dy,dx),(0,1)); t=fl&~f1&(c1!=4); cls=np.where(t,c1,cls).astype(np.uint8); zz=np.where(t,z1,zz); fl=fl&~t
        gx=C[0][3]+(X*C[0][0]+Y*C[0][1]-C[0][2])*np.minimum(zg,900); gy=C[1][3]+(X*C[1][0]+Y*C[1][1]-C[1][2])*np.minimum(zg,900); hd=drift(name,m,gx,gy); tid='tide' in m; hd=np.zeros(z.shape) if hd is None else np.where((cls==1)|(tid&(cls>=64)&(np.abs(zg)<200)),hd,0); hq=np.clip(np.rint(hd*64),0,4095); cls=np.where(hq>0,(cls&64)|129,cls).astype(np.uint8)
        L=np.where(hq>0,hq,np.where((cls&31)>=2,np.clip(np.rint((np.log2(np.clip(zz,.25,4000))*128+256)/STEP)*STEP,0,4095),0)).astype(np.int32)
        def enc(c,l): # each pixel against the one on the left, or against the picture before
            r=l.copy(); r[:,1:]-=l[:,:-1]; r=r.astype(np.int16); return zlib.compress(np.concatenate([np.diff(c,axis=1,prepend=c[:,:1]*0).astype(np.uint8).ravel(),(r&255).astype(np.uint8).ravel(),((r>>8)&255).astype(np.uint8).ravel()]).tobytes(),9)
        b0=b'\0'+enc(cls,L); best=b0
        if pc is not None:
            q=(L-pz).astype(np.int16); b1=b'\1'+zlib.compress(np.concatenate([(cls^pc).ravel(),(q&255).astype(np.uint8).ravel(),((q>>8)&255).astype(np.uint8).ravel()]).tobytes(),9); best=min(b0,b1,key=len)
        out.append(best); pc,pz=cls,L; f=lambda M:[round(v,6) for r in M[:3] for v in r]
        meta.append(dict(k=k,c=f(m['cam']),a=round(a,6),s=[round(v,6) for v in m['shift']],o={**{str(CLS[int(q)]):f(M) for q,M in m['obj'].items()},**({'31':f(m['obj']['11'])} if AV else {})},**({'ui':f(m['ui'])} if 'ui' in m else {}),**({'e':round(EYE(name+'/',k),3)} if EYE(name+'/',k) else {}),**({'d':[round(-math.sin(math.radians(m['sun'][1]))/math.tan(math.radians(m['sun'][0])),5),round(-math.cos(math.radians(m['sun'][1]))/math.tan(math.radians(m['sun'][0])),5)]} if name.endswith('sun') else {'d':[0,round(m['tide'],4)],'w':tide_line(m['tide'])} if 'tide' in m else {}),**{q:m[q] for q in ('X','t','v','th','phi','sun','s_','tide') if q in m}))
    open('enc/%s.trk'%name,'wb').write(struct.pack('<%dI'%(len(out)+1),len(out),*[len(b) for b in out])+b''.join(out)); json.dump(meta,open('enc/%s.json'%name,'w'),separators=(',',':')); print(name,len(out),'track KB',sum(map(len,out))//1024,'per frame',round(sum(map(len,out))/len(out)/1024,1),'json',os.path.getsize('enc/%s.json'%name)//1024)
if __name__=='__main__': pack(sys.argv[1],clean=int(sys.argv[2]) if len(sys.argv)>2 else 0)
