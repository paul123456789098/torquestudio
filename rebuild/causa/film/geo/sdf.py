# stones as signed distance fields: precise cuts in raw rock. units: cm, y up, y=0 is the dressed top, z+ is the front
import numpy as np, numba as nb, time, sys
from numba import njit, prange
f4=np.float32
@njit(fastmath=True,inline='always')
def h3(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff; n=((n^(n>>16))*2246822519)&0xffffffff
    return (n^(n>>15))&0xffffffff
@njit(fastmath=True)
def pn(x,y,z,s): # gradient noise, about -1..1
    i=int(np.floor(x));j=int(np.floor(y));k=int(np.floor(z)); fx=x-i;fy=y-j;fz=z-k
    u=fx*fx*fx*(fx*(fx*6-15)+10);v=fy*fy*fy*(fy*(fy*6-15)+10);w=fz*fz*fz*(fz*(fz*6-15)+10); r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2):
                h=h3(i+a,j+b,k+c,s); gx=((h&1023)/511.5-1.);gy=(((h>>10)&1023)/511.5-1.);gz=(((h>>20)&1023)/511.5-1.)
                r+=(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*(gx*(fx-a)+gy*(fy-b)+gz*(fz-c))
    return r*1.5
@njit(fastmath=True)
def fbm(x,y,z,s,o):
    a=.5;r=0.
    for i in range(o): r+=a*pn(x,y,z,s+i*17); x*=2.03;y*=2.03;z*=2.03;a*=.5
    return r
@njit(fastmath=True)
def facet(x,y,z,s): # tilted planes per cell: the way rock breaks
    i=int(np.floor(x));j=int(np.floor(y));k=int(np.floor(z)); bd=1e9;br=0.
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                h=h3(i+a,j+b,k+c,s); px=i+a+(h&1023)/1023.;py=j+b+((h>>10)&1023)/1023.;pz=k+c+((h>>20)&1023)/1023.
                dx=x-px;dy=y-py;dz=z-pz;d=dx*dx+dy*dy+dz*dz
                if d<bd:
                    bd=d; g=h3(i+a,j+b,k+c,s+99); br=dx*((g&1023)/511.5-1)+dy*(((g>>10)&1023)/511.5-1)+dz*(((g>>20)&1023)/511.5-1)+(((g>>5)&1023)/511.5-1)*.42
    return br
@njit(fastmath=True,inline='always')
def ss(a,b,x):
    t=(x-a)/(b-a); t=0. if t<0 else 1. if t>1 else t; return t*t*(3-2*t)
@njit(fastmath=True,inline='always')
def smax(a,b,k):
    h=max(k-abs(a-b),0.)/k; return max(a,b)+h*h*k*.25
@njit(fastmath=True)
def dressed(x,y,z,hx,hy,hz,s,chip,r0): # sawn block, centred, with broken arrises
    qx=abs(x)-hx;qy=abs(y)-hy;qz=abs(z)-hz
    d=max(qx,qy,qz)
    if d>14 or d<-34: return d
    ox=max(qx,0.);oy=max(qy,0.);oz=max(qz,0.); 
    if d>0: d=np.sqrt(ox*ox+oy*oy+oz*oz)
    n1=pn(x*.021,y*.021,z*.021,s); n2=pn(x*.07,y*.07,z*.07,s+3); n3=pn(x*.23,y*.23,z*.23,s+7)
    w=r0*(1.+.55*n2)+chip*(ss(.18,.62,n1+.42*n2)*(2.2+1.9*n2+.9*n3)+ss(.33,.7,n2+.25*n1)*(1.1+.8*n3))
    e=max(qx+qy,qx+qz,qy+qz)*.7071+w*.7071
    c=(qx+qy+qz)*.57735+w*1.02
    return max(d+n1*.22+n3*.05,e+n3*.28,c+n3*.2)
@njit(fastmath=True)
def brk(x,y,z,s): # broken face as a height over the smooth form, so nothing floats and nothing gets paper thin
    wx=x+16*pn(x*.011,y*.011,z*.011,s+1);wy=y+12*pn(x*.011+5,y*.011,z*.011,s+2);wz=z+16*pn(x*.011,y*.011+9,z*.011,s+3)
    f=facet(wx*.0088,wy*.0150,wz*.0088,s)*.92+facet(wx*.024,wy*.043,wz*.024,s+11)*.40+facet(wx*.060,wy*.095,wz*.060,s+23)*.13
    b=(y+7*pn(x*.02,y*.006,z*.02,s+31))/21.; fb=b-np.floor(b); st=(fb*fb*fb*(fb*(fb*6-15)+10)-fb)       # bedding ledges
    return f+st*.42*(.5+.8*pn(x*.013,y*.02,z*.013,s+33))+.08*pn(x*.05,y*.10,z*.05,s+5)
@njit(fastmath=True)
def under(x,y,z,hx,hz,top,depth,s,sq): # raw root below a dressed top: like a tooth pulled out of the ground
    # footprint shrinks with depth, several lobes
    t=(top-y)/depth; n=fbm(x*.0062+3.1,.7,z*.0088,s,3)
    dep=depth*(1.+1.05*n); t=(top-y)/max(dep,20.)
    k=np.sqrt(max(1-min(max(t,0.),1.)**1.45,0.))
    ax=abs(x)/(hx*k+1e-3);az=abs(z)/(hz*k+1e-3)
    e=(ax**sq+az**sq)**(1./sq)
    dd=(e-1)*min(hx,hz)*max(k,.12)*.9
    dd=max(dd,(top-dep-y)*.7)
    return max(dd,y-top)
@njit(fastmath=True)
def root(x,y,z,hx,hz,top,depth,s,sq,amp,s2):
    d=under(x,y,z,hx,hz,top,depth,s,sq)
    if d>amp*1.9 or d<-amp*2.4: return d*.8
    e=1.5; gx=under(x+e,y,z,hx,hz,top,depth,s,sq)-d;gy=under(x,y+e,z,hx,hz,top,depth,s,sq)-d;gz=under(x,y,z+e,hx,hz,top,depth,s,sq)-d
    l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-6; c=d
    return (d+amp*brk(x-gx/l*c,y-gy/l*c,z-gz/l*c,s2))*.8
@njit(fastmath=True)
def b2(x,y,z,hz): # smooth boulder for the seat
    ex=(x-46)/540.;ey=(y+505)/196.; b=(np.sqrt(ex*ex+ey*ey)-1)*180.
    b1=(np.sqrt(((x-318)/206.)**2+((y+330)/330.)**2)-1)*190.; bb=(np.sqrt(((x+245)/190.)**2+((y+400)/190.)**2)-1)*160.
    b=min(b,min(b1,bb)); b=max(b,abs(z)-hz-34*(1-ss(-60,60,b+90))); return max(b,abs(z)-hz*1.02)
@njit(fastmath=True)
def b11(x,y,z,hz): # the seat again, cut for a narrow page
    ex=(x-30)/372.;ey=(y+392)/158.; b=(np.sqrt(ex*ex+ey*ey)-1)*140.
    b1=(np.sqrt(((x-224)/142.)**2+((y+262)/262.)**2)-1)*138.; bb=(np.sqrt(((x+176)/150.)**2+((y+316)/160.)**2)-1)*125.
    b=min(b,min(b1,bb)); b=max(b,abs(z)-hz-30*(1-ss(-50,50,b+76))); return max(b,abs(z)-hz*1.02)
@njit(fastmath=True)
def b8(x,y,z,W,Hh,hz,s):
    n0=fbm(x*.004,y*.004,.4,s,3); b=((abs(x)/(W*(1+.10*n0)))**5+(abs(y)/(Hh*(1+.16*n0)))**5)**.2; return max((b-1)*min(W,Hh)*.9,abs(z)-hz)
@njit(fastmath=True)
def rawness(kind,p,x,y,z): # 0 on sawn faces, 1 on broken rock
    s=int(p[7])
    if kind==0:
        if p[3]<=0: return 0.
        d=dressed(x,y+p[1]*.5,z,p[0]*.5,p[1]*.5,p[2]*.5,s,0.,p[5]); lip=p[1]*p[8]+p[1]*.13*fbm(x*.010,.3,z*.010,s+40,3)*2+min(p[1]*.05,5.)*pn(x*.06,.7,z*.06,s+41)
        return max(ss(1.2,5.,abs(d)),ss(-1.,4.,-(y+lip)))
    if kind==2:
        r=np.sqrt(x*x+y*y); hz=p[2]*.5; m=min(abs(z-hz*.86),abs(p[0]-r),abs(-z-hz*.9),abs(y+62)); m=min(m,abs(x+352))
        return ss(1.8,6.,m)
    if kind==11:
        r=np.sqrt(x*x+y*y); hz=p[2]*.5; m=min(abs(z-hz*.86),abs(p[0]-r),abs(-z-hz*.9),abs(y+46)); m=min(m,abs(x+282))
        return ss(1.8,6.,m)
    if kind==8:
        hz=p[2]*.5; m=min(abs(z-hz*.80),abs(-z-hz*.85)); 
        if p[3]>0: m=min(m,abs(max(abs(x)-p[3]*.5,abs(y)-p[8]*.5)))
        return ss(1.8,6.,m)
    return 0.
@njit(fastmath=True)
def cast(d2,f,x,y,z,s,chip,r0): # any outline drawn on the front, cast through, arrises broken here and there
    if d2>14 or f>14 or d2<-40 or f<-40: return max(d2,f)
    n1=pn(x*.021,y*.021,z*.021,s); n2=pn(x*.07,y*.07,z*.07,s+3); n3=pn(x*.23,y*.23,z*.23,s+7)
    w=r0*(1.+.55*n2)+chip*(ss(.18,.62,n1+.42*n2)*(2.2+1.9*n2+.9*n3)+ss(.33,.7,n2+.25*n1)*(1.1+.8*n3))
    return max(max(d2,f)+n1*.22+n3*.05,(d2+f)*.7071+w*.7071+n3*.28)
# kinds ------------------------------------------------------------------
@njit(fastmath=True)
def shape(kind,p,x,y,z):
    s=int(p[7])
    if kind==0: # block on a root: w,h,d,root,chip,r0,amp
        hx,h,hz=p[0]*.5,p[1],p[2]*.5
        d=dressed(x,y+h*.5,z,hx,h*.5,hz,s,p[4],p[5])
        if p[3]>0:
            lip=h*p[8]+h*.13*fbm(x*.010,.3,z*.010,s+40,3)*2+min(h*.05,5.)*pn(x*.06,.7,z*.06,s+41) # where the mason stopped
            if y<-lip+30:
                r=root(x,y,z,hx+3.,hz+3.,-lip+4,p[3]+h-lip,s+50,4.2,p[6],s+60)
                dd=max(d,-(y+lip+ 3*pn(x*.05,y*.05,z*.05,s+8)))
                d=min(dd,r)
        if p[9]>0: # a window cut through
            c=-max(abs(x)-p[9]*.5,abs(y+p[11])-p[10]*.5)
            if c>-16: n2=pn(x*.07,y*.07,z*.07,s+3); w=p[5]*(1+.5*n2)+p[4]*ss(.2,.62,pn(x*.021,y*.021,z*.021,s)+.42*n2)*(1.6+1.4*n2); d=max(d,c+pn(x*.02,y*.02,z*.02,s)*.2,(c+abs(z)-hz)*.7071+w*.7071)
        return d
    if kind==1: # all round dressed slab: w,h,d
        return dressed(x,y+p[1]*.5,z,p[0]*.5,p[1]*.5,p[2]*.5,s,p[4],p[5])
    if kind==2: # boulder with a circular seat. origin = centre of the circle. Ri,depth,ang0,ang1
        Ri,hz=p[0],p[2]*.5
        b=b2(x,y,z,hz); amp=p[6]
        if b<amp*1.9 and b>-amp*2.4:
            e=1.5; gx=b2(x+e,y,z,hz)-b;gy=b2(x,y+e,z,hz)-b;gz=b2(x,y,z+e,hz)-b; l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-6
            b=(b+amp*brk(x-gx/l*b,y-gy/l*b,z-gz/l*b,s))*.8
        r=np.sqrt(x*x+y*y); th=np.arctan2(x,-y)*57.2958
        n1=pn(x*.021,y*.021,z*.021,s);n2=pn(x*.07,y*.07,z*.07,s+3);n3=pn(x*.23,y*.23,z*.23,s+7)
        fr=z-hz*.86+n1*.2                                  # sawn front
        bk=-z-hz*.9
        w=1.3*(1+.5*n2)+p[4]*(ss(.2,.62,n1+.42*n2)*(2.4+2*n2)+ss(.35,.7,n2)*(1.1+.7*n3))
        cut=Ri-r+n1*.15                                    # the seat
        d=max(b,fr,bk); d=max(d,cut,(cut+fr)*.7071+w*.7071,(cut+bk)*.7071+w*.7071)
        tr=max(y+62+5*n2,(y+62+cut)*.7071+w)               # right horn is cut level
        tl=max(-x-352.+4*n2,(-x-352.+cut)*.7071+w)
        return max(d,tr,tl)
    if kind==11: # boulder with a circular seat for a narrow page
        Ri,hz=p[0],p[2]*.5
        b=b11(x,y,z,hz); amp=p[6]
        if b<amp*1.9 and b>-amp*2.4:
            e=1.5; gx=b11(x+e,y,z,hz)-b;gy=b11(x,y+e,z,hz)-b;gz=b11(x,y,z+e,hz)-b; l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-6
            b=(b+amp*brk(x-gx/l*b,y-gy/l*b,z-gz/l*b,s))*.8
        r=np.sqrt(x*x+y*y)
        n1=pn(x*.021,y*.021,z*.021,s);n2=pn(x*.07,y*.07,z*.07,s+3);n3=pn(x*.23,y*.23,z*.23,s+7)
        fr=z-hz*.86+n1*.2; bk=-z-hz*.9
        w=1.3*(1+.5*n2)+p[4]*(ss(.2,.62,n1+.42*n2)*(2.4+2*n2)+ss(.35,.7,n2)*(1.1+.7*n3)); cut=Ri-r+n1*.15
        d=max(b,fr,bk); d=max(d,cut,(cut+fr)*.7071+w*.7071,(cut+bk)*.7071+w*.7071)
        tr=max(y+46+5*n2,(y+46+cut)*.7071+w); tl=max(-x-282.+4*n2,(-x-282.+cut)*.7071+w)
        return max(d,tr,tl)
    if kind==3: # trapezoid: top w, base w, h, d
        tw,bw,h,hz=p[0]*.5,p[1]*.5,p[2],p[3]*.5
        nx=h/np.hypot(h,bw-tw);ny=(bw-tw)/np.hypot(h,bw-tw)
        side=(abs(x)-tw)*nx+y*ny
        qs=side;qt=y;qb=-h-y;qz=abs(z)-hz; d=max(qs,qt,qb,qz)
        if d>12 or d<-30: return d
        n1=pn(x*.021,y*.021,z*.021,s);n2=pn(x*.07,y*.07,z*.07,s+3);n3=pn(x*.23,y*.23,z*.23,s+7)
        w=p[5]*(1+.5*n2)+p[4]*(ss(.18,.62,n1+.42*n2)*(2.2+1.9*n2+.9*n3)+ss(.33,.7,n2+.25*n1)*(1.1+.8*n3))
        return max(d+n1*.2,(qs+qz)*.7071+w*.7071+n3*.2,(qt+qz)*.7071+w*.7071,(qt+qs)*.76+w*.6,(qb+qz)*.7071+w*.7071,(qb+qs)*.9+w*.7)
    if kind==4: # disc with a square hole turned on its corner. origin = centre
        Rr,hz,q=p[0],p[2]*.5,p[1]
        r=np.sqrt(x*x+y*y); a=r-Rr; b=q*.7071-(abs(x)+abs(y))*.7071; c=abs(z)-hz; d=max(a,b,c)
        if d>8 or d<-20: return d
        th=np.arctan2(y,x)*Rr
        n1=pn(x*.026,y*.026,z*.026,s);n2=pn(x*.085,y*.085,z*.085,s+3);n3=pn(x*.3,y*.3,z*.3,s+7);n4=pn(x*.9,y*.9,z*.9,s+9)
        w=p[5]*(1+.6*n2+.25*n3)+p[4]*(ss(.22,.6,n1+.45*n2)*(2.+1.9*n2+.9*n3)+ss(.36,.7,n2+.2*n1)*(1.1+.9*n3))
        wi=p[5]*.7*(1+.5*n2)+p[4]*.7*(ss(.3,.62,n1*.6+.6*n2)*(1.8+1.6*n3))
        return max(a+n1*.18+n3*.05+n2*.12,b+n1*.1,c+n1*.12+n2*.05,(a+c)*.7071+w*.7071+n3*.22+n4*.06,(b+c)*.7071+wi*.7071+n3*.15)
    if kind==5: # sphere, turned and a little worn
        r=np.sqrt(x*x+y*y+z*z); d=r-p[0]
        if abs(d)>10: return d
        return d+pn(x*.03,y*.03,z*.03,s)*.5+pn(x*.12,y*.12,z*.12,s+2)*.16+1.6*ss(.45,.75,pn(x*.055,y*.055,z*.055,s+4))
    if kind==6: # bipyramid module of the endless column: half width wide, narrow, h
        h=p[1]; t=abs(y)/(h*.5); hw=p[0]*.5+(p[2]*.5-p[0]*.5)*t; k=np.cos(np.arctan2((p[0]-p[2])*.5,h*.5))
        qx=(abs(x)-hw)*k;qz=(abs(z)-hw)*k;qy=abs(y)-h*.5; d=max(qx,qy,qz)
        if d>10 or d<-20: return d
        n1=pn(x*.03,y*.03,z*.03,s);n2=pn(x*.09,y*.09,z*.09,s+3);n3=pn(x*.3,y*.3,z*.3,s+7)
        w=p[5]*(1+.6*n2)+p[4]*ss(.2,.6,n1+.45*n2)*(1.8+1.6*n2+.8*n3)
        return max(d+n1*.2,(qx+qz)*.7071+w*.7071,(qx+qy)*.72+w*.5,(qz+qy)*.72+w*.5, (abs(y)-0.)*0-3+max(qx,qz))
    if kind==7: # drum
        r=np.sqrt(x*x+z*z)-p[0]; qy=abs(y+p[1]*.5)-p[1]*.5; d=max(r,qy)
        if d>10 or d<-20: return d
        n1=pn(x*.03,y*.03,z*.03,s);n2=pn(x*.09,y*.09,z*.09,s+3)
        return max(d+n1*.3+n2*.12,(r+qy)*.7071+1.2+1.4*ss(.2,.6,n1+.4*n2))
    if kind==8: # rock with a window: outer w,h ; window w,hh at centre ; depth
        W,Hh,hz=p[0]*.5,p[1]*.5,p[2]*.5; ww,wh=p[3]*.5,p[8]*.5
        rz=hz+p[6]*1.5; b=b8(x,y,z,W,Hh,rz,s); amp=p[6] # the raw body is thicker than the slab cut out of it, so the faces stay whole
        if b<amp*1.9 and b>-amp*2.4:
            e=1.5; gx=b8(x+e,y,z,W,Hh,rz,s)-b;gy=b8(x,y+e,z,W,Hh,rz,s)-b;gz=b8(x,y,z+e,W,Hh,rz,s)-b; l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-6
            b=(b+amp*brk(x-gx/l*b,y-gy/l*b,z-gz/l*b,s))*.8
        n1=pn(x*.021,y*.021,z*.021,s);n2=pn(x*.07,y*.07,z*.07,s+3);n3=pn(x*.23,y*.23,z*.23,s+7)
        fr=z-hz*.80+n1*.2; bk=-z-hz*.85; w=1.2*(1+.5*n2)+p[4]*(ss(.2,.62,n1+.42*n2)*(2.2+1.8*n2)+ss(.35,.7,n2)*(1.+.7*n3))
        d=max(b,fr,bk)
        if ww>0:
            c=-max(abs(x)-ww,abs(y)-wh); d=max(d,c,(c+fr)*.7071+w*.7071)
        return d
    if kind==9: # monument with an opening: base w,h,d,R,chip,r0,top w,seed,spring,slot half,round top
        h=p[1]; f=abs(z)-p[2]*.5; n1=pn(x*.021,y*.021,z*.021,s); n2=pn(x*.07,y*.07,z*.07,s+3); n3=pn(x*.23,y*.23,z*.23,s+7)
        hb=p[0]*.5;ht=p[6]*.5; k=np.hypot(h,hb-ht); side=((abs(x)-ht)*h+y*(hb-ht))/k; top=y
        if p[10]>0: 
            R=p[10]; side=abs(x)-R; top=-1e3
            if y>-R: side=np.sqrt(x*x+(y+R)**2)-R
        out=max(side,top,-h-y); yc=-(h-p[8]); o=min(np.sqrt(x*x+(y-yc)**2)-p[3],max(abs(x)-p[9],y-yc))
        w=p[5]*(1+.5*n2)+p[4]*(ss(.18,.62,n1+.42*n2)*(2.4+2.*n2+n3)+ss(.33,.7,n2)*(1.2+.8*n3))
        d=max(out,-o,f)
        if d>16 or d<-40: return d
        return max(d+n1*.4+n2*.35+n3*.12,(f-o)*.7071+w*.7071,(f+side)*.7071+w*.7071,(top+side)*.7071+w*.8,(top+f)*.7071+w*.7071)
    if kind==20: # cradle: part of a ring standing on a foot. Ri,thickness,depth,half angle,chip,r0,foot w,seed,foot h ; origin = centre of the circle
        r=np.sqrt(x*x+y*y); a=p[3]*.0174533; d2=max(p[0]-r,r-p[0]-p[1]); en=abs(x)*np.cos(a)+y*np.sin(a); d2=smax(d2,en,.01)
        yb=-(p[0]+p[1]*.55); yf=-(p[0]+p[1]+p[8]); hw=p[6]*.5+(yb-y)*.10; ft=max(abs(x)-hw,y-yb,yf-y); d2=min(d2,max(ft,p[0]+2.-r)); return cast(d2,abs(z)-p[2]*.5,x,y,z,s,p[4],p[5])
    if kind==21: # a slab with a square opening: w,h,d,-,chip,r0,-,seed,open w,open h,centre above the foot,corner
        d2=max(abs(x)-p[0]*.5,y,-p[1]-y); o=max(abs(x)-p[8]*.5,abs(y+p[1]-p[10])-p[9]*.5); return cast(max(d2,-o),abs(z)-p[2]*.5,x,y,z,s,p[4],p[5])
    if kind==10: # bowl: half a sphere, hollow, rim up
        r=np.sqrt(x*x+y*y+z*z); return max(r-p[0],y+1.5*pn(x*.05,y*.05,z*.05,s)*.3,-(np.sqrt(x*x+(y-p[1])**2+z*z)-p[2]))
    return 1e3
@njit(parallel=True,fastmath=True)
def volume(kind,p,o,n,h):
    v=np.empty((n[0],n[1],n[2]),np.float32)
    for i in prange(n[0]):
        for j in range(n[1]):
            for k in range(n[2]): v[i,j,k]=shape(kind,p,o[0]+i*h,o[1]+j*h,o[2]+k*h)
    return v
@njit(parallel=True,fastmath=True)
def attrs(kind,p,V,e):
    n=len(V); N=np.empty((n,3),np.float32); A=np.empty((n,3),np.float32)
    for q in prange(n):
        x,y,z=V[q]; gx=shape(kind,p,x+e,y,z)-shape(kind,p,x-e,y,z);gy=shape(kind,p,x,y+e,z)-shape(kind,p,x,y-e,z);gz=shape(kind,p,x,y,z+e)-shape(kind,p,x,y,z-e)
        l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-9; gx/=l;gy/=l;gz/=l; N[q,0]=gx;N[q,1]=gy;N[q,2]=gz
        o=0.;w=0.
        for r,k in ((4.,1.),(11.,1.),(28.,.9),(64.,.7)):
            d=shape(kind,p,x+gx*r,y+gy*r,z+gz*r); o+=k*min(max((r-d)/r,0.),1.);w+=k
        A[q,0]=min(max(1-1.05*o/w,0.),1.)
        c=0.
        for r,k in ((2.2,.6),(5.,.4)):
            d=-shape(kind,p,x-gx*r,y-gy*r,z-gz*r); c+=k*min(max((r-d)/r,0.),1.)
        A[q,1]=c
        A[q,2]=rawness(kind,p,x,y,z)
    return N,A
def biggest(V,F):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    n=len(V); g=coo_matrix((np.ones(len(F)*2,np.int8),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(n,n)); _,l=cc(g,False); c=np.bincount(l); k=l==c.argmax(); m=np.cumsum(k)-1; f=k[F[:,0]]; return V[k],m[F[f]]
def mesh(kind,params,lo,hi,h,tris,agg=3.,e=.7,name=''):
    from skimage.measure import marching_cubes
    t=time.time(); p=np.zeros(12,np.float64); p[:len(params)]=params; o=np.array(lo,np.float64); n=((np.array(hi)-o)/h).astype(np.int64)+1
    v=volume(kind,p,o,n,h); 
    V,F,_,_=marching_cubes(v,0.,allow_degenerate=False); V=V*h+o; full=len(F); del v
    if kind in (0,2,8,11,20,21): V,F=biggest(V,F)
    if tris and full>tris:
        pass
    # one consistent orientation, then slide onto the surface without letting any triangle turn over
    V=V.astype(np.float64); N,A=attrs(kind,p,V,e)
    def fn(V): return np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    n0=fn(V)
    if np.einsum('ij,ij->i',n0,N[F[:,0]]).mean()<0: F=F[:,::-1].copy(); n0=fn(V)
    g=shapev(kind,p,V)[:,None]; mv=-N*np.clip(g,-h*.6,h*.6)*.8
    for k in range(4):
        n1=fn(V+mv); bad=np.einsum('ij,ij->i',n0,n1)<.25*np.linalg.norm(n0,axis=1)*np.linalg.norm(n1,axis=1); 
        if not bad.any(): break
        mv[np.unique(F[bad])]*=.0 if k>1 else .3
    V=V+mv; N,A=attrs(kind,p,V,e)
    # normals of folded spots follow the triangles, not the field
    fnm=fn(V); vn=np.zeros_like(V); 
    for k in range(3): np.add.at(vn,F[:,k],fnm)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9; d=np.einsum('ij,ij->i',vn,N); w=np.clip((.55-d)/.4,0,1)[:,None]; N=N*(1-w)+vn*w; N=(N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)).astype(np.float32)
    print(f'{name:9s} grid {n} full {full} tris {len(F)} verts {len(V)} {time.time()-t:.1f}s',flush=True)
    return V.astype(np.float32),F.astype(np.uint32),N,A
@njit(parallel=True)
def shapev(kind,p,V):
    r=np.empty(len(V))
    for i in prange(len(V)): r[i]=shape(kind,p,V[i,0],V[i,1],V[i,2])
    return r
