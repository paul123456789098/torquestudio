# what the player knows about every picture besides the picture: what is where and how far. track.py name -> enc/name.trk + enc/name.json
import math,sys,json,zlib,struct,numpy as np,os,cv2; sys.path.insert(0,'/home/claude/w/blend'); from see import load
A='/home/claude/w/bh/claude-blend/out/re_causa/film/'
CLS={0:2,1:2,2:2,3:2,11:3,10:4,12:4,13:4,14:4,15:4}; CLS.update({20+i:5+i for i in range(12)}); CLS.update({40+i:17+i for i in range(12)}) # renderer's number -> 2 stands still, 3 disc, 4 beam and sign, 5.. slabs, 17.. whatever else moves
def rd(p):
    ch=load(p); z=[v for q,v in ch.items() if 'Depth' in q][0].astype(np.float64); i=np.rint([v for q,v in ch.items() if 'Index' in q][0]).astype(int); return z,i
COLS=[5.2,6.6,8.3,7.2,9.6,11.0,9.0,6.1,3.4,4.6,6.9,9.2,11.6]
def shade(m,X,Y): # for a spot of sand: how high above it is the edge that keeps the sun away. The shadow moves by that height
    el,az=np.radians(m['sun'][0]),np.radians(m['sun'][1]); ux,uy=np.sin(az),np.cos(az); T=np.tan(el); best=np.full(X.shape,1e9); h=np.zeros(X.shape)
    B=[(600+6.4+(i-6)*4.15,86.+4.2*np.sin((i-6)*.42),.875,.88,hh) for i,hh in enumerate(COLS)]+[(600-6.4,66.,4.9,.55,6.55),(600+19.4,66.,4.9,.55,6.55)]
    for bx,by,hx,hy,hh in B:
        dx,dy=bx-X,by-Y; al=dx*ux+dy*uy; ac=np.abs(dx*uy-dy*ux); w=abs(hx*uy)+abs(hy*ux)+.45; ok=(al>-.2)&(ac<w)&(al*T<hh+.45*T+.12)&(al<best); best=np.where(ok,al,best); h=np.where(ok,np.maximum(al,0)*T,h)
    return h
_N={}
def tide_near(m,X,Y): # 1 on the edge of the water, less and less on both sides of it
    if not _N: src=open('lib.py').read(); a=src.index('def _h('); b=src.index('def fbm('); exec('import numpy as np\nf32=np.float32\n'+src[a:b],_N)
    n=_N['noise']; Y0=m['tide']; x=X.astype(np.float64); fr=Y0+1.5*n(x/9.,x*0+Y0*.045,97)+.55*n(x/2.9,x*0+Y0*.09,98)+.12*n(x/.7,x*0+Y0*.2,99); r=Y-fr; s=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1)); return s(-.75,-.25,r)*s(1.9,.45,r)
def drift(name,m,X,Y):
    if 'sun' in m and name=='sun' and m.get('s_',0)>0: return shade(m,X,Y)
    if 'tide' in m: return tide_near(m,X,Y)
    return None
def pack(name,frames=None,clean=0):
    d='raw/'+name+'/' if any(f.endswith('_b.exr') for f in (os.listdir('raw/'+name) if os.path.isdir('raw/'+name) else [])) else A+name+'_aux/'; K=frames or sorted(int(f[:4]) for f in os.listdir(d) if f.endswith('.json')); out=[]; meta=[]; pc=pz=None
    for k in K:
        m=json.load(open(d+'%04d.json'%k)); own=os.path.exists(d+'%04d_a.exr'%k); z,i=rd(d+('%04d_a.exr' if own else '%04d.exr')%k); zb,ib=rd(d+'%04d_b.exr'%k); zb,ib=zb[:,::-1],ib[:,::-1]
        if not own: z,i=z[2::4,2::4],i[2::4,2::4]
        H,W=z.shape
        if (i==50).any(): # thin rods: what is behind them
            z2,i2,s2=z.copy(),i.copy(),i==50
            for _ in range(12):
                if not s2.any(): break
                for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): a_,b_,c_=np.roll(z2,(dy,dx),(0,1)),np.roll(i2,(dy,dx),(0,1)),np.roll(s2,(dy,dx),(0,1)); t=s2&~c_; z2[t]=a_[t]; i2[t]=b_[t]; s2=s2&~t
            z,i=z2,i2
        if clean: # thin spray says nothing about distance: what is behind it does
            sp=((i==0)&(z<clean)).astype(np.float32); n_=cv2.GaussianBlur(sp,(0,0),2.2); lz=np.exp(cv2.GaussianBlur(sp*np.log(np.clip(z,.1,1e4)).astype(np.float32),(0,0),2.2)/np.maximum(n_,1e-4)); thick=n_>.30; z2,i2,s2=z.copy(),i.copy(),sp>0
            for _ in range(40):
                if not s2.any(): break
                for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): a_,b_,c_=np.roll(z2,(dy,dx),(0,1)),np.roll(i2,(dy,dx),(0,1)),np.roll(s2,(dy,dx),(0,1)); t=s2&~c_; z2[t]=a_[t]; i2[t]=b_[t]; s2=s2&~t
            z=np.where(thick,np.minimum(lz,z2),z2); i=np.where(thick,0,i2)
        cls=np.zeros(z.shape,np.uint8); lut=np.vectorize(lambda v:CLS.get(v,2)); cls=np.where(z>1e5,0,lut(i)).astype(np.uint8); wat=i==2; cm=np.where(zb>1e5,0,lut(ib)); cm=np.where(cm>2,cm+32,cm); cls=np.where(wat,cm+64,cls).astype(np.uint8); zz=np.where(wat,zb,z)
        C=np.array(m['cam']); a=36/m['lens']; x=((np.arange(W)+.5)/W-.5+m['shift'][0])*a; y=(.5-(np.arange(H)+.5)/H)*a*H/W+m['shift'][1]*a; X,Y=np.meshgrid(x,y); dz=X*C[2][0]+Y*C[2][1]-C[2][2]; zg=np.where(dz<-1e-6,-C[2][3]/np.minimum(dz,-1e-6),1e9); g=(i==1)&(np.abs(zg/z-1)<.06); cls[g]=1 # the plane of the beach needs no numbers
        zf=np.where((cls&31)==0,1e9,np.where((cls&31)==1,zg,zz)); zn,cn=zf.copy(),cls.copy() # whatever stands in front takes a thin rim of what is behind it along, so that no edge is ever cut
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                if dx or dy: a_,b_=np.roll(zf,(dy,dx),(0,1)),np.roll(cls,(dy,dx),(0,1)); t=((b_&31)>=2)&(a_<zn*.985)&(((b_^cls)&64)==0); zn=np.where(t,a_,zn); cn=np.where(t,b_,cn)
        cls=cn.astype(np.uint8); zz=np.where((cls&31)>=2,zn,zz)
        gx=C[0][3]+(X*C[0][0]+Y*C[0][1]-C[0][2])*np.minimum(zg,900); gy=C[1][3]+(X*C[1][0]+Y*C[1][1]-C[1][2])*np.minimum(zg,900); hd=drift(name,m,gx,gy); tid='tide' in m; hd=np.zeros(z.shape) if hd is None else np.where((cls==1)|(tid&(cls>=64)&(np.abs(zg)<200)),hd,0); hq=np.clip(np.rint(hd*64),0,4095); cls=np.where(hq>0,(cls&64)|129,cls).astype(np.uint8)
        L=np.where(hq>0,hq,np.where((cls&31)>=2,np.clip(np.rint(np.log2(np.clip(zz,.25,4000))*128+256),0,4095),0)).astype(np.int32)
        def enc(c,l): # each pixel against the one on the left, or against the picture before
            r=l.copy(); r[:,1:]-=l[:,:-1]; r=r.astype(np.int16); return zlib.compress(np.concatenate([np.diff(c,axis=1,prepend=c[:,:1]*0).astype(np.uint8).ravel(),(r&255).astype(np.uint8).ravel(),((r>>8)&255).astype(np.uint8).ravel()]).tobytes(),9)
        b0=b'\0'+enc(cls,L); best=b0
        if pc is not None:
            q=(L-pz).astype(np.int16); b1=b'\1'+zlib.compress(np.concatenate([(cls^pc).ravel(),(q&255).astype(np.uint8).ravel(),((q>>8)&255).astype(np.uint8).ravel()]).tobytes(),9); best=min(b0,b1,key=len)
        out.append(best); pc,pz=cls,L; f=lambda M:[round(v,6) for r in M[:3] for v in r]
        meta.append(dict(k=k,c=f(m['cam']),a=round(a,6),s=[round(v,6) for v in m['shift']],o={str(CLS[int(q)]):f(M) for q,M in m['obj'].items()},**({'ui':f(m['ui'])} if 'ui' in m else {}),**({'d':[round(-math.sin(math.radians(m['sun'][1]))/math.tan(math.radians(m['sun'][0])),5),round(-math.cos(math.radians(m['sun'][1]))/math.tan(math.radians(m['sun'][0])),5)]} if name=='sun' else {'d':[0,round(m['tide'],4)]} if 'tide' in m else {}),**{q:m[q] for q in ('X','t','v','th','phi','sun','s_','tide') if q in m}))
    open('enc/%s.trk'%name,'wb').write(struct.pack('<%dI'%(len(out)+1),len(out),*[len(b) for b in out])+b''.join(out)); json.dump(meta,open('enc/%s.json'%name,'w'),separators=(',',':')); print(name,len(out),'track KB',sum(map(len,out))//1024,'per frame',round(sum(map(len,out))/len(out)/1024,1),'json',os.path.getsize('enc/%s.json'%name)//1024)
if __name__=='__main__': pack(sys.argv[1],clean=int(sys.argv[2]) if len(sys.argv)>2 else 0)
