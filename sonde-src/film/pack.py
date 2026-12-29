# from film plates to what the page carries: coded pictures, distance maps, one index
import numpy as np, cv2, os, sys, json, OpenEXR, subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/claude/work/film')
from lab import enc,avif,gray,packz,near,calm
OUT='/home/claude/work/film/out/'; AS=os.environ.get('AS','/home/claude/work/film/site/assets/'); os.makedirs(AS,exist_ok=True)
def parts(p):
    o={}
    for q in OpenEXR.File(OUT+p+'.exr').parts:
        for n,c in q.channels.items(): o[n[:-2] if n.endswith('.V') else n]=np.maximum(np.nan_to_num(np.ascontiguousarray(c.pixels.astype(np.float32)),nan=0,posinf=0),0)
    return {k:(v[...,:3] if v.ndim==3 else v) for k,v in o.items()}
def zparts(p):
    o={}
    for q in OpenEXR.File(OUT+p+'.exr').parts:
        for n,c in q.channels.items():
            m=n.split('.',1)[1] if n.startswith('ViewLayer.') else n
            if m.startswith('Depth'): o['Depth']=np.nan_to_num(np.ascontiguousarray(c.pixels.astype(np.float32)),posinf=1e10)
            elif m.startswith(('Id','Object Index','IndexOB')): o['Id']=np.ascontiguousarray(c.pixels.astype(np.float32))
    return o
def lines(z):
    """only lone specks go, thin rods and cables keep their distance"""
    iz=(1/np.maximum(z,1e-3)).astype(np.float32); p=np.pad(iz,1,mode='edge'); n=np.zeros(iz.shape,int); H,W=iz.shape
    for y in(-1,0,1):
        for x in(-1,0,1):
            if x or y: n+=np.abs(p[1+y:H+1+y,1+x:W+1+x]-iz)<.06*iz
    return 1/np.maximum(np.where(n>=2,iz,cv2.medianBlur(iz,3)),1e-12)
def flat(a,sc=.12,ss=8.,r=15):
    """walls and paint become calm, every edge stays: brightness steps finer than sc stops are ironed out"""
    if not sc: return a
    l=np.log2(np.maximum(a,2e-4)).astype(np.float32); return np.exp2(cv2.bilateralFilter(l,2*r+1,sc,ss,borderType=cv2.BORDER_REPLICATE)).astype(np.float32)
add=lambda L,*n:sum(L[k] for k in n if k in L)
CR=int(os.environ.get('CRF','24')); JOBS=[]; POOL=ThreadPoolExecutor(2)
def gain(a,cap,top=11.6,pc=99.99): t=float(np.percentile(a.max(-1),pc)); return min(cap,max(.2,top/max(t,1e-4)))
def put(name,a,g,crf,k=1.):
    h,w=a.shape[:2]; f=f'{name}.avif'; JOBS.append((name,POOL.submit(avif,a*np.float32(g),AS+f,crf,None if k==1. or w<1500 else (round(w*k/2)*2,round(h*k/2)*2)))); return f
def base(n,src,fog=True,ids=False,mesh=960,torn=False):
    J=json.load(open(OUT+src+'.json')); Z=zparts(src+'_z'); z=Z['Depth'].reshape(Z['Depth'].shape[:2]); z=__import__('mend').finz(z) if src=='f1_desk0' else z; I=Z['Id'].reshape(z.shape).astype(np.uint8) if ids and 'Id' in Z else np.zeros(z.shape,np.uint8); f=max(1,round(z.shape[1]/mesh)); zz,ii=near(z,I,f); d=packz(lines(zz),ii if ii.any() else None); open(AS+n+'.z','wb').write(d); J['z']=n+'.z'; J['gain']={}; J['bytes']=len(d)
    if ids=='m' and I.any() and n not in('h05','h15','h25','h35','h0','h1','h2','h3'): cv2.imwrite(AS+n+'_m.png',matte(cv2.medianBlur(I,3),2 if fog else 1),[cv2.IMWRITE_PNG_COMPRESSION,9]); J['m']=n+'_m.png'
    if fog: air(n,z,J)
    if torn: import cut; open(AS+n+'.e','wb').write(cut.pack_(cut.cut(z,I if I.any() else np.zeros(z.shape,np.uint8),J))); J['e']=n+'.e'
    return J
def air(n,z,J):
    """how far the air reaches in every point, seen through the same lens as the picture: soft where the picture is soft"""
    z=np.minimum(z,9000.).astype(np.float32); T=np.exp(-z/1000.); c=J['lens']**2*1e-3/J['f']/J['sensor']*z.shape[1]*(1/np.maximum(z,.5)-1/J['focus']); E=[-1e9,-40,-28,-20,-14,-10,-7,-5,-3.5,-2.2,-1.2,1.2,2.2,3.5,5,7,10,14,20,28,40,60,1e9]; C=np.zeros_like(T); A=np.zeros_like(T)
    for lo,hi in zip(E[:-1],E[1:]):
        m=((c>=lo)&(c<hi)).astype(np.float32)
        if not m.any(): continue
        r=min(40.,abs(float((c*m).sum()/m.sum()))/2); k=int(np.ceil(r+.5)); y,x=np.mgrid[-k:k+1,-k:k+1]; d=np.clip(max(r,.5)+.5-np.hypot(x,y),0,1).astype(np.float32); d/=d.sum(); a=cv2.filter2D(m,-1,d,borderType=cv2.BORDER_REPLICATE); t=cv2.filter2D(m*T,-1,d,borderType=cv2.BORDER_REPLICATE); C=C*(1-a)+t; A=A*(1-a)+a
    zb=-1000*np.log(np.clip(C/np.maximum(A,1e-4),1e-4,1)); q=1-np.exp(-zb/140.); w=min(1440,z.shape[1]); gray(cv2.resize(q.astype(np.float32),(w,round(w*J['h']/J['w'])),interpolation=cv2.INTER_AREA),AS+n+'_fog.avif'); J['fog']=n+'_fog.avif'
def matte(I,r=1):
    """sure inside a part, sure outside of all parts, and a thin rim between that belongs to nobody"""
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE if r>1 else cv2.MORPH_CROSS,(2*r+1,2*r+1)); k5=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+3,2*r+3)); o=np.full(I.shape,250,np.uint8); o[cv2.erode((I==0).astype(np.uint8),k5)>0]=0
    for i in np.unique(I):
        if i: o[cv2.erode((I==i).astype(np.uint8),k)>0]=i*20
    return o
def deskmaps(src):
    """where the print and the numerals of the desk are, asked on the slope of the panel"""
    J=json.load(open(OUT+src+'.json')); Z=zparts(src+'_z')['Depth']; z=np.minimum(Z.reshape(Z.shape[:2]),1e4).astype(np.float32); H,W=z.shape; f=J['lens']/J['sensor']; M=np.array(J['mat'],np.float32); sx,sy=J['shift']; py,px=np.mgrid[0:H,0:W].astype(np.float32); x=((px+.5)/W-.5+sx)/f; y=((.5-(py+.5)/H)*H/W+sy)/f
    P=np.stack([(M[k,0]*x*z+M[k,1]*y*z-M[k,2]*z+M[k,3])/10 for k in range(3)],-1); O=np.array([0,6.9,.985],np.float32); e=np.array([0,.6428,.766],np.float32); n=np.array([0,-.766,.6428],np.float32); d=P-O; C=np.array(J['pos'],np.float32)/10-O; h=d@n; hc=float(C@n); far=z>25
    lab=((np.abs(h)<.0016)&~far).astype(np.float32); t=(hc-.010)/(hc-h); X=(C[0]+(d[...,0]-C[0])*t)*1000; Q=(float(C@e)+(d@e-float(C@e))*t)*1000; u=np.mod(X+391+17,34)-17; dig=((Q>56)&(Q<82)&(np.abs(u)<12.6)&(X>-408)&(X<408)&~far).astype(np.float32)
    g=lambda m:cv2.GaussianBlur(m,(0,0),1.2); return g(lab),g(dig)
def print_(a,lab,dig):
    """white print whiter, numerals darker: the words have to be read, not guessed"""
    s=lambda p,q,v:(lambda t:t*t*(3-2*t))(np.clip((v-p)/(q-p),0,1)); w=s(.50,.74,a[...,1]/np.maximum(a[...,0],1e-5))*lab; l=a@np.array([.25,.65,.1],np.float32); lm=cv2.dilate(cv2.GaussianBlur(l,(0,0),1.),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); r=l/np.maximum(lm,1e-5); k=s(.80,.55,r)*dig; return a*((1+.85*w)*(1-.72*k))[...,None]
def coal(a,m,k=(.40,.44,.52)):
    """the face of the board is black paint, only the discs that are turned stay orange"""
    m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA) if m.shape!=a.shape[:2] else m; t=np.clip(((a[...,0]-a[...,1])/np.maximum(a[...,0],1e-5)-.30)/.22,0,1); t=t*t*(3-2*t); w=(m*(1-t))[...,None]; return a*(1-w*(1-np.array(k,np.float32)))
def hush(src,sh,k):
    """everything that is not one of the numbered parts steps back into the dark"""
    I=zparts(src+'_z')['Id']; m=(I.reshape(I.shape[:2])>0).astype(np.uint8); m=cv2.resize(m,(sh[1],sh[0]),interpolation=cv2.INTER_NEAREST); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.); return (k+(1-k)*m)[...,None]
def crop_of(b,s): return [b[0],1-b[3],b[1],1-b[2]]            # blender border (x0,x1,y0,y1 from below) -> u0,v0,u1,v1 from the top
def key(n,src,kind,**o):
    if kind=='sheet' or kind=='tray':
        L=parts(src); A=L['Alpha'].reshape(next(iter(L.values())).shape[:2]); a,b=(add(L,'sun'),add(L,'sky','phone')) if kind=='sheet' else (L['top'],L['low']); J={'gain':{},'w':A.shape[1],'h':A.shape[0],'t':[]}
        for i,(q,k) in enumerate(((a,1.),(b,o.get('k',1.)))): g=gain(q,40.,pc=99.97 if kind=='sheet' else 99.9); J['gain'][i]=1/g; J['t'].append(put(f'{n}_{i}',q,g,o.get('crf',CR)+(3 if i else 0),k))
        gray(A if A.shape[1]<3000 else cv2.resize(A,(A.shape[1]//2,A.shape[0]//2),interpolation=cv2.INTER_AREA),AS+n+'_a.avif',30); J['a']=n+'_a.avif'; return J
    L=parts(src); J=base(n,src,fog=kind in('hall','board','lamps'),ids='m' if kind in('hall','units') else kind=='screen',torn=kind=='hall'); t=J['t']=[]
    def lay(a,crf,k=1.,cap=8.): i=len(t); g=gain(a,cap); J['gain'][i]=1/g; t.append(put(f'{n}_{i}',a,g,crf,k)); return g
    if kind=='hall':
        lay(L['night'],CR); lay(L['lamp'],CR+3,.6667,64.); lay(L['led'],CR+3,.6667,64.); lay(L['glow'],CR+3,.6667,64.); 'key' in L and lay(L['key'],CR+1,1.,64.); Z=[L[f'z{i}'] for i in range(6)]; s=sum(q.reshape(-1,3).sum(0) for q in Z); J['zt']=[round(float(v),4) for v in s/s[0]]
        for g in(0,1): a=np.stack([Z[g*3+i][...,0] for i in range(3)],-1); q=gain(a,64.); J['gain'][f'z{g}']=1/q; J[f'z{g}']=put(f'{n}_z{g}',a,q,CR+4,.5)
    elif kind=='clip':
        lay(add(L,'night','lamp','led','glow','alarm','key','rim','moon'),CR-1); F=o['frames']; J['clip']=[]; J['C']=crop_of(o['b'],0); g=J['gain'][1]=J['gain'][0]
        for i,f in enumerate(F): J['clip'].append(put(f'{n}_c{i:02d}',parts(f)['RGB'] if 'RGB' in parts(f) else add(parts(f),*parts(f).keys()),1/g,CR if i==0 else o.get('ccrf',CR+4)))
    elif kind=='fix': lay(add(L,'night','phone')+L['led']*np.array([.20,.09,.10],np.float32),CR); lay(L['lamp'],CR+1,1.,64.)
    elif kind in('board','desk'):
        # the black state, the finished state in full, and what is between them in small
        sk=o.get('sky',1.); J['C']=crop_of(o['b'],0)
        if kind=='board': zb=zparts(src+'_z')['Depth']; zb=zb.reshape(zb.shape[:2]); mb=cv2.GaussianBlur((zb<141.2).astype(np.float32),(0,0),.8); u0,v0,u1,v1=J['C']; hb,wb=mb.shape; mc=mb[round(v0*hb):round(v1*hb),round(u0*wb):round(u1*wb)]; mixl=lambda q:(lambda a:coal(a,mb if a.shape[0]==hb else mc))(add(q,'sun','led','glow')+q['sky']*sk)
        else:
            # the floor behind the desk goes dark: the headline stands on it
            zb=zparts(src+'_z')['Depth']; zb=zb.reshape(zb.shape[:2]); mb=cv2.GaussianBlur(cv2.erode((zb>25).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.); u0,v0,u1,v1=J['C']; hb,wb=mb.shape; mc=mb[round(v0*hb):round(v1*hb),round(u0*wb):round(u1*wb)]
            MP=deskmaps(src); MC=tuple(m[round(v0*hb):round(v0*hb)+parts(o['frames'][0])['sun'].shape[0],round(u0*wb):round(u0*wb)+parts(o['frames'][0])['sun'].shape[1]] for m in MP)
            mixl=lambda q:(lambda a:a*(1-.86*(lambda m:m if m.shape==a.shape[:2] else cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA))(mb if a.shape[0]==hb else mc))[...,None])(print_(add(q,'sun','led','glow')+q['sky']*sk,*(MP if q['sun'].shape[0]==hb else MC)))
        g=lay(mixl(L),CR); ev=lambda a:a[:a.shape[0]//2*2,:a.shape[1]//2*2]; F=[ev(mixl(parts(f))) for f in o['frames']]; J['gain'][1]=1/g; t.append(put(f'{n}_1',F[-1],g,CR)); J['pa']=[]; h=min(1.,o.get('small',1440)/L['sun'].shape[1]); S_=(round(F[-1].shape[1]*h/2)*2,round(F[-1].shape[0]*h/2)*2)
        for i,a in enumerate(F[:-1]): J['pa'].append(put(f'{n}_p{i}',cv2.resize(a,S_,interpolation=cv2.INTER_AREA if a.shape[1]>S_[0] else cv2.INTER_CUBIC),g,CR+3))
    elif kind in('wall','units'): sk=o.get('sky',1.); q=add(L,'sun','led')+L['sky']*sk; q=q*hush(src,q.shape,o['bg']) if 'bg' in o else q; lay(q,CR); 'glow' in L and lay(L['glow'],CR+2,1.,64.)
    elif kind=='screen': lay(add(L,'sun','sky','led','glow'),CR)
    elif kind=='lamps': lay(add(L,'night','led'),CR); lay(L['lamp'],CR,1.,64.); J['lamps']=json.load(open(OUT+src+'_lamps.json'))
    return J
def run(M):
    p=AS+'index.json'; X=json.load(open(p)) if os.path.exists(p) else {}
    for n,(src,kind,o) in M.items():
        if not os.path.exists(OUT+src+'.exr'): print('no',src); continue
        X[n]=key(n,src,kind,**o); X[n]['kind']=kind; X[n]['src']=src; print(n,'<-',src,flush=True)
    for n,j in JOBS: j.result()
    json.dump(X,open(p,'w')); b=sum(os.path.getsize(AS+f) for f in os.listdir(AS)); print('assets',round(b/1e6,2),'MB')
B_B=(.185,.815,.40,.78); B_D=(.10,.90,.0,.62); B_Z=(.56,.93,0,1)
ph=lambda t:[t+f'{int(p*100):03d}' for p in(.17,.33,.5,.67,.83,1.)]
def first(*c):
    """the best render that is already here"""
    for t in c:
        if os.path.exists(OUT+t+'.exr'): return t
    return c[-1]
CR_S=(.575,.965,0.,.77) if not os.environ.get('PLACE') else (.66,.965,0.,.77); CR_B=(.068,.932,.41,.875); CR_K=(.02,.98,0.,.66)
def shots():
    q=os.environ.get('PLACE'); best=lambda n:first(*(['p_'+n] if q else ['f1_'+n,'c_'+n,'p_'+n])); clip=best('sgc_000')[:-4]; nc=len([f for f in os.listdir(OUT) if f.startswith(clip+'_') and f.endswith('.exr')])
    mid={n:(first('f1_'+n,'c_'+n),'hall',{}) for n in('h05','h15','h25','h35')}
    return {**mid,'h0':('f1_h0','hall',{}),'h1':('f1_h1','hall',{}),'h2':('f1_h2','hall',{}),'h3':('f1_h3','hall',{}),'h4':(first('f2_h4','f1_h4'),'hall',{}),'s4':(first('f2_s4','f1_s4'),'hall',{}),'sign':(best('sign'),'clip',dict(b=CR_S,frames=[best('sg0')]+[f'{clip}_{i:03d}' for i in range(nc)])),'fix':(first('f3_fix','f2_fix'),'fix',{}),'morn':(first('f6_morn','f5_morn'),'sheet',{}),'slabo':('f1_slab_orange','tray',dict(crf=24)),'slabb':('f1_slab_bone','tray',dict(crf=24)),'rail':('f1_rail','tray',dict(crf=26)),
     'board':(best('bd'),'board',dict(b=CR_B,frames=[best('bdh017')[:-3]+k for k in('017','033','050','067','083')]+[best('bdp100')])),'desk':(best('dk0'),'desk',dict(b=CR_K,frames=[best('dk1')[:-1]+k for k in'123'])),'rk0':(best('rk0'),'units',dict(bg=.5)),'rk1':(best('rk1'),'units',dict(bg=.5)),'price0':(first('d_pq0','c_pr0'),'units',{}),'price1':(first('d_pq1','c_pr1'),'units',{}),'price2':('d_pq2','units',{}),'price3':('d_pq3','units',{}),'cart':(first('c_cart2','p_cart2'),'screen',{}),'final':('c_final','lamps',{})}
if __name__=='__main__': run({k:v for k,v in shots().items() if len(sys.argv)<2 or k in sys.argv[1:]})
