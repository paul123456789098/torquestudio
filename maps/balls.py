import numpy as np,sys,os
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw,ImageFont
A='/home/claude/work/app/assets/'
def dirs(W,H):
    u=(np.arange(W)+.5)/W*2*np.pi-np.pi; v=(np.arange(H)+.5)/H*np.pi; s=np.sin(v)[:,None]; return np.stack([np.sin(u)[None]*s,np.repeat(np.cos(v)[:,None],W,1),np.cos(u)[None]*s],-1).astype(np.float32)
def fbm(D,f,o,seed):
    r=np.random.default_rng(seed); out=np.zeros(D.shape[:2],np.float32); amp=1;tot=0
    for k in range(o):
        n=64; g=r.random((n,n,n)).astype(np.float32); p=(D*f*2**k+r.random(3)*50)%n; i=np.floor(p).astype(int); a=p-i; a=a*a*(3-2*a); i%=n; j=(i+1)%n
        def G(x,y,z): return g[x,y,z]
        c=lambda X,Y: G(X,Y,i[...,2])*(1-a[...,2])+G(X,Y,j[...,2])*a[...,2]
        out+=amp*((c(i[...,0],i[...,1])*(1-a[...,1])+c(i[...,0],j[...,1])*a[...,1])*(1-a[...,0])+(c(j[...,0],i[...,1])*(1-a[...,1])+c(j[...,0],j[...,1])*a[...,1])*a[...,0]); tot+=amp; amp*=.5
    return out/tot
def normals(h,D,k=1.):
    H,W=h.shape; s=np.maximum(np.sqrt(np.maximum(1-D[...,1]**2,1e-6)),.02); du=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*2*np.pi/W)/s; dv=np.gradient(h,axis=0)/(np.pi/H); nx=-du*k; ny=dv*k; l=np.sqrt(nx*nx+ny*ny+1); return nx/l,ny/l   # east, north
def cavity(h,s): return h-gaussian_filter(h,s,mode=('nearest','wrap'))
def lin2s(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def save(name,alb,nx,ny,rough,q=86,qn=84):
    Image.fromarray((lin2s(alb)*255+.5).astype(np.uint8)).save(A+name+'_c.webp',quality=q,method=6)
    st=np.concatenate([nx*.5+.5,ny*.5+.5,rough],0); Image.fromarray((np.clip(st,0,1)*255+.5).astype(np.uint8),'L').convert('RGB').save(A+name+'_n.webp',quality=qn,method=6); print(name,alb.shape,os.path.getsize(A+name+'_c.webp'),os.path.getsize(A+name+'_n.webp'))
def fib(n,j,seed):
    r=np.random.default_rng(seed); i=np.arange(n)+.5; z=1-2*i/n; t=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); P=np.stack([np.cos(t)*s,np.sin(t)*s,z],1); P+=r.normal(0,j,P.shape); return P/np.linalg.norm(P,axis=1)[:,None]
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def basketball(W=3072):
    H=W//2; D=dirs(W,H); t=np.linspace(0,2*np.pi,2400,endpoint=False); C=[]
    C.append(np.stack([np.cos(t),0*t,np.sin(t)],1)); C.append(np.stack([0*t,np.cos(t),np.sin(t)],1))
    th=np.radians(52+12*np.cos(2*t)); 
    for s in(-1,1): C.append(np.stack([s*np.cos(th),np.sin(th)*np.sin(t),np.sin(th)*np.cos(t)],1))
    d,_=cKDTree(np.concatenate(C)).query(D.reshape(-1,3),workers=-1); d=d.reshape(H,W)
    P=fib(36000,.0016,1); dp,ip=cKDTree(P).query(D.reshape(-1,3),workers=-1); dp=dp.reshape(H,W); ip=ip.reshape(H,W); rr=np.random.default_rng(3).uniform(.0070,.0092,len(P))[ip]
    peb=np.clip(1-(dp/rr)**2,0,1)**.8; land=sm(.024,.036,d); n1=fbm(D,3,5,2); n2=fbm(D,14,4,5)
    h=.0030*peb*land-.017*(1-sm(.012,.030,d))+.0025*np.exp(-((d-.034)/.010)**2)+.004*(n1-.5)
    nx,ny=normals(h,D,1.0); wear=np.clip((n2-.50)*3,0,1)*land
    base=np.array([.475,.150,.046]); alb=base*(.70+.62*(n1[...,None]))*(.62+.50*peb[...,None])*(1+.16*(n2[...,None]-.5)); alb=alb*(1-.35*wear[...,None])+np.array([.60,.27,.12])*(.35*wear*(.5+.5*peb))[...,None]
    blk=1-sm(.017,.027,d); alb=alb*(1-blk[...,None])+np.array([.013,.012,.012])*blk[...,None]
    rough=np.clip(.50+.16*(1-peb)-.10*wear+.10*(n2-.5),.25,.9); rough=rough*(1-blk)+.55*blk; save('basket',alb,nx,ny,rough)
def soccer(W=4096):
    H=W//2; D=dirs(W,H); g=(1+5**.5)/2; I=[]
    for a in(-1,1):
        for b in(-1,1): I+= [(0,a,b*g),(a,b*g,0),(b*g,0,a)]
    I=np.array(I,float); I/=np.linalg.norm(I,axis=1)[:,None]; F=[]
    for i in range(12):
        for j in range(i+1,12):
            for k in range(j+1,12):
                if I[i]@I[j]>.4 and I[j]@I[k]>.4 and I[i]@I[k]>.4: q=I[i]+I[j]+I[k]; F.append(q/np.linalg.norm(q))
    F=np.array(F); 
    # turn the ball so that one hexagon looks at the viewer and stands on a point
    N=np.concatenate([I/.9393,F/.9149]); z=F[0]; up=I[np.argmax(I@z)]; up=up-z*(up@z); up/=np.linalg.norm(up); R=np.stack([np.cross(up,z),up,z],0); N=N@R.T; Fr=F@R.T
    S=np.tensordot(D,N.T.astype(np.float32),1); o=np.argsort(-S,axis=-1)[...,:2]; s1=np.take_along_axis(S,o[...,:1],-1)[...,0]; s2=np.take_along_axis(S,o[...,1:2],-1)[...,0]; dn=np.linalg.norm(N[o[...,0]]-N[o[...,1]],axis=-1); d=((s1-s2)/dn).astype(np.float32); f=o[...,0]; pent=f<12
    n1=fbm(D,3,5,7); n2=fbm(D,24,4,8); n3=fbm(D,90,2,9); P=fib(150000,.0004,4); dp,_=cKDTree(P).query(D.reshape(-1,3),workers=-1); grain=np.clip(1-(dp.reshape(H,W)/.0052)**2,0,1)
    puff=1-np.exp(-d/.030); groove=1-sm(.0015,.0085,d)
    # stitches run across the seam on both sides
    r=np.random.default_rng(2); T=[]; 
    V=[]  # edges: midpoints between neighbouring faces
    nn=len(N); 
    for a in range(nn):
        for b in range(a+1,nn):
            na,nb=N[a]/np.linalg.norm(N[a]),N[b]/np.linalg.norm(N[b]); lim=.70 if (a>=12 and b>=12) else .75
            if na@nb>lim and not(a<12 and b<12):
                m=N[a]-N[b]; m/=np.linalg.norm(m); c=np.cross(m,na+nb); c/=np.linalg.norm(c); mid=na+nb; mid-=m*(mid@m); mid/=np.linalg.norm(mid); L=.206
                for t in np.linspace(-L*.93,L*.93,15): 
                    p=mid*np.cos(t)+c*np.sin(t)
                    for s in(-1,1): T.append(np.concatenate([p+m*s*.0105,m]))
    T=np.array(T); q=T[:,:3]/np.linalg.norm(T[:,:3],axis=1)[:,None]; ds,ix=cKDTree(q).query(D.reshape(-1,3),workers=-1); dv=D.reshape(-1,3)-q[ix]; al=np.abs((dv*T[ix,3:]).sum(1)); ac=np.sqrt(np.maximum(ds**2-al**2,0)); st=(np.clip(1-(ac/.0030)**2,0,1)*(1-sm(.0070,.0092,al))).reshape(H,W).astype(np.float32)
    # league names from the site printed on the white panels
    tx=np.zeros((H,W),np.float32); ft='/home/claude/work/maps/bc7.ttf'; names=[('350+','leagues'),('Premier','League'),('La Liga',''),('Bundes','liga'),('Serie A',''),('MLS',''),('Champions','League'),('350+','leagues'),('Premier','League'),('La Liga',''),('Bundes','liga'),('Serie A',''),('MLS',''),('Champions','League'),('350+','leagues'),('Premier','League'),('Serie A',''),('La Liga',''),('Champions','League'),('MLS','')]
    order=np.argsort(-(Fr@np.array([0,0,1.]))-1e-3*Fr[:,0])
    for nm,fi in zip(names,order):
        im=Image.new('L',(640,640),0); dr=ImageDraw.Draw(im); a,b=nm; sz=190 if a in('350+','MLS') else 150 if len(a)<8 else 118; fo=ImageFont.truetype(ft,sz)
        if b: f2=ImageFont.truetype(ft,int(sz*(.60 if a=='350+' else 1))); dr.text((320,318),a,font=fo,fill=255,anchor='ms'); dr.text((320,318+int(sz*(.60 if a=='350+' else .88))),b,font=f2,fill=255,anchor='ms')
        else: dr.text((320,320),a,font=fo,fill=255,anchor='mm')
        z=Fr[fi]; up=np.array([0,1.,0]) if abs(z[1])<.93 else np.array([0,0,-1.]); up=up-z*(up@z); up/=np.linalg.norm(up); rt=np.cross(up,z); M=f==fi+12; Q=D[M]; k=Q@z; X=(Q@rt)/k; Y=(Q@up)/k; sc=640/.80; px=np.clip(X*sc+320,0,638.9); py=np.clip(320-Y*sc,0,638.9); ai=np.asarray(im,np.float32)/255; ii=px.astype(int); jj=py.astype(int); fx=px-ii; fy=py-jj; tx[M]=(ai[jj,ii]*(1-fx)+ai[jj,ii+1]*fx)*(1-fy)+(ai[jj+1,ii]*(1-fx)+ai[jj+1,ii+1]*fx)*fy
    ink=tx*np.clip(1.25-.9*np.clip((n3-.62)*5,0,1),0,1)
    h=.030*puff-.010*groove+.0032*st+.00045*grain*(1-st)+.0012*(n2-.5); nx,ny=normals(h,D,1.)
    wh=np.array([.80,.795,.77]); nv=np.array([.006,.022,.095]); base=np.where(pent[...,None],nv,wh); dirt=np.clip((n1-.47)*2.6,0,1)*.5+np.clip((n2-.56)*4,0,1)*.35
    alb=base*(1-.10*(1-grain[...,None])); alb=alb*(1-ink[...,None])+np.array([.008,.026,.11])*ink[...,None]; mud=np.array([.23,.19,.11]); alb=alb*(1-(.26*dirt)[...,None])+mud*(.26*dirt)[...,None]
    cav=np.exp(-d/.010)[...,None]; alb*=1-.72*cav; alb=alb*(1-.8*st[...,None])+np.where(pent[...,None],np.array([.05,.09,.22]),np.array([.78,.77,.73]))*(.8*st[...,None])
    rough=np.clip(.34+.22*dirt+.10*(1-grain)+.10*(n2-.5),.2,.9); save('soccer',alb,nx,ny,rough,88,82)
def tennis(W=2048):
    H=W//2; D=dirs(W,H); t=np.linspace(0,2*np.pi,4000,endpoint=False); a,b=.72,.28; c=2*np.sqrt(a*b); C=np.stack([a*np.cos(t)+b*np.cos(3*t),a*np.sin(t)-b*np.sin(3*t),c*np.sin(2*t)],1); d=cKDTree(C).query(D.reshape(-1,3),workers=-1)[0].reshape(H,W)
    n1=fbm(D,5,5,3); n2=fbm(D,60,3,4); n3=fbm(D*np.array([1,1,1]),160,2,6); fel=sm(.030,.050,d); h=.012*fel+.010*(n2-.5)*fel+.012*(n3-.5)*fel+.003*(n1-.5); nx,ny=normals(h,D,.8)
    y=np.array([.56,.68,.055]); alb=y*(.55+.6*n1[...,None])*(.70+.62*n3[...,None])*(.85+.3*n2[...,None]); s=(1-sm(.026,.036,d))[...,None]; alb=alb*(1-s)+np.array([.62,.62,.56])*s; alb*=1-.35*np.exp(-((d-.040)/.010)**2)[...,None]; rough=.95*fel+.55*(1-fel); save('tennis',alb,nx,ny,rough)
def race(W=1024): # greyhound trap colours: 1 red, 2 blue, 3 white, 4 black, 5 orange, 6 black and white stripes
    H=W//2; D=dirs(W,H); ft='/home/claude/work/maps/bc7.ttf'; cs=[(.60,.018,.022),(.012,.09,.42),(.82,.82,.80),(.012,.012,.014),(.95,.25,.02),(.82,.82,.80)]; row=[]
    for i,c in enumerate(cs):
        alb=np.ones((H,W,3))*np.array(c)
        if i==5: th=np.arctan2(D[...,0],D[...,2]); alb=np.where((np.floor((th+np.pi)/(2*np.pi)*12+.5)%2>0)[...,None],np.array([.012,.012,.014]),alb)
        for z in(np.array([0,0,1.]),np.array([0,0,-1.]),np.array([1.,0,0]),np.array([-1.,0,0]),np.array([0,1.,0]),np.array([0,-1.,0])):
            up=np.array([0,1.,0]) if abs(z[1])<.5 else np.array([0,0,-z[1]]); rt=np.cross(up,z); k=np.maximum(D@z,1e-3); X=(D@rt)/k; Y=(D@up)/k; r=np.hypot(X,Y); on=(D@z>.5); disc=(1-sm(.50,.512,r))*on; dc=np.array([.86,.86,.84]) if i not in(2,) else np.array([.012,.012,.014]); alb=alb*(1-disc[...,None])+dc*disc[...,None]
            im=Image.new('L',(512,512),0); ImageDraw.Draw(im).text((256,262),str(i+1),font=ImageFont.truetype(ft,430),fill=255,anchor='mm'); ai=np.asarray(im,np.float32)/255; px=np.clip(X*512/1.02+256,0,510.9); py=np.clip(256-Y*512/1.02,0,510.9); ii=px.astype(int); jj=py.astype(int); fx=px-ii; fy=py-jj; g=((ai[jj,ii]*(1-fx)+ai[jj,ii+1]*fx)*(1-fy)+(ai[jj+1,ii]*(1-fx)+ai[jj+1,ii+1]*fx)*fy)*on*(r<.5); ic=np.array([.012,.012,.014]) if i!=2 else np.array([.86,.86,.84]); alb=alb*(1-g[...,None])+ic*g[...,None]
        row.append(alb)
    a=np.concatenate(row,0); Image.fromarray((lin2s(a)*255+.5).astype(np.uint8)).save(A+'race_c.webp',quality=88,method=6); print('race',a.shape,os.path.getsize(A+'race_c.webp'))
for f in sys.argv[1:]: globals()[f]()
