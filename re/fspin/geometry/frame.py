"""stand plates, start lamps, small hardware"""
from sdfkit import *
import sys
def plate(h):
    # an A shaped bearing plate, 14 mm thick; y across, z up, axle at z=395
    T=7.
    X,Y,Z=grid((-24,-250,0),(24,250,480),h); yy,zz=np.meshgrid(Y,Z,indexing='ij'); ay=np.abs(yy)
    out=closed2(ay,zz,[(0,430),(44,400),(60,372),(226,46),(232,30),(232,8),(-1,8),(-1,430)])
    d=smin(np.hypot(yy,zz-395)-62,out,26)
    cut=closed2(ay,zz,[(-1,318),(20,318),(34,306),(148,82),(146,58),(130,48),(-1,48)])-4
    d=smax(d,-cut,14)
    # slots following the legs
    t=np.array([.34,.62]); 
    ex,ey=(218-52),(38-372); L=np.hypot(ex,ey); px=((ay-52)*ex+(zz-372)*ey)/L; py=np.abs(-(ay-52)*ey+(zz-372)*ex)/L if False else ((ay-52)*(-ey)+(zz-372)*ex)/L
    for a,b in((60,118),(146,214),(242,300)):
        q=np.hypot(px-np.clip(px,a,b),py+22)-8.0; d=smax(d,-q,2)
    d=smax(d,-(np.hypot(yy,zz-395)-41.5),1)
    b=np.arctan2(yy,zz-395); r=np.hypot(yy,zz-395); S=2*np.pi/8; b1=b-S*np.round(b/S); bolt=np.hypot(r*np.sin(b1),r*np.cos(b1)-52)
    f=np.empty((len(X),len(Y),len(Z)),F)
    for i,x in enumerate(X):
        e=rbox2(d,np.full(d.shape,abs(x)-T,F),2.0)
        ring=rbox2(np.abs(r-50)-9.5,np.full(d.shape,abs(x)-15,F),2.2); e=smin(e,ring,3)
        hd=np.maximum(bolt-4.6,abs(x)-19)-.7; c=np.arctan2(r*np.sin(b1),r*np.cos(b1)-52); hx=bolt*np.cos(((c+np.pi/6)%(np.pi/3))-np.pi/6)-2.6; hd=np.maximum(hd,-np.maximum(hx,16.6-abs(x))); e=np.minimum(e,hd)
        foot=rbox2(np.maximum(np.abs(ay-196)-42,np.abs(zz-10)-9.5),np.full(d.shape,abs(x)-22,F),3.5); e=smin(e,foot,8)
        f[i]=np.maximum(e,.6-zz)
    return f,(-24,-250,0)
def lamp(h):
    # start light: black cast housing, deep round lens seat, half hood; faces -y
    X,Y,Z=grid((-152,-120,-152),(152,62,152),h); f=np.empty((len(X),len(Y),len(Z)),F)
    yy,zz=np.meshgrid(Y,Z,indexing='ij')
    for i,x in enumerate(X):
        r=np.hypot(x,zz); m=np.maximum(abs(x),np.abs(zz)); q=np.hypot(np.maximum(abs(x)-104,0),np.maximum(np.abs(zz)-104,0))+np.minimum(np.maximum(abs(x),np.abs(zz))-104,0)-40
        d=rbox2(q,np.abs(yy-20)-34,7)
        for k in range(5): d=smax(d,-np.maximum(np.maximum(np.abs(yy-(8+k*9))-1.7,-(q+5)),-q-9),.8)     # cooling ribs round the body
        d=smax(d,-np.maximum(r-117,-yy-2+0*r-(-2) if False else yy-8),2.5)
        hood=np.abs(r-123)-3.2; cutp=yy*-1.-(18+74*np.clip((zz+60)/180,0,1)); hood=np.maximum(hood,np.maximum(cutp,yy+6))
        d=smin(d,hood,4)
        sx=np.hypot(abs(x)-118,np.abs(zz)-118); d=smax(d,-np.maximum(sx-7.2,yy+8.5),.8); sc=np.maximum(sx-5.6,np.abs(yy+9)-3.5)-.6; d=np.minimum(d,sc); d=smax(d,-np.maximum(np.minimum(np.maximum(np.abs(abs(x)-118)-.9,sx-5),np.maximum(np.abs(np.abs(zz)-118)-.9,sx-5)),yy+10.6),.2)
        f[i]=d
    return f,(-152,-120,-152)
if __name__=='__main__':
    h=float(sys.argv[2]); fld,o=globals()[sys.argv[1]](h); v,f,n,c=polygonise(fld,o,h); np.savez(f'{sys.argv[1]}_{h}.npz',v=v,f=f,n=n,c=c)
