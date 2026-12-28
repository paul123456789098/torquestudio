import cv2, numpy as np, random, pickle, glob
random.seed(11); np.random.seed(11)
src,mort,stre,head=pickle.load(open('tex/cells.pkl','rb')); H,W=src.shape[:2]
def wrapblur(a,s):
    p=int(s*4)+2; b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP); return cv2.GaussianBlur(b,(0,0),s)[p:-p,p:-p]
ms=cv2.GaussianBlur(mort,(0,0),1.4)
lib={'s':[],'h':[]}
for kind,cells in (('s',stre),('h',head)):
    for (y0,y1,x0,x1) in cells:
        m=14; ya,yb,xa,xb=y0-m,y1+m,x0-m,x1+m
        if ya<0 or yb>H or xa<0 or xb>W: continue
        a=src[ya:yb,xa:xb]; k=(ms[ya:yb,xa:xb]<.42).astype(np.uint8)
        k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
        n,lab,st,ce=cv2.connectedComponentsWithStats(k); 
        cy,cx=k.shape[0]//2,k.shape[1]//2; l=lab[cy,cx] or (1+int(np.argmax(st[1:,4])))
        b=(lab==l).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
        X,Y,w,h,ar=cv2.boundingRect(b)+(int(b.sum()),)
        if ar/(w*h)<.86 or not(95<h<150): continue
        al=cv2.GaussianBlur(cv2.erode(b,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.3)
        lib[kind].append((a[Y:Y+h,X:X+w].copy(),al[Y:Y+h,X:X+w].copy()))
print({k:len(v) for k,v in lib.items()})
P=4096; NC=56; NU=12; PX=P/4050.; PY=P/4200.
pl=cv2.imread(glob.glob('/home/claude/torquestudio/lamplight/img/tp-plaster.*')[0]).astype(np.float32)/255
pl=cv2.resize(pl,(P//2,P//2)); pl=np.tile(pl,(2,2,1)); pg=pl.mean(2); pg=pg/wrapblur(pg,60)
nz=np.random.randn(P,P).astype(np.float32); nf=wrapblur(nz,1.2); nf/=nf.std(); nm=wrapblur(nz,5); nm/=nm.std()
base=np.array([.300,.325,.345],np.float32)
col=base*(1+.09*nf+.05*nm)[...,None]*pg[...,None]
hgt=np.full((P,P),.0,np.float32)+.022*nf+.02*nm; bid=np.zeros((P,P),np.float32); bod=np.zeros((P,P),np.float32)
last=[]
for i in range(NC):
    cy=(i+.5)*P/NC; cur=(i%2)*.5*337.5*PX+random.uniform(-4,4)
    for u in range(NU):
        for kind,cw,bw in (('s',225,220),('h',112.5,107.5)):
            cx=cur+cw*PX/2; cur+=cw*PX
            L=lib[kind]; src_kind=kind; cut=0
            if kind=='h' and random.random()<.62: L=lib['s']; cut=random.choice([-1,1])
            for _ in range(30):
                ci=random.randrange(len(L))
                if (id(L),ci) not in last[-46:]: break
            last.append((id(L),ci)); a,al=L[ci]
            if cut:
                w0=int(a.shape[1]*.485)
                a,al=(a[:,:w0],al[:,:w0].copy()) if cut<0 else (a[:,-w0:],al[:,-w0:].copy())
                r=7; e=np.ones(w0,np.float32); e[:r]=np.linspace(0,1,r); 
                al=al*(e[::-1] if cut<0 else e)
            if random.random()<.5: a,al=a[:,::-1],al[:,::-1]
            if random.random()<.35: a,al=a[::-1],al[::-1]
            bwp=(bw+random.uniform(-3,3))*PX; bhp=(69.5+random.uniform(-1.6,1.6))*PY
            a=cv2.resize(a,(int(bwp),int(bhp)),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(int(bwp),int(bhp)),interpolation=cv2.INTER_AREA)
            g=a.copy(); lum=g.mean(2,keepdims=True)
            mean=lum.mean(); f=random.gauss(1,.10)*(.40/max(mean,.2))**.45
            t=np.array([random.uniform(.92,1.06),random.uniform(.95,1.04),random.uniform(.96,1.05)],np.float32); g=g*f*t
            rr=random.random()
            if kind=='h' and rr<.17: g=(lum*.62+g*.16)*np.array([1.10,.99,.97],np.float32)*.74
            elif rr<.10: g=g*.70+lum*.07
            elif rr>.965: g=g*.75+lum*.38
            ang=random.gauss(0,.22); pad=8
            hh,ww=al.shape; M=cv2.getRotationMatrix2D((ww/2,hh/2),ang,1); M[:,2]+=pad+np.array([random.random(),random.random()])
            g=cv2.warpAffine(g,M,(ww+2*pad,hh+2*pad),borderMode=cv2.BORDER_REPLICATE); al2=cv2.warpAffine(al,M,(ww+2*pad,hh+2*pad))
            x0=int(cx-ww/2-pad); y0=int(cy-hh/2-pad+random.uniform(-1.5,1.5)); Y=np.arange(y0,y0+hh+2*pad)%P; X=np.arange(x0,x0+ww+2*pad)%P; I=np.ix_(Y,X)
            A=al2[...,None]; col[I]=col[I]*(1-A)+g*A
            tl=(np.linspace(-1,1,hh+2*pad)[:,None]*random.uniform(-.07,.07)+np.linspace(-1,1,ww+2*pad)[None,:]*random.uniform(-.05,.05)+random.uniform(-.09,.09)).astype(np.float32)
            hgt[I]=hgt[I]*(1-al2)+(.80+tl)*al2; bod[I]=np.maximum(bod[I],al2); bid[I]=np.where(al2>.5,random.random(),bid[I])
lum=col.mean(2); det=np.clip(lum-wrapblur(lum,8),-.14,.14)
h=wrapblur(hgt,1.5)*.75+wrapblur(hgt,4.5)*.25+det*(.28+.75*bod)
h=np.clip((h+.12)/1.25,0,1)
cv2.imwrite('blend/tex/brick_col.jpg',np.clip(col*255,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
cv2.imwrite('blend/tex/brick_h.png',(h*65535).astype(np.uint16))
cv2.imwrite('blend/tex/brick_r.jpg',(np.clip(.88-.14*bod-.5*det,.45,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
s=cv2.resize(np.clip(col*255,0,255).astype(np.uint8),(1400,1400),interpolation=cv2.INTER_AREA)
z=np.clip(col[1000:1700,1000:2400]*255,0,255).astype(np.uint8)
cv2.imwrite('ref/brick_syn.jpg',np.vstack([s[:600],z[:560],cv2.cvtColor((h[1000:1400,1000:2400]*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)]),[cv2.IMWRITE_JPEG_QUALITY,88])
