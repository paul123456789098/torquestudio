# wear, prints, dust and labels for the filmed scenes. grey maps, tileable
import cairocffi as cairo, numpy as np, cv2, math, os, sys
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
def surf(w,h,bg=0.):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_source_rgb(bg,bg,bg); c.paint(); return s,c
def grab(s): 
    a=np.ndarray((s.get_height(),s.get_stride()//4,4),np.uint8,bytes(s.get_data())); return a[:,:s.get_width(),1].copy()
def wrapped(c,w,h,x,y,r,fn):
    for dx in ((0,) if r<x<w-r else (0,w,-w)):
        for dy in ((0,) if r<y<h-r else (0,h,-h)):
            c.save(); c.translate(x+dx,y+dy); fn(c); c.restore()
def stroke(c,L,bend,wd,al,taper=True):
    k=max(3,int(L/26)); 
    pts=[(-L/2+L*i/k, bend*(1-(2*i/k-1)**2)) for i in range(k+1)]
    for i in range(k):
        t=(i+.5)/k; a=al*((math.sin(math.pi*t)**.6) if taper else 1); c.set_source_rgba(1,1,1,a); c.set_line_width(wd*(.6+.8*math.sin(math.pi*t))); c.move_to(*pts[i]); c.line_to(*pts[i+1]); c.stroke()
def random_scratches(w=2048,h=2048,n=2600,seed=1,patches=70):
    R=np.random.default_rng(seed); s,c=surf(w,h); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for _ in range(n):
        L=min(900,12*(1-R.random())**-.85); x,y=R.random()*w,R.random()*h; a=R.random()*math.pi; al=.06+.5*R.random()**3; wd=.5+1.1*R.random()**4; b=R.normal()*L*.03
        wrapped(c,w,h,x,y,L/2+4,lambda c:(c.rotate(a),stroke(c,L,b,wd,al)))
    for _ in range(patches):                                   # scuffs: many lines from one touch
        x,y=R.random()*w,R.random()*h; a=R.random()*math.pi; m=int(6+R.random()*40); L0=30+R.random()*260; sp=2+R.random()*26; k=.04+.22*R.random()**2
        def fn(c):
            r=np.random.default_rng(int(x*7+y)); c.rotate(a)
            for _ in range(m):
                c.save(); c.translate(r.normal()*L0*.16,r.normal()*sp); c.rotate(r.normal()*.03); stroke(c,L0*(.3+.7*r.random()),r.normal()*2,.5+r.random()*1.2,k*(.3+.7*r.random())); c.restore()
        wrapped(c,w,h,x,y,L0+sp*3,fn)
    return grab(s)
def travel_scratches(w=2048,h=4096,n=900,seed=2):
    """along y: the way the belt goes"""
    R=np.random.default_rng(seed); s,c=surf(w,h)
    for _ in range(n):
        L=min(2600,40*(1-R.random())**-1.0); x,y=R.random()*w,R.random()*h; a=math.pi/2+R.normal()*.09; al=.05+.42*R.random()**3; wd=.6+2.2*R.random()**5; b=R.normal()*L*.012
        wrapped(c,w,h,x,y,L/2+8,lambda c:(c.rotate(a),stroke(c,L,b,wd,al)))
    for _ in range(26):
        x,y=R.random()*w,R.random()*h; a=math.pi/2+R.normal()*.2; L0=120+R.random()*700; m=int(10+R.random()*50)
        def fn(c):
            r=np.random.default_rng(int(x*3+y)); c.rotate(a)
            for _ in range(m): c.save(); c.translate(r.normal()*L0*.1,r.normal()*22); stroke(c,L0*(.2+.8*r.random()),r.normal()*4,.6+r.random()*2,.03+.12*r.random()); c.restore()
        wrapped(c,w,h,x,y,L0+90,fn)
    return grab(s)
def fbm(w,h,sx,sy,oct=5,seed=0,gain=.55):
    R=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); a=1.; tot=0
    for o in range(oct):
        gx,gy=max(2,int(sx*2**o)),max(2,int(sy*2**o)); 
        if gx>w or gy>h: break
        g=R.random((gy,gx)).astype(np.float32); g=np.vstack([g,g[:3]]); g=np.hstack([g,g[:,:3]]); b=cv2.resize(g,(int((gx+3)*w/gx),int((gy+3)*h/gy)),interpolation=cv2.INTER_CUBIC); ox,oy=int(w/gx),int(h/gy); b=b[oy:oy+h,ox:ox+w]
        out+=a*(b-.5); tot+=a; a*=gain
    return out/tot*2
def fingerprint(size,seed):
    R=np.random.default_rng(seed); y,x=np.mgrid[0:size,0:size].astype(np.float32); u=(x/size-.5)*2; v=(y/size-.5)*2; w1=fbm(size,size,3,3,3,seed)*.35; w2=fbm(size,size,3,3,3,seed+9)*.35; u2=u+w1; v2=v*.72+w2-.16
    r=np.sqrt(u2**2+v2**2+.01)+.12*np.sin(np.arctan2(v2,u2)*1.+R.random()*6); ridge=.5+.5*np.sin(r*size/ (4.4)*1.0); ridge=np.clip((ridge-.35)*1.9,0,1)
    m=np.clip(1.25-np.sqrt((u/.62)**2+(v/.86)**2)*1.25,0,1); m=np.clip(m*2.2,0,1); p=np.clip(.62+.9*fbm(size,size,4,4,4,seed+3),0,1); return ridge*m*p, m*p
def smudges(w=2048,h=2048,seed=4,n=30,px=170):
    R=np.random.default_rng(seed); out=np.zeros((h,w),np.float32)
    wp=np.clip(fbm(w,h,4,18,6,seed)*1.4-.15,0,1)*.45; wp=cv2.warpAffine(wp,cv2.getRotationMatrix2D((w/2,h/2),18,1.),(w,h),borderMode=cv2.BORDER_WRAP); out+=wp
    for i in range(n):
        s=int(px*(.8+.5*R.random())); rd,m=fingerprint(s,seed*100+i); a=R.random()*360; M=cv2.getRotationMatrix2D((s/2,s/2),a,1.); rd=cv2.warpAffine(rd,M,(s,s)); m=cv2.warpAffine(m,M,(s,s)); k=.35+.65*R.random(); f=(rd*.85+m*.22)*k
        if R.random()<.3: f=cv2.blur(f,(1,int(8+30*R.random())))
        x,y=int(R.random()*w),int(R.random()*h); ys=(np.arange(s)+y)%h; xs=(np.arange(s)+x)%w; out[np.ix_(ys,xs)]=np.maximum(out[np.ix_(ys,xs)],f)
    return (np.clip(out,0,1)*255).astype(np.uint8)
def dust(w=2048,h=2048,n=9000,fib=260,seed=5):
    R=np.random.default_rng(seed); s,c=surf(w,h); dens=np.clip(fbm(w,h,5,5,4,seed)+.55,0.05,1)
    i=0
    while i<n:
        x,y=R.random()*w,R.random()*h
        if R.random()>dens[int(y),int(x)]: continue
        r=.35+1.5*R.random()**5; al=.25+.75*R.random(); wrapped(c,w,h,x,y,3,lambda c:(c.set_source_rgba(1,1,1,al),c.arc(0,0,r,0,6.3),c.fill())); i+=1
    for _ in range(fib):
        x,y=R.random()*w,R.random()*h; L=12+70*R.random()**2; a=R.random()*6.3; b=[R.normal()*L*.5 for _ in range(4)]; al=.25+.5*R.random(); wd=.5+.5*R.random()
        wrapped(c,w,h,x,y,L*2,lambda c:(c.rotate(a),c.set_source_rgba(1,1,1,al),c.set_line_width(wd),c.move_to(-L/2,0),c.curve_to(-L/6,b[0],L/6,b[1],L/2,b[2]),c.stroke()))
    return grab(s)
def brushed(w=2048,h=2048,seed=6):
    """grain along x"""
    R=np.random.default_rng(seed); out=np.zeros((h,w),np.float32)
    for k,(lx,a) in enumerate(((300,.5),(90,.32),(1400,.45))):
        g=R.random((h,max(4,int(w/lx*3)))).astype(np.float32); g=np.hstack([g,g[:,:4]]); b=cv2.resize(g,(int(w*(g.shape[1])/(g.shape[1]-4)),h),interpolation=cv2.INTER_CUBIC)[:,:w]; out+=a*(b-.5)
    out=out/out.std()*.16+.5; return (np.clip(out,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs(T,exist_ok=True); W=cv2.imwrite; 
    W(f'{T}/scratch.jpg',random_scratches(),[1,93]); W(f'{T}/travel.jpg',travel_scratches(),[1,93]); W(f'{T}/smudge.jpg',smudges(),[1,93]); W(f'{T}/dust.jpg',dust(),[1,93]); W(f'{T}/brushed.jpg',brushed(),[1,95])
    a=[cv2.resize(cv2.imread(f'{T}/{k}.jpg',0),(500,500),interpolation=cv2.INTER_AREA) if k!='smudge' else cv2.imread(f'{T}/{k}.jpg',0)[:500,:500] for k in('scratch','travel','smudge','dust','brushed')]; W('out/tex.jpg',np.hstack(a),[1,88])
