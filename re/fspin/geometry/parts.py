from sdfkit import *
import sys
TAU=2*np.pi
def rep(a,n,off=0.): S=TAU/n; return a-S*(np.round(a/S-off)+off)
def polar(Y,Z):
    yy,zz=np.meshgrid(Y,Z,indexing='ij'); return yy,zz,np.hypot(yy,zz),np.arctan2(yy,zz)
def slices(lo,hi,h,fn):
    X,Y,Z=grid(lo,hi,h); P=polar(Y,Z); out=np.empty((len(X),len(Y),len(Z)),F)
    for i,x in enumerate(X): out[i]=fn(x,*P)
    return out,lo
def nut(h):
    body=[(109,29.5),(109,54),(113,57.5),(117,57.5),(119.5,54),(121,47.5),(149,45.5),(154,41),(154.5,37),(150,33.5),(146,31),(140,29.5)]
    def f(x,yy,zz,r,a):
        xx=np.full(r.shape,x,F); d=closed2(xx,r,body)-.7
        b=rep(a,12); g=rbox2(np.abs(r*np.sin(b))-6.3,42.6-r*np.cos(b),1.8); g=np.maximum(g,122.5-x); d=smax(d,-g,1.0)
        b=rep(a,12,.5); g=np.hypot(r*np.sin(b),r*np.cos(b)-52.9)-1.7; g=np.maximum(g,115.2-x); d=smax(d,-g,.4)
        t=np.abs(r-29.4-1.1*np.abs(((x+a/TAU*4)%4)/4*2-1))   # thread shadow inside the bore
        return np.maximum(d,-(np.maximum(r-(29.6+1.1*np.abs(((x+a/TAU*4)%4)/4*2-1)),x-145)))
    return slices((106,-62,-62),(158,62,62),h,f)
def axle(h):
    prof=[(-64,0),(-64,40),(-40,44),(20,44),(24,40),(50,40),(52.5,50),(53.5,60),(60.5,60),(61.5,52),(63,34),(66,29.2),(140,28.8),(145,25),(146,17),(139,15.5),(120,15),(120,0)]
    def f(x,yy,zz,r,a):
        xx=np.full(r.shape,x,F); d=closed2(xx,r,prof)-.5
        if x>84:
            t=.9*np.abs(((x+a/TAU*4)%4)/4*2-1); d=smax(d,-(np.maximum(np.maximum(28.4+t-r,0),0)*0+ (28.0+t-r)*-1.)*-1.,.1) if False else np.maximum(d,r-(28.0+t))
        b=rep(a,6,.5); sl=np.maximum(np.abs(r*np.sin(b))-3.1,18-r); sl=np.maximum(sl,130-x); d=smax(d,-sl,.8)       # retaining slots at the tip
        b=rep(a,15); lh=np.hypot(r*np.sin(b),r*np.cos(b)-68)-5.2; lh=np.maximum(lh,-(60-np.abs(x-57)))
        d=smax(d,-(np.hypot(r*np.sin(b),r*np.cos(b)-51)-3.6 if 50<x<64 else np.full(r.shape,9.,F)),.8)
        b=rep(a,5,.5); q=np.hypot(r*np.sin(b),r*np.cos(b)-83); lobe=np.maximum(q-10.5,np.abs(x-57)-3.4)-.6; d=smin(d,lobe,16 if 50<x<64 else .1); pg=np.maximum(q-7.0,np.abs(x-72)-19)-.8; d=smin(d,pg,1.2); cx=np.arctan2(r*np.sin(b),r*np.cos(b)-83); hx=q*np.cos(((cx+np.pi/6)%(np.pi/3))-np.pi/6)-3.4; d=smax(d,-np.maximum(hx,86.5-x),.2)
        if -40<x<20:                                                                                              # cooling fins of the bearing carrier
            d=np.maximum(d,-np.maximum(38.5-r,1.5-np.abs(((x+40)%6)-3)*1.0-0)) if False else d
            fin=np.abs(((x+40)%7.5)/7.5*2-1); d=np.maximum(d,r-(38.5+6*np.clip((fin-.35)*4,0,1)))
        return d
    return slices((-68,-98,-98),(150,98,98),h,f)
def disc(h):
    C=22.;H=16.
    def f(x,yy,zz,r,a):
        d=rbox2(np.abs(r-127.5)-38.5,np.full(r.shape,abs(x-C)-H,F),1.1)
        d=smax(d,-(rbox2(np.abs(r-131)-31,np.full(r.shape,H-.45-abs(x-C),F)*-1.*-1.,.2) if False else np.maximum(np.abs(r-132)-31.5,(H-.45)-abs(x-C))),.2)
        # 365 cross-drilled holes: seventy-three lines of five, laid on a spiral
        for k in range(5):
            rk=103.5+k*13.4; b=rep(a+.052*k,73); q=np.hypot(r*np.sin(b),r*np.cos(b)-rk)-2.45
            d=smax(d,-q,.5); d=smax(d,-np.maximum(q-.9+(H-abs(x-C)),0*q-1),.2) if False else d
            cs=q-np.maximum(abs(x-C)-(H-1.0),0); d=np.maximum(d,-cs)
        # vane channels between the two faces, seen from the rim of the disc
        b=rep(a-(r-100)*.0042,73,.5); vn=rbox2(np.abs(r*np.sin(b))-(r*TAU/73*.5-2.3),np.full(r.shape,abs(x-C)-7.2,F),2.4); d=smax(d,-np.maximum(vn,97-r),.7)
        # 24 drive notches on the inner diameter
        b=rep(a,24); q=np.hypot(r*np.sin(b),r*np.cos(b)-89.0)-6.3; d=smax(d,-q,.6)
        return d
    return slices((3,-168,-168),(41,168,168),h,f)
def bell(h):
    C=22.
    def f(x,yy,zz,r,a):
        s=np.clip((r-40)/44,0,1); xm=46-22*s**1.3
        ring=rbox2(np.abs(r-80.5)-4.6,np.full(r.shape,abs(x-C)-6.5,F),1.2)
        hubr=rbox2(np.abs(r-45.5)-4.0,np.full(r.shape,abs(x-47)-6.5,F),1.2)
        b=rep(a,7); y=r*np.sin(b); z=r*np.cos(b); w=5.2+3.4*np.abs(s-.5)*2
        arm=rbox2(np.abs(y)-w,np.abs(x-xm)/1.12-4.6,1.6); arm=np.maximum(arm,np.maximum(44-z,z-82))
        d=smin(smin(ring,hubr,2),arm,7)
        g=np.maximum(rbox2(np.abs(y)-1.9,(xm+2.6-x)/1.12,.6),np.abs(z-63)-13); d=smax(d,-g,.6)
        b=rep(a,24); lug=rbox2(np.hypot(r*np.sin(b),r*np.cos(b)-88.6)-7.6,np.full(r.shape,abs(x-C)-6.5,F),1.0); d=smin(d,lug,2.2)
        d=smax(d,-(np.hypot(r*np.sin(b),r*np.cos(b)-89.2)-3.4),.4)
        return np.maximum(d,41-r)
    return slices((8,-99,-99),(56,99,99),h,f)
def bobbins(h):
    C=22.
    def f(x,yy,zz,r,a):
        b=rep(a,24); q=np.hypot(r*np.sin(b),r*np.cos(b)-89.2)
        d=rbox2(q-3.2,np.full(r.shape,abs(x-C)-11.5,F),.4)
        hd=rbox2(q-6.3,np.full(r.shape,abs(abs(x-C)-10.2)-1.9,F),.7); d=np.minimum(d,hd)
        c=np.arctan2(r*np.sin(b),r*np.cos(b)-89.2); hx=q*np.cos(((c+np.pi/6)%(np.pi/3))-np.pi/6)-2.5
        return smax(d,-np.maximum(hx,10.6-(x-C)),.2)
    return slices((6,-99,-99),(38,99,99),h,f)
if __name__=='__main__':
    h=float(sys.argv[2]); fld,o=globals()[sys.argv[1]](h); v,f,n,c=polygonise(fld,o,h); np.savez(f'{sys.argv[1]}_{h}.npz',v=v,f=f,n=n,c=c)
