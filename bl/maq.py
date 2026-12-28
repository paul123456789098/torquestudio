# six models on the bench. Local space: origin at the middle of the base, y up, front looks to +z. Metres of the model itself
from props import *
from shapely.geometry import Polygon, box as sbox, Point
from shapely.ops import unary_union
from shapely.affinity import rotate as ro_, translate as tr_
R=np.random.default_rng
def B(s,x0,x1,y0,y1,z0,z1,m,ch=0.0): s.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),m,ch=ch)
def plate(s,g,y0,y1,m,top=None,side=None): s.poly(g,lambda a,b,t:(a,y0+(y1-y0)*t,-b),top or m,side or m,'-')
def wire(s,x,y,z,h,r=1,n=13,m='brass',seed=0,crown=.42):
    """tree twisted from wire, the way model makers do it"""
    g=R(seed*31+int(abs(x*1e3))+int(abs(z*7e3))); th=h*g.uniform(.34,.44); w=.0008*r*(h/.12)**.5
    for i in range(n):
        a=i*2.399+g.uniform(-.3,.3); k=math.sqrt((i+.5)/n); tw=[]; 
        for j in range(4): q=j/3; tw.append((x+.0022*(1-q*.4)*math.cos(a+q*5)*(h/.12),y+th*q,z+.0022*(1-q*.4)*math.sin(a+q*5)*(h/.12)))
        R0=h*crown*k; top=h*(1-.30*k*k)*g.uniform(.92,1.04); ex=(x+R0*math.cos(a),y+top,z+R0*math.sin(a)); md=(x+R0*.45*math.cos(a),y+th+(top-th)*.42,z+R0*.45*math.sin(a)); s.path(tw+[md,ex],w,m,4)
        for q in range(3): b=a+g.uniform(-1.2,1.2); l=h*.17; f=.45+.25*q; p=tuple(np.array(md)*(1-f)+np.array(ex)*f); s.path([p,(p[0]+l*math.cos(b),p[1]+l*g.uniform(.2,.9),p[2]+l*math.sin(b))],w*.72,m,3)
def leafs(s,x0,x1,y0,y1,z,n,states,m,t=.0035,sl=9,g=None):
    """folding louvred shutters filling an opening on the plane z; states: 0 shut, 1 folded out, 2 tilted a little"""
    w=(x1-x0)/n
    for i in range(n):
        st=states[i%len(states)]; a=x0+w*i; h=y1-y0
        if st==1: A=np.array([[.18,0,.98],[0,1,0],[-.98,0,.18]]); c=np.array([a+(w*.12 if i%2 else w*.88),(y0+y1)/2,z+w*.42])
        elif st==2: q=.30*(1 if i%2 else -1); A=np.array([[math.cos(q),0,math.sin(q)],[0,1,0],[-math.sin(q),0,math.cos(q)]]); c=np.array([a+w/2,(y0+y1)/2,z+w*.14])
        else: A=np.eye(3); c=np.array([a+w/2,(y0+y1)/2,z])
        hw=w/2-.0009; f=.0034
        for (dx,dy,hx,hy) in ((-hw+f/2,0,f/2,h/2-.001),(hw-f/2,0,f/2,h/2-.001),(0,h/2-.001-f/2,hw-f,f/2),(0,-h/2+.001+f/2,hw-f,f/2)): s.box(c+np.array([dx,dy,0])@A,(hx,hy,t/2),m,A,ch=0)
        ih=h-2*f-.004
        for k in range(sl):
            yy=-ih/2+ih*(k+.5)/sl; T=np.array([[1,0,0],[0,math.cos(.75),math.sin(.75)],[0,-math.sin(.75),math.cos(.75)]]); s.box(c+np.array([0,yy,0])@A,(hw-f,ih/sl*.46,.0005),m,T@A,ch=0)
def rails(s,p0,p1,y,h,m='steel',n=None,r=.0005,top=.0009):
    p0=np.array([p0[0],y,p0[1]]); p1=np.array([p1[0],y,p1[1]]); L=np.linalg.norm(p1-p0); n=n or max(2,int(L/.0045)); U=np.array([0,h,0]); s.tube(p0+U,p1+U,top,m,5,cap=False)
    for i in range(n+1): c=p0+(p1-p0)*i/n; s.tube(c,c+U,r,m,4,cap=False)
def turntable(s,r): s.tube((0,-.030,0),(0,-.018,0),r*.72,'steel',72); s.tube((0,-.018,0),(0,-.0015,0),r*.18,'steel',36)
def pujades():
    s=Soup(); g=R(3); W,D,fh=.40,.50,.118; nf=6; h0=.135; x0,x1=-W/2,W/2; zf=D/2
    B(s,-.36,.36,0,.022,-.34,.40,'oakX',.002); B(s,-.355,.355,.022,.027,zf+.012,.395,'plaster',.001)
    # party walls of the neighbours, left rough and stepped at the top
    for sg in (-1,1):
        a=x1 if sg>0 else -x1-.115; top=[.74,.62]; 
        B(s,a,a+.115,.022,.60 if sg>0 else .53,-D/2,zf-.006,'plaster',.0015); B(s,(a+.05) if sg>0 else a,(a+.115) if sg>0 else a+.065,.60 if sg>0 else .53,.66 if sg>0 else .585,-D/2,zf-.10,'plaster',.0015)
        for k in range(4): B(s,a+.012,a+.103,.05+.13*k,.058+.13*k,zf-.006,zf-.0045,'plaster') 
    yt=.022+h0+fh*nf
    for sg in (-1,1): B(s,sg*x1-.007,sg*x1+.007,.022,yt+.045,-D/2,zf,'plaster',.001)
    lv=[.022]+[.022+h0+fh*k for k in range(nf+1)]
    for k,y in enumerate(lv[1:]): B(s,x0+.007,x1-.007,y-.0105,y,-D/2+.001,zf-.0005,'plaster',.0012)
    for k in range(nf+1):
        y0,y1=lv[k],lv[k+1]-.0105
        for q in (-1,1): xx=q*(W/2-.007)/3; B(s,xx-.0055,xx+.0055,y0,y1,zf-.045,zf-.031,'plaster',.0008); B(s,xx-.0055,xx+.0055,y0,y1,-D/2+.03,-D/2+.042,'plaster',.0008); B(s,xx-.005,xx+.005,y0,y1,-.02,.0,'plaster',.0008)
        B(s,x0+.007,x1-.007,y0,y1,zf-.0660,zf-.0650,'glass'); B(s,x0+.007,x1-.007,y0,y1,-D/2+.052,-D/2+.053,'glass')
        for q in range(13): xx=x0+.007+(W-.014)*q/12; B(s,xx-.0011,xx+.0011,y0,y1,zf-.0655,zf-.0628,'oakX')
        B(s,x0+.02,x1-.02,y0,y1,-.03,.03,'plaster') if k else None
        bw=(W-.014)/3
        if k:
            for b in range(3):
                a=x0+.007+bw*b; st=[[0,0,0,0],[1,1,0,0],[0,2,2,0],[1,0,0,1],[0,0,1,1],[2,0,0,2],[1,1,1,1]][g.integers(7)]
                leafs(s,a+.004,a+bw-.004,y0+.001,y1-.001,zf-.012,4,st,'oakY'); rails(s,(a+.004,zf-.004),(a+bw-.004,zf-.004),y0,.030,'steel')
                st=[[0,0,0],[1,0,1],[0,1,1]][g.integers(3)]; leafs(s,a+.004,a+bw-.004,y0+.001,y1-.001,-D/2+.010,3,st,'oakY',sl=7)
    # street door, passage, bikes room grille
    y0,y1=lv[0],lv[1]-.0105
    for b in (0,2):
        a=x0+.007+bw*b; 
        for q in range(22): xx=a+.006+(bw-.012)*q/21; B(s,xx-.0010,xx+.0010,y0,y1,zf-.012,zf-.007,'oakY')
    B(s,-.03,.012,y0,y1-.018,zf-.034,zf-.031,'oakY',.0006); s.tube((.006,y0+.03,zf-.030),(.006,y0+.055,zf-.030),.0012,'brass',8)
    # roof: parapet, pergola, stair head, tank, planters
    y=lv[-1]; B(s,x0+.007,x1-.007,y,y+.030,zf-.012,zf-.004,'plaster',.001); B(s,x0+.007,x1-.007,y,y+.030,-D/2+.004,-D/2+.012,'plaster',.001); B(s,-.055,.055,y,y+.078,-.06,.06,'plaster',.0015); B(s,.055,.0555,y+.004,y+.062,-.03,.02,'oakY'); 
    for i in range(3):
        for j in range(2): xx,zz=-.15+.15*i,.10+.11*j; B(s,xx-.0025,xx+.0025,y,y+.066,zz-.0025,zz+.0025,'oakY')
    for j in range(2): B(s,-.165,.165,y+.066,y+.073,.0985+.11*j-.002,.0985+.11*j+.004,'oakX')
    for i in range(23): xx=-.162+.324*i/22; B(s,xx-.0012,xx+.0012,y+.073,y+.080,.088,.222,'oakZ')
    s.tube((-.13,y,-.15),(-.13,y+.045,-.15),.030,'zinc',28); s.tube((.11,y,-.16),(.11,y+.028,-.16),.019,'zinc',24)
    B(s,.06,.17,y,y+.016,.195,.225,'rust',.001); wire(s,.085,y+.016,.21,.055,seed=1,n=9); wire(s,.145,y+.016,.21,.045,seed=2,n=9)
    wire(s,-.26,.027,.335,.155,seed=5); wire(s,.25,.027,.34,.175,seed=6); B(s,.02,.09,.027,.0305,.345,.352,'oakX'); B(s,.026,.030,.027,.030,.345,.352,'steel'); turntable(s,.45); return s,.47
def marti():
    s=Soup(); g=R(5); L,D,fh=1.16,.170,.0505; nb=18; bw=L/nb; h0=.070; x0=-L/2; zf=D/2; dk=.040; nf=5
    B(s,-.66,.66,0,.022,-.235,.235,'oakX',.002); B(s,-.655,.655,.022,.0255,-.23,.23,'plaster',.001); Y=.0255
    yt=Y+h0+fh*nf
    for k in range(nf+1):
        y=Y+h0+fh*k; B(s,x0,-x0,y-.0055,y,-zf,zf+(dk if k<nf else dk),'white',.0008)
        if k<nf: 
            rails(s,(x0,zf+dk-.002),(-x0,zf+dk-.002),y,.021,'steel',n=230,r=.0004)
    for i in range(nb+1):
        x=x0+bw*i; B(s,x-.0032,x+.0032,Y,yt-.0055,zf+dk-.007,zf+dk-.001,'white',.0006); B(s,x-.0026,x+.0026,Y,yt-.0055,-zf,zf-.001,'white'); B(s,x-.0034,x+.0034,Y,yt-.0055,-zf-.003,-zf+.004,'white',.0006)
    B(s,x0,-x0,Y,yt-.005,zf-.0125,zf-.0120,'glass'); B(s,x0,-x0,Y+h0,yt-.005,-zf+.012,-zf+.0125,'glass')
    LC=['linen','linen','white','ochre','linen','clay']
    for k in range(nf):
        y0=Y+h0+fh*k; y1=y0+fh-.0055
        for i in range(nb):
            a=x0+bw*i+.003; b=a+bw-.006; r=g.random(); B(s,a,a+(b-a)*.30,y0,y1,zf-.0085,zf-.0065,'white'); B(s,a+(b-a)*.36,a+(b-a)*.58,y0,y1-.004,zf-.0105,zf-.009,'oakY'); 
            for q in (.32,.62,.80,.98): xx=a+(b-a)*q; B(s,xx-.0006,xx+.0006,y0,y1,zf-.012,zf-.0095,'oakY')
            if r<.55: d=g.uniform(.25,.95); B(s,a+(b-a)*.62,b,y1-(y1-y0)*d,y1,zf+.001,zf+.0018,LC[g.integers(6)])
            if g.random()<.8: d=g.uniform(.15,1.0); B(s,a,b,y1-(y1-y0)*d,y1,-zf-.0008,-zf+.0002,LC[g.integers(6)])
            if g.random()<.35: xx=a+(b-a)*g.uniform(.1,.6); B(s,xx,xx+.008,y0,y0+.006,zf+.004,zf+.010,'rust'); 
            if g.random()<.3: xx=a+(b-a)*g.uniform(.4,.7); B(s,xx,xx+.011,y0,y0+.007,zf+.003,zf+.007,'oakX')
    # stairs at both thirds, open to the deck
    for sx in (-1,1):
        xs=sx*L*.245; B(s,xs-.030,xs-.0275,Y,yt+.028,zf+dk+.001,zf+dk+.050,'white',.0006); B(s,xs+.0275,xs+.030,Y,yt+.028,zf+dk+.001,zf+dk+.050,'white',.0006); B(s,xs-.030,xs+.030,yt+.022,yt+.028,zf+dk+.001,zf+dk+.050,'white',.0006)
        for k in range(nf+1):
            y0=Y+(h0+fh*(k-1) if k else 0); H=fh if k else h0; n=9
            for q in range(n): t0=q/n; xx=xs-.0265+.053*(t0 if k%2 else 1-t0); B(s,xx-.0036,xx+.0036,y0+H*(q+.6)/n-.0014,y0+H*(q+.6)/n,zf+dk+.006,zf+dk+.026,'white')
            B(s,xs-.0275,xs+.0275,y0+H-.003,y0+H,zf+dk+.028,zf+dk+.048,'white')
    for i in range(nb):
        a=x0+bw*i+.003; b=a+bw-.006
        if i%3!=1: B(s,a,b,Y+h0-.020,Y+h0-.006,zf-.011,zf-.009,'oakX'); q=.018; s.flat([[(a,Y+h0-.012,zf+.001),(b,Y+h0-.012,zf+.001),(b,Y+h0-.020,zf+.026)],[(a,Y+h0-.012,zf+.001),(b,Y+h0-.020,zf+.026),(a,Y+h0-.020,zf+.026)]],LC[g.integers(6)])
    for i in range(14): xx=x0+.05+i*.079; B(s,xx,xx+.055,yt+.006,yt+.0075,-.055,.020,'glass'); B(s,xx+.004,xx+.0055,yt,yt+.006,-.05,.015,'zinc'); B(s,xx+.0495,xx+.051,yt,yt+.006,-.05,.015,'zinc')
    B(s,x0,-x0,yt,yt+.012,-zf,-zf+.004,'white'); B(s,x0,-x0,yt,yt+.012,zf+dk-.004,zf+dk,'white')
    for i in range(9): wire(s,-.56+.14*i+g.uniform(-.02,.02),Y,zf+dk+.075+g.uniform(-.012,.02),g.uniform(.085,.125),seed=i,n=11)
    for i in range(6): B(s,-.5+.2*i,-.47+.2*i,Y,Y+.004,zf+dk+.10,zf+dk+.108,'oakX')
    turntable(s,.62); return s,.70
def tramuntana():
    s=Soup(); g=R(7); n=14; W=.0905; D=.150; H=.088; xs=lambda i:-n*W/2+W*i; top=lambda i:.115-.0068*i
    # hill of laminated sheets
    for k in range(9):
        y=.012*k; e=-.70+0*k; xr=.70 if k==0 else (.66-.145*(k-1)); zb=.30 if k==0 else .285-.012*k; pts=[(-.70,-.29),(xr,-.29)]+[(xr+.03*math.sin(q*3.1+k)+.018*math.sin(q*7+k*2),-.29+.58*q) for q in np.linspace(.1,.9,9)]+[(xr-.02,zb),(-.70,zb)]
        plate(s,Polygon(pts).buffer(0),y,y+.012,'oakX')
    base=lambda i:.012*max(1,min(9,round((.66-(xs(i)+W/2))/.145)+1))
    for i in range(n+1):
        y=min(base(max(i-1,0)),base(min(i,n-1))); t=max(base(max(i-1,0)),base(min(i,n-1)))+H; B(s,xs(i)-.0042,xs(i)+.0042,y-.004,t+.016,-D/2-.004,D/2+.004,'brick',.0006); B(s,xs(i)-.0050,xs(i)+.0050,t+.016,t+.0185,-D/2-.005,D/2+.005,'lime')
        B(s,xs(i)-.0022,xs(i)+.0022,y-.004,y+.030,D/2+.004,D/2+.088,'brick'); B(s,xs(i)-.0022,xs(i)+.0022,y-.004,y+.036,-D/2-.080,-D/2-.004,'brick')
    for i in range(n):
        y=base(i); a,b=xs(i)+.0042,xs(i+1)-.0042; m=(a+b)/2
        for q in (1,2): B(s,a,b,y+H*q/2-.004,y+H*q/2,-D/2+.004,D/2-.004,'plaster')
        # vault
        r=(b-a)/2; rise=.026; pts=[];k=16
        for q in range(k+1): t=math.pi*q/k; pts.append((m-r*math.cos(t),y+H+rise*math.sin(t)))
        for z0,z1 in ((-D/2-.010,D/2+.012),):
            for q in range(k):
                (xa,ya),(xb,yb)=pts[q],pts[q+1]; nn=[nz((xa-m,(ya-y-H)*1.6+1e-3,0)),nz((xb-m,(yb-y-H)*1.6+1e-3,0))]; o=.0032
                P=[(xa+nn[0][0]*o,ya+nn[0][1]*o,z0),(xb+nn[1][0]*o,yb+nn[1][1]*o,z0),(xb+nn[1][0]*o,yb+nn[1][1]*o,z1),(xa+nn[0][0]*o,ya+nn[0][1]*o,z1)]; s.add(P,[nn[0],nn[1],nn[1],nn[0]],[(0,2,1),(0,3,2)],'lime')
                P=[(xa,ya,z0),(xb,yb,z0),(xb,yb,z1),(xa,ya,z1)]; s.add(P,[-np.array(nn[0]),-np.array(nn[1]),-np.array(nn[1]),-np.array(nn[0])],[(0,1,2),(0,2,3)],'brick')
                for zz,sg in ((z0,-1),(z1,1)): q4=[(xa,ya,zz),(xb,yb,zz),(xb+nn[1][0]*o,yb+nn[1][1]*o,zz),(xa+nn[0][0]*o,ya+nn[0][1]*o,zz)]; s.quad(*(q4 if sg>0 else q4[::-1]),'brick')
        for zz,sg in ((D/2-.016,1),(-D/2+.016,-1)):
            B(s,a,b,y,y+H*2/2+.003,zz-.0006,zz+.0006,'glass'); fan=[(m,y+H,zz)]+[(p[0],p[1]-.001,zz) for p in pts]; T=[[fan[0],fan[q+1],fan[q]] if sg>0 else [fan[0],fan[q],fan[q+1]] for q in range(1,k+1)]; s.flat(T,'glass')
            for q in np.linspace(0,1,5): xx=a+(b-a)*q; h=H+rise*math.sin(math.pi*q) if 0<q<1 else H; B(s,max(a,xx-.0012),min(b,xx+.0012),y,y+h,zz-.0022,zz+.0022,'oakY')
            for yy in (H*.5-.002,H-.002,H*.27): B(s,a,b,y+yy-.0012,y+yy+.0012,zz-.002,zz+.002,'oakX')
            z2=zz+sg*.0145; B(s,a,b,y+H*.5-.003,y+H*.5,min(zz,z2),max(zz,z2),'plaster'); rails(s,(a,z2),(b,z2),y+H*.5,.017,'steel',n=16)
            st=[[0,1],[1,1],[0,0],[2,0],[1,0]][g.integers(5)]
            if sg>0: leafs(s,a+.001,m,y+H*.5+.001,y+H-.001,zz+.007,2,st,'oakY',t=.0018,sl=7)
        B(s,m-.006,m+.004,y+H+.024,y+H+.050,-.012,.0,'brick',.0004)
        # gardens
        B(s,a,b,y-.0005,y+.0012,D/2+.006,D/2+.030,'lime'); 
        if i%2==0: wire(s,m+g.uniform(-.01,.01),y,D/2+.058,g.uniform(.05,.078),seed=i+20,n=9)
        if i%3==1: wire(s,m,y,-D/2-.05,g.uniform(.06,.09),seed=i+40,n=9)
        if i%4==2: B(s,m-.012,m+.012,y,y+.007,D/2+.040,D/2+.048,'oakX')
    turntable(s,.66); return s,.74
def olot():
    s=Soup(); g=R(9); W=.74; Q=.33; fh=.060; nf=4; Y=.027; H=Y+.012+fh*nf; o,i=W/2,Q/2; gd=.034; cx,cz=.10,.12      # corner bite: x>cx, z>cz of the outer square
    B(s,-.43,.43,0,.022,-.43,.43,'oakX',.002); plate(s,sbox(-.425,-.425,.425,.425),.022,Y,'plaster')
    ring=sbox(-o,-o,o,o).difference(sbox(-i,-i,i,i)); bite=Polygon([(o+.01,-o-.01),(o+.01,-cz+.03),(cx+.115,-cz+.03),(cx+.115,-cz-.055),(cx,-cz-.055),(cx,-o-.01)]); body=ring.difference(bite)       # plan is (x,-z)
    lv=[Y+.012+fh*k for k in range(nf+1)]; plate(s,sbox(-o-.006,-o-.006,o+.006,o+.006),Y,Y+.012,'cast' if 0 else 'plaster')
    t=.010; outer=body.difference(sbox(-o+t,-o+t,o-t,o-t)); inn=body.intersection(sbox(-i-t*.6,-i-t*.6,i+t*.6,i+t*.6))
    # outside walls with punched windows: built face by face
    def wall(ax,c,u0,u1,y0,y1,sg,wins,th,m):
        """ax 'x': wall along x at z=c; wins: list of (u0,u1,v0,v1)"""
        xf=(lambda a,b,t:(a,b,c-sg*th*(1-t))) if ax=='x' else (lambda a,b,t:(c-sg*th*(1-t),b,a)); p=sbox(u0,y0,u1,y1)
        for w in wins: p=p.difference(sbox(w[0],w[2],w[1],w[3]))
        s.poly(p,xf,m)
        for w in wins:
            d=c-sg*th*.62; ld=c-sg*(-.0012)
            if ax=='x': B(s,w[0],w[1],w[2],w[3],d-.0005,d+.0005,'glass'); [B(s,q-.0007,q+.0007,w[2],w[3],d-.0012,d+.0012,'larch') for q in (w[0]+.0007,(w[0]+w[1])/2,w[1]-.0007)]
            else: B(s,d-.0005,d+.0005,w[2],w[3],w[0],w[1],'glass'); [B(s,d-.0012,d+.0012,w[2],w[3],q-.0007,q+.0007,'larch') for q in (w[0]+.0007,(w[0]+w[1])/2,w[1]-.0007)]
            if g.random()<.75:
                ww=w[1]-w[0]; sd=1 if g.random()<.5 else -1; a=w[1]+.001 if sd>0 else w[0]-.001-ww; n=9
                for q in range(n):
                    yy=w[2]+(w[3]-w[2])*(q+.5)/n; 
                    if ax=='x': s.box(((a+a+ww)/2,yy,c+sg*.0022),(ww/2,(w[3]-w[2])/n*.42,.0007),'larch',ch=0)
                    else: s.box((c+sg*.0022,yy,(a+a+ww)/2),(.0007,(w[3]-w[2])/n*.42,ww/2),'larch',ch=0)
    def wins(u0,u1,seed):
        q=R(seed); out=[]
        for k in range(nf):
            u=u0+.030+q.uniform(0,.02)
            while u<u1-.05: w=[.018,.018,.026][q.integers(3)]; v0=lv[k]+(.004 if q.random()<.45 else .018); out.append((u,u+w,v0,lv[k]+.046)); u+=w+q.uniform(.044,.074)
        return out
    y0,y1=Y+.012,lv[-1]+.020
    wall('x',-o,-o,o,y0,y1,-1,wins(-o,o,1),t,'lime'); wall('z',-o,-o,o,y0,y1,-1,wins(-o,o,2),t,'lime'); wall('x',o,-o,cx,y0,y1,1,wins(-o,cx-.01,3),t,'lime'); wall('z',o,-o,cz-.03,y0,y1,1,wins(-o,cz-.04,4),t,'lime')
    # floors
    for k,y in enumerate(lv): plate(s,body.buffer(-.0005),y-.0050,y,'pineX' if 0 else 'larch' if k<nf else 'plaster','oakX' if k<nf else 'plaster','plaster')
    gal=sbox(-i,-i,i,i).difference(sbox(-i+gd,-i+gd,i-gd,i-gd)).difference(bite.buffer(.0)); 
    for k,y in enumerate(lv[1:-1]): plate(s,gal,y-.0042,y,'larch')
    plate(s,sbox(-i,-i,i,i).difference(sbox(-i+gd-.004,-i+gd-.004,i-gd+.004,i-gd+.004)).difference(bite),lv[-1]-.0035,lv[-1],'larch')
    # yard faces: larch screens, doors, glass
    for (ax,c,sg,u0,u1) in (('x',-i,1,-i,i),('z',-i,1,-i,i),('x',i,-1,-i,cx),('z',i,-1,-i,cz-.03)):
        for k in range(nf):
            y0,y1=lv[k],lv[k+1]-.005; n=int((u1-u0)/.0033)
            for q in range(n):
                u=u0+(u1-u0)*(q+.5)/n; cell=int((u-u0)/.041); f=((u-u0)/.041)%1
                if f>.58 and (cell+k)%2==0 or .30<f<.46: continue
                if ax=='x': B(s,u-.0011,u+.0011,y0,y1,min(c,c-sg*.0022),max(c,c-sg*.0022),'larch')
                else: B(s,min(c,c-sg*.0022),max(c,c-sg*.0022),y0,y1,u-.0011,u+.0011,'larch')
            if ax=='x': B(s,u0,u1,y0,y1,c-sg*.0062-.0004,c-sg*.0062+.0004,'glass')
            else: B(s,c-sg*.0062-.0004,c-sg*.0062+.0004,y0,y1,u0,u1,'glass')
        # posts and rails of the galleries
        e=c+sg*(gd-.002); a0,a1=u0+gd-.002,u1-(gd-.002 if u1>.16 else 0); n=max(3,round((a1-a0)/.044))
        for q in range(n+1):
            u=a0+(a1-a0)*q/n
            if ax=='x': B(s,u-.0014,u+.0014,Y+.012,lv[-1]-.003,e-.0014,e+.0014,'larch')
            else: B(s,e-.0014,e+.0014,Y+.012,lv[-1]-.003,u-.0014,u+.0014,'larch')
        for k in range(1,nf): rails(s,(a0,e) if ax=='x' else (e,a0),(a1,e) if ax=='x' else (e,a1),lv[k],.020,'larch',n=int((a1-a0)/.0046),r=.0005,top=.0011)
    # rooms seen in the cut: cross walls every two bays
    for x in (-.26,-.14,-.02): B(s,x-.0035,x+.0035,lv[0],lv[-1]-.005,i+.002,o-t,'pine'); 
    for z in (-.26,-.14,-.02): B(s,i+.002,o-t,lv[0],lv[-1]-.005,z-.0035,z+.0035,'pine')
    for k in range(nf): B(s,cx-.004,cx,lv[k],lv[k+1]-.005,i+.002,o-t,'pine'); B(s,i+.002,o-t,lv[k],lv[k+1]-.005,cz-.034,cz-.030,'pine')
    for k in range(nf): 
        for q in range(2): B(s,cx-.055-.10*q,cx-.030-.10*q,lv[k],lv[k]+.010,.235,.262,'linen'); B(s,cx-.075-.10*q,cx-.060-.10*q,lv[k],lv[k]+.030,i+.004,i+.010,'oakY')
    # the yard: gravel court, long table, the tree
    plate(s,sbox(-i+gd,-i+gd,i-gd,i-gd),Y+.012,Y+.0135,'lime'); B(s,-.075,.055,Y+.0265,Y+.029,-.030,-.012,'oakX',.0004)
    for x in (-.07,.05): B(s,x-.001,x+.001,Y+.013,Y+.027,-.028,-.014,'steel')
    for q in range(8): xx=-.068+.0165*q; [B(s,xx-.003,xx+.003,Y+.013,Y+.0215,zz-.003,zz+.003,'oakX') for zz in (-.038,-.004)]
    wire(s,.030,Y+.013,.055,.285,seed=3,n=26,crown=.44); wire(s,-.09,Y+.013,.075,.12,seed=4,n=11)
    for (x,z) in ((-.30,.0),(-.27,-.27),(.27,-.28),(.0,-.27),(-.27,.27)): B(s,x-.022,x+.022,lv[-1],lv[-1]+.012,z-.013,z+.013,'zinc',.0008); B(s,x-.020,x+.020,lv[-1]+.012,lv[-1]+.0128,z-.011,z+.011,'glass')
    for (x,z,h) in ((.36,.30,.12),(.30,.385,.15),(.395,.40,.10),(.20,.40,.11)): wire(s,x,Y,z,h,seed=int(h*900),n=12)
    turntable(s,.42); return s,.60
def mataro():
    s=Soup(); g=R(11); W=.250; nf=18; fh=.0545; Y=.027; o=W/2; bd=.036; y0=Y+.066
    B(s,-.30,.30,0,.022,-.30,.30,'oakX',.002); B(s,-.295,.295,.022,Y,-.295,.295,'plaster',.001); B(s,-.21,.23,Y+.052,Y+.058,-.20,.175,'plaster',.001)
    for (x,z) in ((-.20,-.19),(-.20,.0),(-.20,.165),(.22,-.19),(.22,.0),(.22,.165),(.0,.165),(.0,-.19)): B(s,x-.004,x+.004,Y,Y+.052,z-.004,z+.004,'plaster')
    B(s,-.17,.19,Y,Y+.052,-.16,.10,'glass'); 
    for q in range(25): x=-.17+.36*q/24; B(s,x-.0008,x+.0008,Y,Y+.052,.0995,.1015,'steel')
    core=.047; B(s,-core,core,Y,y0+fh*nf+.030,-core,core,'plaster',.001)
    for k in range(nf+1):
        y=y0+fh*k; top=k==nf; q=k%4; e=[o]*4                      # which sides reach out this floor: +x +z -x -z
        sl=sbox(-o,-o,o,o)
        if not top and k>0:
            a=(k*1)%4; ext=[(o,-o*.15,o+bd,o),(-o,o,o*.15,o+bd),(-o-bd,-o,-o,o*.15),(-o*.15,-o-bd,o,-o)]; e1=ext[a]; e2=ext[(a+2)%4]; b1=sbox(*[min(e1[0],e1[2]),min(e1[1],e1[3]),max(e1[0],e1[2]),max(e1[1],e1[3])]); b2=sbox(*[min(e2[0],e2[2]),min(e2[1],e2[3]),max(e2[0],e2[2]),max(e2[1],e2[3])]); sl=unary_union([sl,b1,b2])
            for bb,ss in ((b1,a),(b2,(a+2)%4)):
                x0,v0,x1,v1=bb.bounds; z0,z1=-v1,-v0; h=.0225; th=.0022      # solid upstands, one open steel side
                if ss==0: B(s,x1-th,x1,y,y+h,z0,z1,'plaster'); B(s,x0,x1,y,y+h,z0,z0+th,'plaster'); rails(s,(x0,z1-.001),(x1,z1-.001),y,h,'steel',n=9)
                if ss==1: B(s,x0,x1,y,y+h,z0,z0+th,'plaster'); B(s,x0,x0+th,y,y+h,z0,z1,'plaster'); rails(s,(x1-.001,z0),(x1-.001,z1),y,h,'steel',n=9)
                if ss==2: B(s,x0,x0+th,y,y+h,z0,z1,'plaster'); B(s,x0,x1,y,y+h,z1-th,z1,'plaster'); rails(s,(x0,z0+.001),(x1,z0+.001),y,h,'steel',n=9)
                if ss==3: B(s,x0,x1,y,y+h,z1-th,z1,'plaster'); B(s,x1-th,x1,y,y+h,z0,z1,'plaster'); rails(s,(x0+.001,z0),(x0+.001,z1),y,h,'steel',n=9)
                if g.random()<.5: xx,zz=(x0+x1)/2+g.uniform(-.01,.01),(z0+z1)/2+g.uniform(-.02,.02); B(s,xx-.004,xx+.004,y,y+.007,zz-.004,zz+.004,'rust'); wire(s,xx,y+.007,zz,.018,seed=k,n=5)
        plate(s,sl,y-.0058,y,'plaster')
        if top: continue
        gi=o-.013; yy=y+fh-.0058
        for (ax,c) in (('x',gi),('x',-gi),('z',gi),('z',-gi)):
            if ax=='x': B(s,-gi,gi,y,yy,c-.0004,c+.0004,'glass')
            else: B(s,c-.0004,c+.0004,y,yy,-gi,gi,'glass')
            for q in range(13):
                u=-gi+2*gi*q/12
                if ax=='x': B(s,u-.0007,u+.0007,y,yy,c-.0014,c+.0014,'steel')
                else: B(s,c-.0014,c+.0014,y,yy,u-.0007,u+.0007,'steel')
            for q in range(3):
                if g.random()<.42:
                    u=-gi+2*gi*g.uniform(.02,.80); w=.036; ci=c-math.copysign(.004,c); n=11
                    for r in range(n):
                        v=u+w*r/n
                        if ax=='x': B(s,v,v+w/n*.6,y,yy,ci-.0008,ci+.0008,'linen')
                        else: B(s,ci-.0008,ci+.0008,y,yy,v,v+w/n*.6,'linen')
        for (x,z) in ((-1,-1),(1,-1),(-1,1),(1,1)): B(s,x*(o-.022)-.0045,x*(o-.022)+.0045,y,yy,z*(o-.022)-.0045,z*(o-.022)+.0045,'plaster')
        for q in (0,1): a=(k+q*2)%4; u=.0; (B(s,-.0022,.0022,y,yy,core,gi,'plaster') if a%2 else B(s,core,gi,y,yy,-.0022,.0022,'plaster'))
    yt=y0+fh*nf; B(s,-o,o,yt,yt+.013,o-.003,o,'plaster'); B(s,-o,o,yt,yt+.013,-o,-o+.003,'plaster'); B(s,o-.003,o,yt,yt+.013,-o,o,'plaster'); B(s,-o,-o+.003,yt,yt+.013,-o,o,'plaster')
    for q in range(3): x=.075; B(s,x-.014,x+.014,yt,yt+.018,-.07+.045*q,-.04+.045*q,'zinc',.001); s.tube((x,yt+.018,-.055+.045*q),(x,yt+.020,-.055+.045*q),.010,'black',20)
    for i in range(7): wire(s,-.26+.085*i,Y,.245+.018*math.sin(i*2),g.uniform(.09,.13),seed=i+60,n=12)
    for i in range(4): wire(s,.262,Y,-.24+.13*i,g.uniform(.08,.12),seed=i+80,n=11)
    s.y0=.0; turntable(s,.30); return s,.41
def sitges():
    s=Soup(); g=R(13); Y=.0; from shapely.geometry import LineString
    # dry stone terraces stepping down to the front
    T=[(.0,-.33,.33,.30),(.034,-.33,.33,.115),(.072,-.33,.33,-.06),(.110,-.33,.33,-.235)]; W=.62
    B(s,-W,W,0,.022,-.36,.36,'oakX',.002); lv=[.022,.050,.082,.118]; zs=[.355,.215,.030,-.355]
    for k in range(4):
        z1=[.355,.235,.060,-.120][k]; y1=[.030,.062,.098,.134][k]; pts=[(-W+.004,.355),(W-.004,.355)]+[(W-.004-(2*W-.008)*q,-(z1+.012*math.sin(q*9+k*1.7)+.006*math.sin(q*23+k))) for q in np.linspace(0,1,30)]; plate(s,Polygon(pts).buffer(0),.022,y1,'lime','sand','rubble')
        n=64 if k else 0
        for q in range(n): u=(q+.5)/n; x=W-.006-(2*W-.012)*u; z=z1+.012*math.sin(u*9+k*1.7)+.006*math.sin(u*23+k); w=(2*W)/n; s.box((x,y1+.0012+g.uniform(-.0006,.0008),z-.004),(w*.48,.0028,.0068),'rubble',ch=.0010)
    # the old house
    X0,X1,Z0,Z1,y0,he=-.30,.045,-.325,-.075,.134,.205; ye=y0+he; t=.017; op=[]
    def wl(ax,c,u0,u1,sg,wins,gable=0):
        p=[(u0,y0-.004),(u1,y0-.004),(u1,ye),(u0,ye)]; p=Polygon(p) if not gable else Polygon([(u0,y0-.004),(u1,y0-.004),(u1,ye),((u0+u1)/2,ye+gable),(u0,ye)])
        for w in wins: p=p.difference(sbox(w[0],w[2],w[1],w[3]))
        xf=(lambda a,b,q:(a,b,c-sg*t*(1-q))) if ax=='x' else (lambda a,b,q:(c-sg*t*(1-q),b,a)); s.poly(p,xf,'rubble')
        for w in wins:
            d=c-sg*.0095; ww=(w[1]-w[0])/2; m=(w[0]+w[1])/2; H=w[3]-w[2]; f=.0045
            for (a0,a1,b0,b1) in ((w[0]-f,w[1]+f,w[3],w[3]+.0075),(w[0]-f,w[1]+f,w[2]-.0045,w[2]),(w[0]-f,w[0],w[2],w[3]),(w[1],w[1]+f,w[2],w[3])):
                if ax=='x': B(s,a0,a1,b0,b1,min(c-sg*.004,c+sg*.0014),max(c-sg*.004,c+sg*.0014),'lime')
                else: B(s,min(c-sg*.004,c+sg*.0014),max(c-sg*.004,c+sg*.0014),b0,b1,a0,a1,'lime')
            if ax=='x': B(s,w[0],w[1],w[2],w[3],d-.0005,d+.0005,'glass'); [B(s,q-.0009,q+.0009,w[2],w[3],d-.0013,d+.0013,'white') for q in (w[0]+.001,m,w[1]-.001)]
            else: B(s,d-.0005,d+.0005,w[2],w[3],w[0],w[1],'glass'); [B(s,d-.0013,d+.0013,w[2],w[3],q-.0009,q+.0009,'white') for q in (w[0]+.001,m,w[1]-.001)]
            for sd in (-1,1):       # shutters thrown open on the wall
                a=w[1]+.0055 if sd>0 else w[0]-.0055-ww; n=12
                for q in range(n):
                    yy=w[2]+H*(q+.5)/n
                    if ax=='x': s.box((a+ww/2,yy,c+sg*.0028),(ww/2,H/n*.43,.0008),'green',ch=0)
                    else: s.box((c+sg*.0028,yy,a+ww/2),(.0008,H/n*.43,ww/2),'green',ch=0)
    f1=lambda us,w=.030:[(u-w/2,u+w/2,y0+.112,y0+.112+.058) for u in us]; f0=lambda us,w=.030:[(u-w/2,u+w/2,y0+.020,y0+.020+.056) for u in us]
    um=[-.235,-.1275,-.02]; wl('x',Z1,X0,X1,1,f1(um)+f0([-.235,-.02])+[(-.146,-.109,y0-.001,y0+.076)]); wl('x',Z0,X0,X1,-1,f1(um)+f0(um)); wl('z',X0,Z0+t,Z1-t,-1,f1([-.26,-.14])+f0([-.20]),0); wl('z',X1,Z0+t,Z1-t,1,f1([-.26,-.14]),0)
    B(s,-.1455,-.1095,y0,y0+.0745,Z1-.0115,Z1-.0085,'green'); B(s,-.158,-.097,y0-.006,y0-.001,Z1,Z1+.022,'lime',.0008); B(s,X0+t,X1-t,ye-.004,ye,Z0+t,Z1-t,'plaster')
    # hipped tile roof, ridge along x, barrel tiles
    cx,cz=(X0+X1)/2,(Z0+Z1)/2; ov=.016; hx,hz=(X1-X0)/2+ov,(Z1-Z0)/2+ov; rh=.074; rl=hx-hz; Rz=[(cx-rl,ye+rh,cz),(cx+rl,ye+rh,cz)]; E=[(cx-hx,ye,cz-hz),(cx+hx,ye,cz-hz),(cx+hx,ye,cz+hz),(cx-hx,ye,cz+hz)]
    for f in ([E[3],E[2],Rz[1],Rz[0]],[E[1],E[0],Rz[0],Rz[1]]): s.quad(*f,'tile')
    s.flat([[E[2],E[1],Rz[1]],[E[0],E[3],Rz[0]]],'tile'); B(s,cx-hx+.003,cx+hx-.003,ye-.006,ye-.0002,cz-hz+.003,cz+hz-.003,'lime',.001)
    def tiles(a0,a1,b0,b1,n):       # rows of half round tiles from eaves a0-a1 to ridge b0-b1
        a0,a1,b0,b1=[np.array(q,float) for q in (a0,a1,b0,b1)]; L=np.linalg.norm(a1-a0); d=(a1-a0)/L; v=(b0+b1)/2-(a0+a1)/2; v=v-d*np.dot(v,d); N=nz(np.cross(d,v)); N=N*(1 if N[1]>0 else -1); st=.0112; k=int(L/st)
        for q in range(k):
            u=(q+.5)*L/k; p=a0+d*u; la=np.dot(b0-a0,d); lb=L-np.dot(b1-a0,d); f=1.0
            if u<la: f=u/la
            elif u>L-lb: f=(L-u)/lb
            e=p+v*f*.985; ln=np.linalg.norm(v)*f; m=max(1,int(ln/.026))
            for r in range(m): c0=p+(e-p)*r/m; c1=p+(e-p)*min(1,(r+1.12)/m); s.tube(c0+N*(.0022+.0009),c1+N*.0016,.0042,'tile',7,r1=.0036,cap=(r==0))
    tiles(E[3],E[2],Rz[0],Rz[1],0); tiles(E[1],E[0],Rz[1],Rz[0],0); tiles(E[2],E[1],Rz[1],Rz[1],0); tiles(E[0],E[3],Rz[0],Rz[0],0)
    for a,b in ((Rz[0],Rz[1]),(E[0],Rz[0]),(E[3],Rz[0]),(E[1],Rz[1]),(E[2],Rz[1])): s.tube(np.array(a)+[0,.003,0],np.array(b)+[0,.003,0],.0058,'tile',9)
    B(s,-.075,-.048,ye+.030,ye+.098,-.225,-.198,'rubble',.001); B(s,-.078,-.045,ye+.098,ye+.102,-.228,-.195,'lime',.0008); s.tube((-.0615,ye+.102,-.2115),(-.0615,ye+.113,-.2115),.006,'tile',12)
    # the addition: one long low bar of board marked concrete along the terrace
    ax0,ax1,az0,az1,ay=.085,.585,-.265,-.135,.134; hh=.088
    B(s,ax0,ax1,ay+hh,ay+hh+.013,az0-.006,az1+.030,'boardS',.001); B(s,ax0,ax1,ay-.001,ay+.004,az0,az1+.030,'lime',.0008); B(s,ax0,ax1,ay,ay+hh,az0,az0+.008,'boardS'); B(s,ax1-.009,ax1,ay,ay+hh,az0,az1+.022,'boardS',.0006); B(s,ax0,ax0+.009,ay,ay+hh,az0,az1-.02,'boardS'); B(s,.045,ax0,ay,ay+.066,-.215,-.20,'glass'); B(s,.045,ax0,ay+.066,ay+.071,-.225,-.17,'zinc')
    B(s,ax0+.009,ax1-.009,ay+.004,ay+hh,az1-.0010,az1,'glass')
    for q in range(13): x=ax0+.009+(ax1-ax0-.018)*q/12; B(s,x-.0012,x+.0012,ay+.004,ay+hh,az1-.002,az1+.0022,'oakY')
    for q in (1,2,5,6,9): x=ax0+.009+(ax1-ax0-.018)*q/12; w=(ax1-ax0-.018)/12; [B(s,x+w*r/12,x+w*(r+.55)/12,ay+.004,ay+hh-.002,az1+.009,az1+.0105,'oakY') for r in range(12)]
    for x in (.20,.33): B(s,x-.003,x+.003,ay+.004,ay+hh,az0+.008,az1-.004,'plaster')
    B(s,.10,.57,ay+hh+.013,ay+hh+.0155,az0+.01,az1+.012,'sand'); [wire(s,.13+.052*q,ay+hh+.0155,-.20+.02*math.sin(q*3),g.uniform(.018,.030),seed=q+5,n=6,m='zinc') for q in range(9)]
    # pool, steps, table, trees
    B(s,.17,.47,.0975,.0985,.085,.145,'pool'); 
    for (a0,a1,b0,b1) in ((.160,.480,.075,.085),(.160,.480,.145,.155),(.160,.170,.085,.145),(.470,.480,.085,.145)): B(s,a0,a1,.096,.1010,b0,b1,'lime',.0005)
    for q in range(6): B(s,-.150,-.105,.098,.098+.006*(6-q),-.075+.0+.012*q+.03,-.063+.012*q+.03,'lime',.0004)
    for q in range(6): B(s,-.05,-.005,.062,.062+.006*(6-q),.060+.012*q,.072+.012*q,'lime',.0004)
    B(s,-.255,-.195,.153,.1555,-.055,-.030,'oakX'); [B(s,x-.0008,x+.0008,.134,.153,z-.0008,z+.0008,'steel') for x in (-.25,-.20) for z in (-.052,-.033)]
    for (x,z,y,h) in ((-.52,-.24,.134,.20),(-.45,-.30,.134,.16),(-.50,.13,.098,.15),(-.36,.165,.098,.17),(-.20,.15,.098,.13),(.06,.17,.098,.15),(.54,.17,.098,.16),(-.54,.30,.062,.13),(-.33,.31,.062,.15),(-.08,.30,.062,.13),(.17,.31,.062,.15),(.42,.31,.062,.14),(.56,-.31,.134,.17),(.36,-.32,.134,.12)): wire(s,x,y,z,h,seed=int(1e3*h+99*x),n=16)
    turntable(s,.55); return s,.70
ALL=[('m1',pujades),('m2',marti),('m3',tramuntana),('m4',olot),('m5',mataro),('m6',sitges)]
if __name__=='__main__':
    for n,f in ALL: s,r=f(); P=s.arrays()[0]; print(n,s.tris(),'tris',P.min(0).round(2),P.max(0).round(2))

