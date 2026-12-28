from texlib import *
def out(k,alb,hgt,rough,mm,ns=1.0,cs=(3,10,30),cavk=.65):
    cav=cavity(hgt,mm,cs); alb=alb*((1-cavk)+cavk*cav)[...,None]; n=normal(hgt,mm,ns); save_rgb(f'{k}_a.png',alb); save_nr(f'{k}_n.png',n,np.clip(rough,.05,1),cav); lo,hi=hgt.min(),hgt.max()
    cv2.imwrite(f'{k}_h.png',((hgt+7)/11*65535).clip(0,65535).astype(np.uint16)); cv2.imwrite(f'{k}_prev.jpg',cv2.cvtColor(preview(alb,n,rough,size=alb.shape[0]),cv2.COLOR_RGB2BGR),[1,88]); print(k,alb.mean((0,1)).round(3),'h',round(float(lo),2),round(float(hi),2))
def grain(H,W,mm,seed,ring=(3,7),boards=1,knots=2,warpa=1.0):
    """wood figure running along y; returns ring profile 0..1 and knot mask"""
    r=rng(seed); y=np.arange(H,dtype=np.float32); T=2*np.pi*y/H; BW=W//boards; P=np.zeros((H,W),np.float32); K=np.zeros((H,W),np.float32)
    for b in range(boards):
        xs=(np.arange(BW)+.5)*mm; bw=BW*mm; px=r.uniform(-.2,1.2)*bw+r.uniform(3,10)*np.sin(T+r.uniform(0,6.28))*warpa; d0=r.uniform(8,60); dep=d0+.8*d0*np.sin(T+r.uniform(0,6.28))+r.uniform(0,6)*np.sin(2*T+r.uniform(0,6.28))
        R=np.sqrt((xs[None]-px[:,None])**2+dep[:,None]**2)
        for _ in range(r.integers(0,knots+1)):
            kx,ky=r.uniform(.1,.9)*bw,r.uniform(0,H); kr=r.uniform(4,11); dy=((y[:,None]-ky+H/2)%H-H/2)*mm; q=np.sqrt(((xs[None]-kx)/kr)**2+(dy/(kr*1.3))**2); R+=kr*1.9*np.exp(-(q/2.3)**2); K[:,b*BW:(b+1)*BW]=np.maximum(K[:,b*BW:(b+1)*BW],ss(1.2,.6,q))
        ph=(R+pn(H,BW,2.2,lo=1,hi=30,seed=seed*10+b,ax=.6)*1.3)/r.uniform(*ring); f=ph-np.floor(ph); P[:,b*BW:(b+1)*BW]=np.where(f<.75,f/.75,(1-f)/.25)**1.7
    return P,K
def ply():      # film-faced formwork panel, used many times: 1.2 x 1.2 m
    H=W=1024; mm=1200/1024; r=rng(2); cl=pn(H,W,2.3,lo=1,hi=20,seed=1); fine=pn(H,W,.4,lo=80,hi=500,seed=2); base=np.array([.640,.335,.022],np.float32); v=1+.05*cl+.02*fine
    alb=base[None,None]*v[...,None]; hgt=.03*fine+.05*cl; sm=np.zeros((H,W),np.float32)
    scr=np.zeros((H,W),np.uint8)
    for _ in range(190):
        x,y=r.uniform(0,W),r.uniform(0,H); a=r.normal(0,.5)+(np.pi/2 if r.random()<.35 else 0); L=r.uniform(12,240); pts=np.array([[x+np.cos(a)*L*t+r.normal()*1.5,y+np.sin(a)*L*t+r.normal()*1.5] for t in np.linspace(0,1,7)]); 
        for ox in (-W,0,W):
            for oy in (-H,0,H): cv2.polylines(scr,[np.round((pts+[ox,oy])*8).astype(np.int32)],False,int(r.uniform(60,255)),1 if r.random()<.8 else 2,cv2.LINE_AA,3)
    s=scr.astype(np.float32)/255; smear=ss(.55,1.7,pn(H,W,2.0,lo=2,hi=60,seed=5,ax=.8,ay=1.4))*ss(-.6,1.2,pn(H,W,1.0,lo=20,hi=400,seed=6)); film=ss(1.3,2.2,pn(H,W,2.2,lo=1,hi=30,seed=7))
    grey=np.array([.40,.385,.36],np.float32); alb=alb*(1-.55*smear[...,None])+grey*.55*smear[...,None]; alb=alb*(1-.45*s[...,None])+np.array([.42,.30,.16],np.float32)*.45*s[...,None]; alb*=(1-.18*film)[...,None]
    P=pits(H,W,mm,70,3,7,8,2.0); hgt=hgt-.12*s-P*.5+.12*smear; out('ply',alb,hgt,.36+.25*smear+.12*s+.03*cl,mm)
def pine():     # raw sawn timber, 4 planks of 125 mm, 0.5 m tile
    H=W=1024; mm=500/1024; P,K=grain(H,W,mm,5,(2.2,4.8),4,2); r=rng(6); BW=W//4; bid=(np.arange(W)//BW); tone=np.array([r.uniform(-1,1) for _ in range(4)],np.float32)[bid][None,:]; fine=pn(H,W,.8,lo=60,hi=500,seed=3,ax=.25,ay=2.0); cl=pn(H,W,2.2,lo=1,hi=20,seed=4)
    a=np.array([.560,.385,.205],np.float32); b=np.array([.375,.215,.090],np.float32); t=np.clip(P*.62+.16*fine,0,1)[...,None]; alb=(a*(1-t)+b*t)*(1+.13*tone+.05*cl)[...,None]; alb=alb*(1-.55*K[...,None])+np.array([.16,.075,.03],np.float32)*.55*K[...,None]
    x=(np.arange(W)+.5)%BW; d=np.minimum(x,BW-x)*mm; gap=ss(1.6,.4,d)[None,:].repeat(H,0); saw=.05*np.sin(np.arange(H)[:,None]*mm*2*np.pi/3.4); hgt=-.16*P+.05*fine+saw-3.2*gap; alb*=(1-.75*gap)[...,None]; out('pine',alb,hgt,.72+.05*fine*.4,mm)
def oak():      # planed oak lining, 6 boards of 200 mm, 1.2 m tile
    H=W=2048; mm=1200/2048; NB=6; W2=NB*341; P,K=grain(H,W2,mm,9,(1.6,3.6),NB,1); P=np.pad(P,((0,0),(0,W-W2)),'edge'); K=np.pad(K,((0,0),(0,W-W2)),'edge'); r=rng(10); BW=341; bid=np.minimum(np.arange(W)//BW,NB-1); tone=np.array([r.uniform(-1,1) for _ in range(NB)],np.float32)[bid][None,:]
    pore=ss(1.1,2.0,pn(H,W,.6,lo=150,hi=1000,seed=3,ax=.45,ay=5.0))*(.35+.65*P); ray=ss(1.7,2.6,pn(H,W,1.0,lo=30,hi=400,seed=4,ax=1.0,ay=3.5)); cl=pn(H,W,2.2,lo=1,hi=16,seed=5)
    a=np.array([.500,.315,.165],np.float32); b=np.array([.330,.180,.078],np.float32); t=np.clip(P*.55,0,1)[...,None]; alb=(a*(1-t)+b*t)*(1+.10*tone+.04*cl)[...,None]; alb*=(1-.42*pore)[...,None]; alb*=(1+.10*ray)[...,None]; alb=alb*(1-.4*K[...,None])+np.array([.10,.05,.022],np.float32)*.4*K[...,None]
    x=(np.arange(W)+.5)%BW; d=np.minimum(x,BW-x)*mm; gap=ss(2.0,.7,d)[None,:].repeat(H,0); hgt=-.045*pore-.03*P-4.0*gap; alb*=(1-.82*gap)[...,None]; out('oak',alb,hgt,.46+.14*pore-.05*ray+.03*cl,mm)
def stones(H,W,mm,seed,bands,pal,ground,gh=0.0):
    """heap of stones painted from small to large with real height"""
    r=rng(seed); alb=ground.copy(); h=np.full((H,W),gh,np.float32)+pn(H,W,1.6,lo=4,hi=400,seed=seed+1)*1.1; lab=np.zeros((H,W),np.float32); nz=pn(H,W,1.3,lo=20,hi=700,seed=seed+2); nz2=pn(H,W,1.9,lo=6,hi=300,seed=seed+3)
    for (a,b,n) in bands:
        for _ in range(n):
            s=r.uniform(a,b); cx,cy=r.uniform(0,W),r.uniform(0,H); R=s/2/mm; m=int(R*1.6+3); yy,xx=np.mgrid[-m:m+1,-m:m+1].astype(np.float32); th=r.uniform(0,6.28); e=r.uniform(.58,1); X=xx*np.cos(th)+yy*np.sin(th); Y=(-xx*np.sin(th)+yy*np.cos(th))/e; an=np.arctan2(Y,X); k=1+.09*np.sin(2*an+r.uniform(0,6))+.08*np.sin(3*an+r.uniform(0,6))+.05*np.sin(5*an+r.uniform(0,6)); q=np.sqrt(X*X+Y*Y)/(R*k)
            fl=r.uniform(.30,.62); pw=r.uniform(2.2,4.0); dome=np.power(np.clip(1-q**pw,0,1),.5)*s*fl; tilt=(X*r.normal(0,.10)+Y*r.normal(0,.10))*mm; iy=(int(cy)+np.arange(-m,m+1))%H; ix=(int(cx)+np.arange(-m,m+1))%W; g=np.ix_(iy,ix); hh=h[g]; loc=float(np.median(hh[q<.9])) if (q<.9).any() else 0; z=loc-s*.12+dome+tilt+nz[g]*.10+nz2[g]*s*.012; M=(q<1)&(z>hh); c=pal[r.integers(len(pal))]*r.uniform(.8,1.2); A=alb[g]; C=c[None,None]*(1+.07*nz[g]+.09*nz2[g])[...,None]; A[M]=C[M]; alb[g]=A; hh[M]=z[M]; h[g]=hh
    return alb,h
def gravel():   # crushed limestone base, 1.2 m tile
    H=W=2048; mm=1200/2048; pal=np.array([[.36,.335,.295],[.44,.41,.36],[.29,.275,.25],[.50,.465,.40],[.35,.30,.235],[.40,.385,.37]],np.float32); g=np.ones((H,W,3),np.float32)*np.array([.255,.215,.165],np.float32)*(1+.10*pn(H,W,1.2,lo=20,hi=900,seed=3))[...,None]
    alb,h=stones(H,W,mm,31,[(3,7,9000),(7,14,3600),(14,26,900),(26,44,70)],pal,g); h=h-h.mean(); out('gravel',alb,h*.55,np.full((H,W),.88,np.float32),mm,.9,(4,12,30),.88)
def earth():    # cut face of the ground: compacted clay with bands and embedded stones, 2.4 m tile
    H=W=2048; mm=2400/2048; w1=pn(H,W,2.6,lo=1,hi=9,seed=1)*40; yy=np.arange(H,dtype=np.float32)[:,None].repeat(W,1); b=pn(H,1,1.7,lo=2,hi=26,seed=2); band=np.interp(((yy+w1)%H).ravel(),np.arange(H),b[:,0]).reshape(H,W).astype(np.float32)
    f=pn(H,W,1.7,lo=8,hi=700,seed=3); f2=pn(H,W,2.1,lo=3,hi=160,seed=4); clod=np.abs(pn(H,W,2.0,lo=6,hi=300,seed=8)); clod=1-ss(.0,.9,clod); tool=pn(H,W,2.6,lo=3,hi=70,seed=5,ax=.5,ay=1.5)
    a=np.array([.345,.205,.112],np.float32); c=np.array([.455,.325,.200],np.float32); d=np.array([.225,.120,.066],np.float32); t=ss(-1.4,1.5,band+.25*f2)[...,None]; g=(a*(1-t)+c*t); t2=ss(.8,1.9,-band+.2*f2)[...,None]; g=g*(1-t2)+d*t2; g=g*(1+.05*f+.09*f2-.10*clod)[...,None]
    pal=np.array([[.42,.36,.28],[.36,.30,.23],[.50,.44,.35],[.30,.25,.20]],np.float32); alb,h=stones(H,W,mm,57,[(5,12,1100),(12,30,460),(30,90,60)],pal,g); hgt=(h-h.mean())*.45+f*.38+f2*1.6-clod*1.5+tool*3.0; out('earth',alb,hgt*.9,np.full((H,W),.93,np.float32),mm,.85,(6,18,50),.62)
def lime():     # honed limestone, 1.6 m tile
    H=W=1024; mm=1600/1024; cl=pn(H,W,2.4,lo=1,hi=20,seed=1); f=pn(H,W,1.1,lo=30,hi=500,seed=2); sh=ss(1.5,2.4,pn(H,W,1.0,lo=60,hi=300,seed=3)); v=warp(pn(H,W,2.2,lo=2,hi=40,seed=4),cl*16,cl*12); vein=np.exp(-(v/.03)**2)*ss(.2,1.4,pn(H,W,2.4,lo=1,hi=6,seed=5)); a=np.array([.560,.505,.415],np.float32); alb=a[None,None]*(1+.045*cl+.03*f+.07*sh-.14*vein)[...,None]; hgt=.02*f-.10*sh-.15*vein-pits(H,W,mm,700,1.5,6,9,2.4)*.4; out('lime',alb,hgt,.42+.05*cl+.10*sh,mm)
def plaster():  # cast plaster / fine mortar for the models, 0.4 m tile
    H=W=1024; mm=400/1024; cl=pn(H,W,2.3,lo=1,hi=20,seed=1); f=pn(H,W,.9,lo=40,hi=500,seed=2); f2=pn(H,W,1.8,lo=6,hi=160,seed=3); a=np.array([.470,.452,.420],np.float32); P=np.maximum(pits(H,W,mm,2600,.5,2.6,4,2.5),pits(H,W,mm,60,2.5,5,5,2.4)); hgt=.030*f+.05*f2+.04*cl-P; out('plaster',a[None,None]*(1+.05*cl+.03*f+.04*f2)[...,None],hgt,.82+.03*f*.5+.03*cl,mm,1.0,(1.2,4,12),.75)
def rust():     # rolled steel left outdoors, 0.5 m tile
    H=W=1024; mm=500/1024; cl=pn(H,W,2.0,lo=1,hi=60,seed=1); f=pn(H,W,1.0,lo=30,hi=500,seed=2); t=ss(-.9,1.1,cl+.4*f)[...,None]; a=np.array([.255,.095,.033],np.float32); b=np.array([.085,.052,.040],np.float32); c=np.array([.430,.190,.055],np.float32); alb=a*t+b*(1-t); k=ss(1.0,2.2,pn(H,W,1.6,lo=4,hi=200,seed=3))[...,None]; alb=alb*(1-k)+c*k; out('rust',alb*(1+.10*f)[...,None],.05*f+.10*cl,.78+.05*f*.5,mm)
import sys
for k in (sys.argv[1:] or ['ply','pine','oak','gravel','earth','lime','plaster','rust']): globals()[k]()
