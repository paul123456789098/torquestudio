# plain shapes for the living camera: the photograph is thrown on them from the place it was taken
import sys,os,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
import mapbox_earcut as ec
V=[];I=[]
def put(P,T): n=sum(len(v) for v in V);V.append(np.asarray(P,np.float32));I.append(np.asarray(T,np.uint32)+n)
def flat(poly,y,Mw,flip=False):
    R=rings(poly,.03);pts=np.concatenate(R);ends=np.cumsum([len(r) for r in R]).astype(np.uint32);t=ec.triangulate_float64(pts,ends).reshape(-1,3);P=np.c_[pts[:,0],np.full(len(pts),y),pts[:,1]];put(P@Mw[:3,:3].T+Mw[:3,3],t)
def wall(poly,y0,y1,Mw):
    for r in rings(poly,.03):
        n=len(r);P=np.concatenate([np.c_[r[:,0],np.full(n,y0),r[:,1]],np.c_[r[:,0],np.full(n,y1),r[:,1]]]);i=np.arange(n);j=(i+1)%n;put(P@Mw[:3,:3].T+Mw[:3,3],np.concatenate([np.stack([i,j,j+n],1),np.stack([i,j+n,i+n],1)]))
GZ=.030
def letters(items):
    for k,x,y,ry in items:
        g=soft(glyph(k),.016);inn=g.buffer(-WALL,join_style='round',quad_segs=4);Mw=np.array(Matrix.Translation((x,y,GZ-.004+(.011 if k=='O' else 0)))@Matrix.Rotation(ry,4,'Z'));wall(g,-DEP/2,DEP/2,Mw);wall(inn,-DEP/2,-DEP/2+TRAY,Mw);flat(g.difference(inn),-DEP/2,Mw);flat(inn.buffer(.004),-DEP/2+TRAY-.03,Mw);flat(g,DEP/2,Mw)
def ball(at,R,rot,neck=True):
    a,b=np.meshgrid(np.linspace(0,2*math.pi,73),np.linspace(0,math.pi,37));P=np.stack([np.cos(a)*np.sin(b),np.sin(a)*np.sin(b),np.cos(b)],2).reshape(-1,3)*R*1.004+np.array(at);k=(np.arange(36)[:,None]*73+np.arange(72)[None]).ravel();put(P,np.concatenate([np.stack([k,k+1,k+74],1),np.stack([k,k+74,k+73],1)]))
    if neck:
        A=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X');C=Matrix(((1,0,0),(0,0,-1),(0,1,0)));Mw=np.array(Matrix.Translation(at)@(C@A@C.transposed()).to_4x4()@Matrix.Scale(R,4));pr=[(.30,.90),(.262,.93),(.262,1.00),(.285,1.01),(.285,1.17),(.27,1.194),(0,1.194)];z=np.load(TEX+'neck.npz')['P'];r=np.hypot(z[:,0],z[:,2]);pr=[(float(np.percentile(r[(z[:,1]>h-.02)&(z[:,1]<h+.02)],97)) if ((z[:,1]>h-.02)&(z[:,1]<h+.02)).any() else .26,h) for h in np.linspace(.90,1.19,9)]+[(0.,1.194)]
        m=40;t=np.arange(m)/m*2*np.pi;P=np.concatenate([np.stack([q*np.cos(t),q*np.sin(t),np.full(m,h)],1) for q,h in pr]);T=[]
        for i in range(len(pr)-1):
            for j in range(m): A0=i*m+j;B0=i*m+(j+1)%m;T+=[[A0,B0,B0+m],[A0,B0+m,A0+m]]
        put(P@Mw[:3,:3].T+Mw[:3,3],T)
def tube_(pts,r,m=8):
    P,Tn,U,W_,S=path(pts,.05);t=np.arange(m)/m*2*np.pi;Q=(P[:,None]+U[:,None]*np.cos(t)[None,:,None]*r+W_[:,None]*np.sin(t)[None,:,None]*r).reshape(-1,3);k=(np.arange(len(P)-1)[:,None]*m+np.arange(m)[None]).ravel();n=(np.arange(len(P)-1)[:,None]*m+(np.arange(m)[None]+1)%m).ravel();put(Q,np.concatenate([np.stack([k,n,n+m],1),np.stack([k,n+m,k+m],1)]))
def fuse(p,name):
    """the rope goes last: the page drops its burnt rings"""
    import json
    n0=sum(len(v) for v in V);tube_(p[::6].tolist(),.05);n1=sum(len(v) for v in V);json.dump([n0,(n1-n0)//8],open(HERE+f'out/{name}.json','w'));print(name,n0,(n1-n0)//8)
def save(name):
    P=np.concatenate(V);T=np.concatenate(I);print(name,len(P),'points',len(T),'triangles');lo=P.min(0);hi=P.max(0);q=np.round((P-lo)/(hi-lo)*65535).astype(np.uint16);open(name,'wb').write(np.array([len(P),len(T)],np.uint32).tobytes()+np.concatenate([lo,hi]).astype(np.float32).tobytes()+q.tobytes()+(b'\0\0' if len(P)*6%4 else b'')+T.astype(np.uint32).tobytes())
def hall(rows,PIT,AIS,TURN):
    import re
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hall.py')).read();a=src.index('def side(');b=src.index('_c={}');exec(src[a:b],globals());s=side(0,0,0,0).buffer(.022);w=1.16
    for i in range(-1,rows):
        y=1.2+i*PIT
        for sx in(-1,1):
            Mw=np.array(Matrix.Translation((sx*AIS,y,0))@Matrix.Rotation(-sx*(math.pi/2-TURN),4,'Z')@Matrix.Rotation(math.pi/2,4,'Z'));wall(s,-w/2-.02,w/2+.02,Mw);flat(s,-w/2-.02,Mw);flat(s,w/2+.02,Mw)
        if i<rows-1:
            ya=1.2+(i+.5)*PIT;t=np.linspace(math.radians(8),math.radians(172),24);tube_([(2.73*math.cos(q),ya-.04,1.35+2.73*math.sin(q)*.98) for q in t],.085,6)
if __name__=='__main__':
    import json
    if len(sys.argv)>1 and sys.argv[1]=='phero':
        SL=1.14;ZT=1.33
        for k,x,y,z,ry,sc in(('B',-1.12,.30,ZT,.02,SL),('O',-.17,.32,ZT+.012,-.02,SL),('M',.05,.10,GZ-.004,-.05,1.14)):
            g=soft(glyph(k),.016);inn=g.buffer(-WALL,join_style='round',quad_segs=4);Mw=np.array(Matrix.Translation((x,y,z))@Matrix.Rotation(ry,4,'Z')@Matrix.Scale(sc,4));wall(g,-DEP/2,DEP/2,Mw);wall(inn,-DEP/2,-DEP/2+TRAY,Mw);flat(g.difference(inn),-DEP/2,Mw);flat(inn.buffer(.004),-DEP/2+TRAY-.03,Mw);flat(g,DEP/2,Mw)
        ball((-.62,-.30,.615+GZ-.006),.615,(.06,-.10,-.10));j=json.load(open(HERE+'out/phj.json'));p=np.array(j['path']['p'])
        for pts_,r_ in(([(-.86,.44,.0),(-.86,.44,2.44)],.030),([(.66,.44,.0),(.66,.44,2.44)],.030),([(-1.24,.38,1.265),(1.12,.38,1.265)],.034),([(-.86,.44,2.42),(.66,.44,2.42)],.024),([(-.86,.44,.10),(.66,.44,1.22)],.018),([(.66,.44,.10),(-.86,.44,1.22)],.018)): tube_(pts_,r_,6)
        fuse(p,'phmsh');save(HERE+'web/dist/p_hero.msh');sys.exit()
    if len(sys.argv)>1 and sys.argv[1]=='hall': hall(13,1.62,2.02,.42);save(HERE+'web/dist/hall.msh');sys.exit()
    letters((('B',-2.14,0,.05),('O',-1.31,.05,-.03),('M',1.24,.17,-.055)));ball((.58,-.34,.735+GZ-.006),.735,(.06,-.16,-.22));j=json.load(open(HERE+'out/hj.json'));p=np.array(j['path']['p']);fuse(p,'hmsh');save(HERE+'web/dist/hero.msh')
