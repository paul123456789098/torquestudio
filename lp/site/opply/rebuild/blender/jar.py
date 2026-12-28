# glass jar with wraparound label, twist-off lid, cocoa hazelnut spread. Units 1 = 10 cm
from oplib import *
R=.41; LBL_R=R+.0012; LBL_Z0=.105; LBL_Z1=.675; LBL_ANG=2*math.pi*.985
OUT=[(0,.034),(.27,.022,.05),(.335,.0,.012),(.36,.0,.02),(R,.045,.045),(R,.70,.045),(.374,.775,.03),(.374,.792,.006),(.385,.797,.006),(.385,.812,.006),(.366,.818,.006),(.366,.915,.008),(.352,.925,.007),(.34,.918,.006),(.34,.80,.03),(R-.024,.70,.05),(R-.024,.085,.05),(.33,.052,.03),(0,.066)]
def glass(seg=256):
    p=fillet(OUT,8); p[0]=(0,p[0][1]); p[-1]=(0,p[-1][1])
    o=lathe('glass',p,seg)
    # faint mould seam + optical waviness of real glass
    return o
def lugs():
    """four short helical lugs on the neck"""
    v=[];f=[]; sec=[(0,-.010),(.007,-.007),(.011,0),(.007,.007),(0,.010)]; N=40
    for k in range(4):
        base=len(v)
        for i in range(N+1):
            t=i/N; a=k*math.pi/2+t*1.15; z=.868+.030*(t-.5); s=math.sin(min(1,min(t,1-t)*8)*math.pi/2)
            for (dr,dz) in sec: r=.3655+dr*s; v.append((math.sin(a)*r,-math.cos(a)*r,z+dz*(.35+.65*s)))
        m=len(sec)
        for i in range(N):
            for j in range(m-1): q=base+i*m+j; f.append((q,q+m,q+m+1,q+1))
    return mesh_obj('lugs',v,f)
def spread(z=.80,swirl=True,seg=256,bottom=.0665):
    """contents: overlaps the inner glass wall slightly so no air gap shows"""
    ri=R-.0232
    prof=fillet([(0,bottom),(.33,.0525,.03),(ri,.086,.05),(ri,min(z,.70),.02)]+([(.3405,.80,.03),(.3405,z)] if z>.80 else ([(ri-(z-.70)*.46,z)] if z>.70 else [])),8)
    rt=prof[-1][0]; zt=prof[-1][1]; prof[0]=(0,bottom)
    side=lathe('spread_side',prof,seg)
    # top surface with a knife swirl
    nr,na=90,seg; v=[];f=[]
    for i in range(nr+1):
        rr=rt*i/nr
        for j in range(na):
            a=2*math.pi*j/na; x=math.sin(a)*rr; y=-math.cos(a)*rr; h=0
            if swirl:
                u=rr/rt; th=a-5.2*u**.8; edge=min(1,(1-u)*9); h=(.030*math.sin(2*th+1.1)*(1-.35*u)+.012*math.sin(5*th+u*6))*edge*min(1,u*3)+.045*math.exp(-(u/.13)**2)+.012*noise.noise(Vector((x*9,y*9,0)))*edge; h+=.018*(1-edge)
            v.append((x,y,zt+h))
    for i in range(nr):
        for j in range(na):
            j2=(j+1)%na; a,b,c,d=i*na+j,i*na+j2,(i+1)*na+j2,(i+1)*na+j
            f.append((a,b,c,d) if i>0 else (a,c,d))
    top=mesh_obj('spread_top',v,f)
    return side,top
def label(seg=256,rows=12,z0=LBL_Z0,z1=LBL_Z1,r=LBL_R,th=.0010):
    """wraparound label, front centre at angle 0 (faces -Y). u 0..1 over LBL_ANG, seam at the back"""
    a0=-.254*LBL_ANG; v=[];f=[];uv=[]
    for i in range(rows+1):
        for j in range(seg+1):
            a=a0+LBL_ANG*j/seg; v.append((math.sin(a)*(r+th),-math.cos(a)*(r+th),z0+(z1-z0)*i/rows))
    w=seg+1
    for i in range(rows):
        for j in range(seg):
            f.append((i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j)); uv+=[(j/seg,i/rows),((j+1)/seg,i/rows),((j+1)/seg,(i+1)/rows),(j/seg,(i+1)/rows)]
    n0=len(v)
    # paper edge thickness all around
    ring=[(0,j) for j in range(w)]+[(i,seg) for i in range(1,rows+1)]+[(rows,j) for j in range(seg-1,-1,-1)]+[(i,0) for i in range(rows-1,0,-1)]
    for (i,j) in ring:
        a=a0+LBL_ANG*j/seg; v.append((math.sin(a)*(r-.0006),-math.cos(a)*(r-.0006),z0+(z1-z0)*i/rows))
    m=len(ring)
    for k in range(m):
        k2=(k+1)%m; (i,j),(i2,j2)=ring[k],ring[k2]; f.append((i*w+j,n0+k,n0+k2,i2*w+j2)); uv+=[(j/seg,i/rows),(j/seg,i/rows),(j2/seg,i2/rows),(j2/seg,i2/rows)]
    return mesh_obj('label',v,f,uv)
def lid(seg=288):
    Z=.142
    p=fillet([(.366,.002,.0),(.372,-.006,.004),(.387,-.007,.006),(.3935,.004,.007),(.389,.016,.006),(.3865,.03,.01),(.3865,Z-.030,.0),(.3865,Z-.0045,.017),(.366,Z,.006),(.357,Z,.005),(.350,Z-.0085,.006),(.335,Z-.0085,.02),(.20,Z-.0065,.02),(.165,Z-.0015,.012),(.148,Z-.0015,.010),(.13,Z-.0055,.02),(0,Z-.0045)],7)
    p[-1]=(0,p[-1][1]); o=lathe('lid',p,seg)
    # inside of the skirt
    q=fillet([(.366,.002),(.3745,.012,.006),(.3745,Z-.012,.01),(0,Z-.012)],5); i=lathe('lid_in',q,seg,flip=True)
    return o,i
