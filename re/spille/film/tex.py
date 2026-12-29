import numpy as np, cv2, json, subprocess, os, sys, math
R=np.random.default_rng(11); SP='/home/claude/work/sp/'; T='tex/'
def raster(svg,w): subprocess.run(['rsvg-convert','-w',str(w),svg,'-o','/tmp/_r.png'],check=True); return cv2.imread('/tmp/_r.png',cv2.IMREAD_UNCHANGED)
def noise(h,w,s,o=3,seed=0,ax=1.,ay=1.):
    r=np.random.default_rng(seed); n=np.zeros((h,w),np.float32); a=1.; t=0
    for k in range(o):
        gh,gw=max(2,int(h/(s*ay))+2),max(2,int(w/(s*ax))+2); g=r.normal(0,1,(gh,gw)).astype(np.float32); n+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); t+=a*a; a*=.55; s=max(1.2,s/2)
    return n/math.sqrt(t)
def warp(im,dx,dy): h,w=im.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(im,X+dx,Y+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def aged(svg,w,cm,out,seed=1,pin=.5,scr=26):
    """flat vector -> screen print on glass that has been lit for fifty years"""
    a=raster(svg,w); h=a.shape[0]; ppc=w/cm; al=a[...,3:].astype(np.float32)/255; c=a[...,:3].astype(np.float32)/255*al; lum=c.max(2)
    key=np.clip((.16-lum)/.10,0,1); ink=c.copy()
    m=(key>.5).astype(np.uint8); ink8=(np.clip(ink,0,1)*255).astype(np.uint8); k3=cv2.dilate(ink8,np.ones((3,3),np.uint8),iterations=max(2,int(ppc*.03))); ink=np.where(m[...,None]>0,k3,ink8).astype(np.float32)/255   # colour runs under the black
    j=ppc*.011; ink=warp(ink,noise(h,w,ppc*.10,2,seed)*j+ppc*.016,noise(h,w,ppc*.10,2,seed+1)*j-ppc*.010); key=warp(key,noise(h,w,ppc*.06,2,seed+2)*j,noise(h,w,ppc*.06,2,seed+3)*j)
    ink=cv2.GaussianBlur(ink,(0,0),ppc*.007); key=cv2.GaussianBlur(key,(0,0),ppc*.004)
    d=1+.045*noise(h,w,ppc*1.6,4,seed+4)+.03*noise(h,w,ppc*.05,2,seed+5)+.022*noise(h,w,ppc*.09,2,seed+6,ax=60,ay=.8); ink=np.clip(ink,0,1)**np.clip(d,.7,1.4)[...,None]
    ink[...,0]*=.93; ink[...,1]*=.985    # yellowed varnish
    leak=np.zeros((h,w),np.float32); r=np.random.default_rng(seed+9); n=int(w*h/ppc/ppc*pin)
    for _ in range(n): x,y=r.integers(0,w),r.integers(0,h); cv2.circle(leak,(int(x),int(y)),int(max(1,r.gamma(1.4,.009)*ppc)),float(r.uniform(.25,1)),-1,cv2.LINE_AA)
    for _ in range(scr):
        x,y=r.uniform(0,w),r.uniform(0,h); a_=r.uniform(0,math.pi); L=r.gamma(2,ppc*.55); p=[(x,y)]
        for i in range(8): a_+=r.normal(0,.05); p.append((p[-1][0]+math.cos(a_)*L/8,p[-1][1]+math.sin(a_)*L/8))
        cv2.polylines(leak,[np.int32(np.array(p)*16)],False,float(r.uniform(.1,.55)),max(1,int(ppc*.010)),cv2.LINE_AA,4)
    leak=cv2.GaussianBlur(leak,(0,0),max(.5,ppc*.004)); K=np.clip(key-leak*.8,0,1); im=ink*(1-K[...,None])+np.array([.010,.012,.014])*K[...,None]
    im=np.where(leak[...,None]*key[...,None]>.02,im*(1-leak[...,None]*key[...,None]*.6)+np.array([.55,.78,.95])*leak[...,None]*key[...,None]*.6,im); cv2.imwrite(T+out,(np.clip(im,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]); return h
def lampfield(cells,holes,W,H,w,out,seed=3,ids_svg=None):   # ids_svg: the true outline of every lamp box, so that no box shows through its neighbour
    h=int(w*H/W); X,Y=np.meshgrid((np.arange(w)+.5)*W/w,(np.arange(h)+.5)*H/h); r=np.random.default_rng(seed); f=np.zeros((h,w),np.float32)
    for y in np.arange(3.2,H,8.2):
        for x in np.arange(3.6+(int(y)%2)*3.8,W,8.4): xx=x+r.normal(0,.5); yy=y+r.normal(0,.5); f+=r.uniform(.72,1.12)/(1+((X-xx)**2+(Y-yy)**2)/7.5)**1.35
    f=.30+.62*f/f.mean()*.62; ids=np.zeros((h,w),np.uint8); shape=None
    if ids_svg: shape=raster(ids_svg,w)[...,2]; shape=cv2.resize(shape,(w,h),interpolation=cv2.INTER_NEAREST)
    for i,c in enumerate(cells):
        cx,cy,hw,hh=c[:4]
        if hw*hh>30: print('open field',c); continue
        m=cv2.dilate((shape==i+1).astype(np.uint8),np.ones((3,3),np.uint8),iterations=max(1,int(.13*w/W)))>0 if shape is not None else (abs(X-cx)<hw+.17)&(abs(Y-cy)<hh+.17); g=r.uniform(.86,1.1); xx=cx+r.normal(0,.18); yy=cy+r.normal(0,.18)
        q=g*(.34+1.0/(1+((X-xx)**2+(Y-yy)**2)/(1.5+.10*hw*hh))**1.25); f=np.where(m,q,f); ids[m]=i+1
    np.save(T+'cells.npy',ids); cv2.imwrite(T+out,np.clip(f/1.6*255,0,255).astype(np.uint8)); print(out,f.min(),f.max(),f.mean())
def prints(w,h,ppc,n,out,seed=5,wipe=1.,spots=None):
    """grease on glass or metal: r = roughness gain (fingerprints, wipes), g = dust, b = scratches"""
    r=np.random.default_rng(seed); g=np.zeros((h,w),np.float32)
    def fp(cx,cy,ang,sc,st):
        R_=int(1.25*ppc*sc); 
        if R_<8: return
        y,x=np.mgrid[-R_:R_,-R_:R_].astype(np.float32)/ (ppc*sc); u=x*math.cos(ang)+y*math.sin(ang); v=-x*math.sin(ang)+y*math.cos(ang)
        nn=noise(2*R_,2*R_,ppc*.35,2,int(r.integers(1e6))); d=np.sqrt((u*1.25)**2+((v+.10)*(.82+.25*(v>0)))**2)+.035*nn+.06*u*v; ph=np.sin(d*2*math.pi/.047); e=np.clip(1-((u/.72)**2+(v/.98)**2),0,1)**.35
        t=np.clip(ph*1.6+.25+.7*noise(2*R_,2*R_,ppc*.04,2,int(r.integers(1e6))),0,1)*e*np.clip(.65+.5*nn,0,1)*st+e*.18*st
        x0,y0=int(cx)-R_,int(cy)-R_; X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(w,x0+2*R_),min(h,y0+2*R_)
        if X1>X0 and Y1>Y0: g[Y0:Y1,X0:X1]=np.maximum(g[Y0:Y1,X0:X1],t[Y0-y0:Y1-y0,X0-x0:X1-x0])
    for i in range(n):
        if spots and i<len(spots): cx,cy=spots[i]; cx*=ppc; cy*=ppc
        else: cx,cy=r.uniform(0,w),r.uniform(0,h)
        a=r.normal(0,.5); 
        for k in range(int(r.integers(1,4))): fp(cx+k*1.7*ppc*math.cos(a+.2)+r.normal(0,.2)*ppc,cy+k*.5*ppc*r.normal(0,1),a+r.normal(0,.15),r.uniform(.85,1.1),r.uniform(.35,1))
    s=np.zeros((h,w),np.float32)
    for i in range(int(16*wipe)):
        cx,cy=r.uniform(0,w),r.uniform(0,h); a=r.uniform(-.7,.7); L=r.uniform(4,16)*ppc; t=np.linspace(0,1,40); px=cx+np.cos(a+t*r.normal(0,.6))*L*t; py=cy+np.sin(a+t*r.normal(0,.6))*L*t; tmp=np.zeros((h//4+1,w//4+1),np.float32)
        cv2.polylines(tmp,[np.int32(np.stack([px,py],1)/4)],False,1.,max(2,int(r.uniform(1.2,3.4)*ppc/4)),cv2.LINE_AA); tmp=cv2.GaussianBlur(tmp,(0,0),ppc*.12); s=np.maximum(s,cv2.resize(tmp,(w,h))*r.uniform(.15,.5))
    s*=np.clip(.6+.6*noise(h,w,ppc*.06,2,seed+3,ax=14,ay=1),0,1); gg=np.clip(np.maximum(g*.95,s*.55)+.08*np.clip(noise(h,w,ppc*4,3,seed+4),0,2),0,1)
    d=np.zeros((h,w),np.float32); 
    for _ in range(int(w*h/ppc/ppc*5)): cv2.circle(d,(int(r.integers(0,w)),int(r.integers(0,h))),0 if r.random()<.8 else 1,float(r.uniform(.3,1)),-1,cv2.LINE_AA)
    for _ in range(int(w*h/ppc/ppc*.35)):   # lint
        x,y=r.uniform(0,w),r.uniform(0,h); a=r.uniform(0,6.28); L=r.uniform(.05,.28)*ppc; p=[(x,y)]
        for k in range(6): a+=r.normal(0,.5); p.append((p[-1][0]+math.cos(a)*L/6,p[-1][1]+math.sin(a)*L/6))
        cv2.polylines(d,[np.int32(np.array(p)*16)],False,float(r.uniform(.3,.9)),1,cv2.LINE_AA,4)
    q=np.zeros((h,w),np.float32)
    for _ in range(int(w*h/ppc/ppc*.55)):
        x,y=r.uniform(0,w),r.uniform(0,h); a=r.normal(0,.7) if r.random()<.6 else r.uniform(0,3.14); L=r.gamma(1.6,1.1)*ppc; b=r.normal(0,.12); p=[]
        for k in range(12): t=k/11; p.append((x+math.cos(a+b*t)*L*t,y+math.sin(a+b*t)*L*t))
        cv2.polylines(q,[np.int32(np.array(p)*16)],False,float(r.uniform(.12,.8)),1,cv2.LINE_AA,4)
    cv2.imwrite(T+out,(np.clip(np.stack([q,d,gg],2),0,1)*255).astype(np.uint8))   # b,g,r
def label(txt,w,h,ppc,size,out,font='900',sp=0):
    f=f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w*ppc)}" height="{int(h*ppc)}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/>'+''.join(f'<text x="{x}" y="{y}" font-family="Albert Sans" font-weight="{font}" font-size="{s}" text-anchor="middle" letter-spacing="{sp}" fill="#000">{t}</text>' for t,x,y,s in txt)+'</svg>'; open('/tmp/l.svg','w').write(f); subprocess.run(['rsvg-convert','/tmp/l.svg','-o',T+out],check=True)
if __name__=='__main__':
    m=json.load(open(SP+'gen/main.json')); aged(SP+'gen/main_art.svg',8192,74.,'back.jpg'); lampfield(m['lamps'],m['holes'],74.,39.2,2048,'back_lf.png',ids_svg=SP+'gen/main_ids.svg' if os.path.exists(SP+'gen/main_ids.svg') else 'gen/main_ids.svg')
    prints(4096,2170,4096/74.,26,'glass_dirt.png',5,1.,[(60,37),(56,38),(20,38),(35,38),(63,33),(8,37)]); prints(4096,1024,4096/74.,34,'con_dirt.png',8,1.4,[(67,8),(64,10),(57,9),(47,9),(37,9),(26,9),(68,5),(3,9)])
    for t,s,o in(('HOLD',1.34,'lb_hold.png'),('NUDGE',1.20,'lb_nudge.png'),('START',1.32,'lb_start.png')): label([(t,4,4+s*.36,s)],8,8,96,s,o,sp=.05)
