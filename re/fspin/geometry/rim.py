from sdfkit import *
import sys
def rim_field(h):
    X,Y,Z=grid((54,-247,-247),(192,247,247),h)
    yy,zz=np.meshgrid(Y,Z,indexing='ij'); r=np.hypot(yy,zz); a=np.arctan2(yy,zz)
    S=2*np.pi/5; a1=a-S*np.round(a/S); y1=np.abs(r*np.sin(a1)); z1=r*np.cos(a1)
    a2=a-S*(np.round(a/S-.5)+.5); y2=r*np.sin(a2); z2=r*np.cos(a2)
    S20=2*np.pi/20; a3=a-S20*(np.round(a/S20-.5)+.5); hb=np.hypot(r*np.sin(a3),r*np.cos(a3)-216.5)
    s=np.clip((z1-58)/148,0,1.08); c=14.5+20.0*s**1.1; w=10.4-2.6*s; xf=106+64*s**1.8; T=42-18*s
    slope=np.hypot(1,64*1.8*np.clip(s,1e-3,1)**.8/148)
    dl=np.abs(y1-c)-w
    out=np.empty((len(X),len(Y),len(Z)),F)
    hub=[(62,33),(62,82),(86,86),(104,84),(114,77),(117,69),(116,61),(110,56),(94,41),(82,33)]
    ring=[(157,202.5),(170.5,202.5),(173,205),(173,227.5),(157,230)]
    lip=[(157,229.5,3.4),(178,231,3.2),(185,235.5,2.9),(187.2,243,2.9)]
    bar=[(157,229.5,3.2),(146,229,3.2),(136,222,3.2),(118,213,3.2),(40,208,3.2)]
    for i,x in enumerate(X):
        xx=np.full(r.shape,x,F)
        dx=np.abs(x-(xf-T*.5))/slope-T*.5/slope
        d=rbox2(dl,dx,3.6)
        # weight-saving recess on both flanks of every bar
        side=rbox2(np.abs(np.abs(y1-c)-w-1.2)-3.4,np.abs(x-(xf-T*.52))/slope-(T*.5-6.2)/slope,2.2)
        side=np.maximum(side,np.abs(z1-138)-54); d=smax(d,-side,1.6)
        # painted channel along the crest
        g=rbox2(np.abs(y1-c)-2.7,(xf-3.4)-x,1.0); g=np.maximum(g,np.abs(z1-146)-46); d=smax(d,-g,.9)
        d=np.maximum(d,66-z1); d=np.maximum(d,z1-214)
        dh=closed2(xx,r,hub)-1.2
        d=smin(d,dh,13)
        ph=np.hypot(y2,z2-83)                                   # drive-peg windows between the spoke pairs
        boss=np.maximum(ph-12.5,x-101)-1.2; d=smin(d,np.maximum(boss,62-x),7)
        d=smax(d,-(ph-8.6),1.4); d=smax(d,-np.maximum(ph-10.6,98.8-x),.8)
        S30=2*np.pi/30; a5=a-S30*np.round(a/S30); dm=np.hypot(r*np.sin(a5),r*np.cos(a5)-69)-1.9; d=smax(d,-np.maximum(dm,115.4-x),.4)
        seat=np.maximum(r-57.5,110-x); d=smax(d,-seat,1.0)
        dr=closed2(xx,r,ring)-1.0
        d=smin(d,dr,10)
        ou=np.minimum(poly2t(xx,r,lip),poly2t(xx,r,bar)); d=smin(d,ou,2.6)
        d=smax(d,-np.maximum(hb-6.4,169.2-x),.7)
        d=np.maximum(d,33-r)          # bore
        d=np.maximum(d,r-246.2)
        out[i]=d
    return out,(54,-247,-247)
if __name__=='__main__':
    h=float(sys.argv[1]); fld,o=rim_field(h); v,f,n,c=polygonise(fld,o,h); np.savez(f'rim_{h}.npz',v=v,f=f,n=n,c=c)
