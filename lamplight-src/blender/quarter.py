# the Lamplight quarter: a small square at night after rain, one lamp in the middle
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() and os.path.exists(globals().get('__file__','')) else os.path.expanduser('~/claude-blend/assets/re_lamplight')
sys.path.insert(0,HERE)
import kit; from kit import *
R=random.Random(5)
E={}                                    # emissive geometry per light group
def em(g,grp='prac'):
    if grp not in E: E[grp]=Geo()
    e=E[grp]; e.T=g.T; return e
SIGNS=[]; META={}
WARM=['blind|1|.60|.27','blind|1|.66|.34','blind|1|.55|.22','blind|1|.70|.42']
CREAM='paint|.50|.45|.36|.30|.25'; DARKP='paint|.030|.034|.032|.24|.22'

def light(kind,loc,col,power,size=.05,grp='prac',rot=None,name='L',spot=None):
    l=bpy.data.lights.new(name,kind); l.color=col; l.energy=power
    if kind=='AREA': l.size=size if not isinstance(size,tuple) else size[0]; 
    if kind=='AREA' and isinstance(size,tuple): l.shape='RECTANGLE'; l.size_y=size[1]
    if kind in('POINT','SPOT'): l.shadow_soft_size=size
    if spot: l.spot_size=math.radians(spot[0]); l.spot_blend=spot[1]
    o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=loc
    if rot is not None: o.rotation_euler=Vector(rot).to_track_quat('-Z','Y').to_euler()
    o.lightgroup=grp; return o

ROOMC=[(1,.70,.42),(1,.58,.32),(.86,.82,.50),(1,.54,.38),(.76,.82,.92),(1,.78,.48),(1,.62,.54)]
CURT=[(.95,.28,.18),(.34,.42,.64),(.95,.80,.56),(.42,.56,.34),(.88,.56,.26),(.70,.24,.34)]
def room(g,x,z,w,h,y,grp='prac',seed=0,depth=None,P=None,shop=False,wall=None):
    """lit room behind a window: walls, ceiling, hanging lamps, curtains. Its light is worked out here, so the renderer has nothing to sample"""
    r=random.Random(seed); e=em(g,grp); wc=wall or r.choice(ROOMC); D=depth or r.uniform(2.0,2.7); ex=.06 if shop else .30; X0,X1=x-ex,x+w+ex; Y1=y+D; Z1=z+h+(.10 if shop else r.uniform(.16,.30)); Z0=z-(.55 if shop else .85); P=P or r.uniform(.11,.23)
    n=max(2,int(w/1.25)) if shop else 1; Ls=[Vector((x+w*(i+.5)/n if shop else r.uniform(x+.2*w,x+.8*w),y+(D*.42 if shop else r.uniform(.75,1.3)),Z1-(.80 if shop else r.uniform(.46,.72)))) for i in range(n)]
    def I(p,nn):
        s=P*.15
        for L in Ls: d=L-Vector(p); s+=P*max(0,d.normalized().dot(Vector(nn)))/(d.length_squared+.06)
        return s
    def plane(o,a,b,na,nb,nn,c,k=1.0):
        o,a,b=Vector(o),Vector(a),Vector(b); vs=[tuple(o+a*(i/na)+b*(j/nb)) for j in range(nb+1) for i in range(na+1)]; val=[I(v,nn)*k for v in vs]; F=[(j*(na+1)+i,j*(na+1)+i+1,(j+1)*(na+1)+i+1,(j+1)*(na+1)+i) for j in range(nb) for i in range(na)]
        e.add(vs,F,'room|%.2f|%.2f|%.2f'%(c if wall else (c[0],c[1]*.82,c[2]*.56)),[[(val[t],0) for t in f] for f in F])
    dx,dz=X1-X0,Z1-Z0; m=max(5,int(dx/.3)); plane((X0,Y1,Z0),(dx,0,0),(0,0,dz),m,6,(0,-1,0),wc); plane((X0,y,Z0),(0,D,0),(0,0,dz),6,6,(1,0,0),wc,.9); plane((X1,y,Z0),(0,D,0),(0,0,dz),6,6,(-1,0,0),wc,.9); plane((X0,y,Z1),(dx,0,0),(0,D,0),m,7,(0,0,-1),tuple(.35+.65*v for v in wall) if wall else (1,.80,.58),.45 if shop else .8); plane((X0,y,Z0),(dx,0,0),(0,D,0),m,5,(0,0,1),(.52,.30,.17))
    sh=r.choice(((1,.70,.38),(1,.62,.30),(1,.42,.24),(1,.80,.55)))
    for L in Ls:
        e.push(Matrix.Translation(L)); e.box(-.004,.004,-.004,.004,.05,Z1-L.z,'glow|.02|.012|.01|1')
        if shop or r.random()<.45: sc=1.45 if shop else 1.0; e.lathe([(a*sc,b*sc) for a,b in ((.001,-.10),(.06,-.08),(.095,-.03),(.095,.03),(.06,.08),(.02,.10))],'glow|1|.70|.38|%.2f'%(1.25 if shop else 1.1),14,cap=False)
        else: e.lathe([(.19,-.05),(.075,.11)],'glow|%.2f|%.2f|%.2f|.62'%sh,16,cap=False); e.lathe([(.001,-.06),(.03,-.04),(.03,0),(.001,.02)],'glow|1|.78|.50|1.8',8,cap=False)
        e.pop()
    if shop:                                     # shelves with goods
        for j in range(3):
            zz=z+.02+j*(h-.35)/3; k=(X1-X0-.3); e.quad((X0+.15,Y1-.26,zz),(X0+.15+k,Y1-.26,zz),(X0+.15+k,Y1-.26,zz+.03),(X0+.15,Y1-.26,zz+.03),'room|.40|.22|.12',[(I((x+w/2,Y1-.26,zz),(0,-1,0)),0)]*4); u=X0+.2
            while u<X0+k:
                b=r.uniform(.09,.28); hh=r.uniform(.14,.36); c=r.choice(((.9,.22,.14),(.95,.70,.26),(.30,.50,.62),(.86,.80,.66),(.40,.56,.30),(.62,.26,.44),(.95,.45,.20))); v=I((u,Y1-.24,zz+.15),(0,-1,0)); e.quad((u,Y1-.24,zz+.03),(u+b,Y1-.24,zz+.03),(u+b,Y1-.24,zz+.03+hh),(u,Y1-.24,zz+.03+hh),'room|%.2f|%.2f|%.2f'%c,[(v*1.5,0),(v*2.0,0),(v*2.4,0),(v*1.7,0)]); u+=b+r.uniform(.02,.16)
        return
    if r.random()<.65:                           # a picture on the far wall
        a=r.uniform(.30,.62); b=r.uniform(.26,.46); u=r.uniform(x-.1,x+w-a+.1); t=z+r.uniform(.25,.55)*h; v=I((u,Y1,t),(0,-1,0)); 
        for d,c in ((0,(.34,.20,.10)),(.04,r.choice(((.92,.82,.62),(.40,.50,.46),(.80,.44,.28))))): e.quad((u+d,Y1-.012-d*.2,t+d),(u+a-d,Y1-.012-d*.2,t+d),(u+a-d,Y1-.012-d*.2,t+b-d),(u+d,Y1-.012-d*.2,t+b-d),'room|%.2f|%.2f|%.2f'%c,[(v,0)]*4)
    if r.random()<.74:
        c=r.choice(CURT); K=14; a=r.uniform(.15,.31)
        for s in (0,1):
            cw=w*a*r.uniform(.8,1.25); vs=[]; val=[]
            for i in range(K+1): t=i/K; u=x+.02+cw*t if s==0 else x+w-.02-cw*t; f=math.sin(t*K*1.05+seed%7); vs+=[(u,y-.03+.016*f,z+.01),(u,y-.03+.016*f,z+h-.01)]; q=(.035+P*.62)*(.62+.38*f)*(1-.25*t); val+=[q*1.05,q*.8]
            F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(K)]; e.add(vs,F,'room|%.2f|%.2f|%.2f'%c,[[(val[t],0) for t in f] for f in F])
    if r.random()<.26:                           # blind pulled half way
        b=h*r.uniform(.20,.58); q=.05+P*1.1; e.quad((x+.03,y-.05,z+h-b),(x+w-.03,y-.05,z+h-b),(x+w-.03,y-.05,z+h),(x+.03,y-.05,z+h),'room|1|.72|.44',[(q*1.15,0),(q*1.15,0),(q*.8,0),(q*.8,0)]); e.box(x+.03,x+w-.03,y-.06,y-.045,z+h-b-.02,z+h-b,'glow|.16|.08|.04|.6')
    if r.random()<.24:                           # a plant on the sill
        u=x+w*r.uniform(.25,.75); e.push(Matrix.Translation((u,y-.055,z+.01))); e.lathe([(.045,0),(.062,.10)],'glow|.30|.13|.06|.35',12,cap=False)
        for i in range(9):
            a=r.uniform(-1.15,1.15); L=r.uniform(.14,.30); p=[(math.sin(a*t)*L*t*1.1,0,.10+L*t*math.cos(a*t*.8)) for t in (0,.35,.7,1)]; wd=(.004,.020,.017,.001); vs=[]; [vs.extend([(q[0]-wd[j],0,q[2]),(q[0]+wd[j],0,q[2])]) for j,q in enumerate(p)]; e.add(vs,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(3)],'glow|.10|.17|.05|%.2f'%r.uniform(.10,.30))
        e.pop()
def sash(g,x,z,w,h,rev=.11,paint=CREAM,lit=None,bars=1,sill=True,lintel='stone',stone='stone',grp='prac',curt=None):
    """double-hung sash window in a hole; returns the hole"""
    f=.05
    g.box(x,x+f,rev-.01,rev+.10,z,z+h,paint); g.box(x+w-f,x+w,rev-.01,rev+.10,z,z+h,paint); g.box(x+f,x+w-f,rev-.01,rev+.10,z+h-f,z+h,paint); g.box(x+f,x+w-f,rev-.02,rev+.10,z,z+.055,paint)
    a,b=x+f,x+w-f; m=z+h*.5
    for (z0,z1,y) in ((m-.02,z+h-f,rev+.012),(z+.055,m+.02,rev+.05)):
        g.box(a,a+.042,y,y+.034,z0,z1,paint); g.box(b-.042,b,y,y+.034,z0,z1,paint); g.box(a+.042,b-.042,y,y+.034,z1-.045,z1,paint); g.box(a+.042,b-.042,y,y+.034,z0,z0+.045,paint)
        for i in range(bars): c=a+(b-a)*(i+1)/(bars+1); g.box(c-.011,c+.011,y+.004,y+.030,z0+.045,z1-.045,paint)
        g.quad((a+.04,y+.017,z0+.04),(b-.04,y+.017,z0+.04),(b-.04,y+.017,z1-.04),(a+.04,y+.017,z1-.04),'glass')
    if lit:
        sd=int(abs(x*131.7+z*977.3+w*53.1+g.T[0][3]*17.3+g.T[1][3]*29.7)*100)%1000003; rq=random.Random(sd); rq.random()
        if rq.random()<.72: room(g,x,z,w,h,rev+.16,grp,sd)
        else:
          pp=lit.split('|'); lit='|'.join(pp[:4]+['%.2f'%(float(pp[4])*.15)]+pp[5:]); e=em(g,grp); y=rev+.17; e.quad((x+.03,y,z+.03),(x+w-.03,y,z+.03),(x+w-.03,y,z+h-.03),(x+.03,y,z+h-.03),lit,[(0,0),(1,0),(1,1),(0,1)])
    else:
        y=rev+.7; g.quad((x-.3,y,z-.3),(x+w+.3,y,z-.3),(x+w+.3,y,z+h+.3),(x-.3,y,z+h+.3),'dark')
        if curt is None: curt=R.random()<.75
        if curt:
            cw=w*R.uniform(.16,.34); cm='flat|%.2f|%.2f|%.2f|.9'%R.choice([(.30,.26,.22),(.20,.05,.06),(.12,.14,.20),(.34,.31,.27)])
            for (c0,c1) in ((x+.03,x+cw),(x+w-cw,x+w-.03)):
                n=10; vs=[]; 
                for k in range(n+1): q=c0+(c1-c0)*k/n; yy=rev+.16+.022*math.sin(k*2.4+x); vs+=[(q,yy,z+.02),(q,yy,z+h-.02)]
                g.add(vs,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(n)],cm,None,True)
    if sill: g.extr([(0,z-.13),(.085,z-.13),(.095,z-.045),(.09,z-.02),(-rev,z+.004)],x-.09,x+w+.09,stone)
    if lintel=='stone': g.box(x-.12,x+w+.12,-.028,.05,z+h,z+h+.24,stone)
    elif lintel=='hood':
        g.box(x-.10,x+w+.10,-.03,.05,z+h,z+h+.20,stone); g.extr([(.0,z+h+.20),(.05,z+h+.20),(.07,z+h+.25),(.15,z+h+.28),(.16,z+h+.33),(0,z+h+.36)],x-.16,x+w+.16,stone)
        for s_ in (x-.10,x+w-.02): g.box(s_,s_+.12,-.10,0,z+h-.02,z+h+.20,stone)
    elif lintel=='key': 
        n=7; 
        for k in range(n): 
            u0=x-.10+(w+.20)*k/n; u1=x-.10+(w+.20)*(k+1)/n; o=-.055 if k==n//2 else -.028; g.box(u0+.004,u1-.004,o,.05,z+h,z+h+(.30 if k==n//2 else .24),stone)
    return (x,z,w,h,rev)

def cornice(g,W,z,stone='stone',big=1.0,dent=True,x0=0):
    k=big; g.extr([(0,z),(.03*k,z),(.05*k,z+.05*k),(.05*k,z+.16*k),(.09*k,z+.18*k),(.10*k,z+.22*k)],x0-.03,x0+W+.03,stone)
    if dent:
        n=int(W/(.16*k)); 
        for i in range(n): c=x0+(i+.5)*W/n; g.box(c-.042*k,c+.042*k,-.17*k,0,z+.22*k,z+.32*k,stone)
    g.extr([(0,z+.32*k),(.19*k,z+.32*k),(.33*k,z+.36*k),(.34*k,z+.44*k),(.40*k,z+.50*k),(.42*k,z+.56*k),(0,z+.60*k)],x0-.10,x0+W+.10,stone)
def string(g,W,z,stone='stone',x0=0): g.extr([(0,z),(.05,z+.02),(.055,z+.10),(.09,z+.14),(.09,z+.17),(0,z+.20)],x0,x0+W,stone)
def quoins(g,x,z0,z1,stone='stone',side=1):
    z=z0; i=0
    while z<z1-.1: w=.42 if i%2 else .26; g.box(min(x,x+side*w),max(x,x+side*w),-.022,.02,z+.006,min(z+.294,z1),stone); z+=.30; i+=1
def pipe(g,x,z0,z1,m='paint|.02|.022|.022|.3|.3',r=.042,hop=True,off=.075):
    g.tube([(x,-off,z0+.18),(x,-off,z1)],r,m,12)
    for z in np.arange(z0+.5,z1-.2,1.8): g.lathe_at=None; g.push(Matrix.Translation((x,-off,z))).lathe([(r+.004,0),(r+.013,.004),(r+.013,.05),(r+.004,.054)],m,14).pop(); g.box(x-.085,x+.085,-off+.02,0,z+.008,z+.045,m)
    g.tube([(x,-off,z0+.20),(x,-off-.02,z0+.10),(x,-off-.13,z0+.045)],r,m,12)
    if hop: g.box(x-.12,x+.12,-.20,-.01,z1-.02,z1+.18,m); g.box(x-.14,x+.14,-.22,-.0,z1+.15,z1+.20,m)
def cable(g,pts,r=.008,sag=.1,n=14,m='flat|.012|.012|.012|.6'):
    P=[]
    for a,b in zip(pts,pts[1:]):
        a,b=Vector(a),Vector(b)
        for k in range(n): t=k/n; p=a.lerp(b,t); p.z-=sag*4*t*(1-t); P.append(p)
    P.append(Vector(pts[-1])); g.tube(P,r,m,6)
def lampbox(g,x,z,grp='prac',e=9,out=.30,power=26,col=(1,.66,.34)):
    """little bulkhead or swan-neck lamp over a sign, aims down at the wall"""
    m='paint|.02|.02|.02|.25|.2'; g.tube([(x,0,z),(x,-.05,z+.10),(x,-out*.55,z+.17),(x,-out,z+.10),(x,-out,z+.02)],.011,m,8); g.push(Matrix.Translation((x,-out,z-.07))@Matrix.Rotation(math.radians(-16),4,'X')).lathe([(.095,0),(.085,.03),(.05,.07),(.022,.10),(.018,.12)],m,18,cap=False).pop()
    p=g.T@Vector((x,-out-.01,z-.05)); em(g,grp).push(Matrix.Translation((x,-out,z-.045))).lathe([(.001,-.028),(.022,-.02),(.028,0),(.02,.02),(.001,.025)],'emit|1|.70|.40|%g'%(e*.9),10,cap=False).pop(); E[grp].T=g.T
    light('SPOT',p,col,power,.03,grp,rot=(g.T.to_3x3()@Vector((0,.42,-1))),spot=(125,.6))
def shop(g,x0,x1,H=3.25,wall=None,paint='paint|.02|.035|.03|.2|.25',art=None,door='r',grp='prac',e=1.5,sign=None,font='playfair-display-sc-900',ssize=.30,smat='metal|.95|.66|.28|.22|.15',lamps=2,awn=None,blind=0,semi=None,floor=(.20,.13,.08)):
    W=x1-x0; p=.27; fz=H-.72
    for x in (x0,x1-p):                     # pilasters, plinths, consoles
        g.box(x,x+p,-.075,.02,0,fz,paint); g.box(x-.012,x+p+.012,-.095,.02,0,.34,paint); g.box(x+.045,x+p-.045,-.090,-.07,.46,fz-.22,paint); g.box(x-.015,x+p+.015,-.10,.02,fz-.12,fz,paint)
        g.extr([(.10,fz),(.12,fz+.03),(.15,fz+.12),(.17,fz+.30),(.21,fz+.50),(.22,fz+.56),(0,fz+.60)],x+.02,x+p-.02,paint)
    g.box(x0+p,x1-p,-.10,.02,fz+.02,fz+.50,paint); g.extr([(.10,fz+.50),(.13,fz+.51),(.17,fz+.55),(.27,fz+.58),(.28,fz+.63),(.30,fz+.66),(0,fz+.72)],x0-.03,x1+.03,paint); g.extr([(.10,fz-.03),(.125,fz-.02),(.125,fz+.01),(.10,fz+.03)],x0+p,x1-p,paint)
    dw=.95; a,b=x0+p,x1-p
    if door=='r': wa,wb,da=a,b-dw,b-dw
    elif door=='l': wa,wb,da=a+dw,b,a
    else: wa,wb,da=a,b,None
    st=.62; tz=fz-.42
    # stall riser and window frame
    g.box(wa,wb,-.045,.06,0,st,paint); n=max(2,int((wb-wa)/.8))
    for i in range(n): u0=wa+(wb-wa)*i/n+.06; u1=wa+(wb-wa)*(i+1)/n-.06; g.box(u0,u1,-.058,-.04,.12,st-.10,paint); g.box(u0+.035,u1-.035,-.052,-.030,.155,st-.135,paint)
    g.extr([(.045,st-.02),(.10,st),(.10,st+.03),(.03,st+.05)],wa,wb,paint)
    for i in range(n+1): c=wa+(wb-wa)*i/n; g.box(c-.022,c+.022,-.05,.02,st+.04,fz-.03,paint)
    g.box(wa,wb,-.045,.015,tz-.022,tz+.022,paint)
    g.quad((wa,-.012,st+.04),(wb,-.012,st+.04),(wb,-.012,fz-.03),(wa,-.012,fz-.03),'glass')
    # window display: floor, side walls, back with a lit picture
    D=1.15; w3='flat|.16|.10|.075|.8' if not wall else 'flat|%.3f|%.3f|%.3f|.7'%tuple(.012+.17*v for v in wall); g.quad((wa,0,st),(wb,0,st),(wb,D,st),(wa,D,st),'wood|%g|%g|%g|.3'%floor); g.quad((wa,0,st),(wa,D,st),(wa,D,fz),(wa,0,fz),w3); g.quad((wb,D,st),(wb,0,st),(wb,0,fz),(wb,D,fz),w3); g.quad((wa,D,st),(wb,D,st),(wb,D,st+.42),(wa,D,st+.42),w3); g.box(wa,wb,D-.02,D+.03,st+.40,st+.44,paint); room(g,wa,st+.05,wb-wa,fz-st-.20,D+.04,grp,int(abs(g.T[0][3]*31+g.T[1][3]*17+x0*7)*100)%99991,depth=2.6,P=.15,shop=True,wall=wall); g.quad((wa,0,fz-.03),(wb,0,fz-.03),(wb,D,fz-.03),(wa,D,fz-.03),w3)
    if art:
        ew=min((wb-wa)*.44,2.0); eh=ew/1.5; 
        if eh>fz-st-.34: eh=fz-st-.34; ew=eh*1.5
        cx=wa+ew/2+.30 if door=='r' else wb-ew/2-.30; cz=(st+fz)/2-.04; y=.42; g.box(cx-ew/2-.05,cx+ew/2+.05,y+.004,y+.05,cz-eh/2-.05,cz+eh/2+.05,'metal|.7|.5|.25|.3|.3')
        em(g,grp).quad((cx-ew/2,y,cz-eh/2),(cx+ew/2,y,cz-eh/2),(cx+ew/2,y,cz+eh/2),(cx-ew/2,y,cz+eh/2),'img|g_%s.jpg|%g'%(art,min(.40,e*.19)),[(0,0),(1,0),(1,1),(0,1)])
    q=g.T@Vector(((wa+wb)/2,.35,fz-.08)); 
    if e>0: light('AREA',q,(1,.70,.42),e*22,(max(.3,wb-wa-.3),.10),grp,rot=g.T.to_3x3()@Vector((0,.35,-1)))
    if da is not None:                      # recessed door
        ry=.55; g.quad((da,0,0),(da,ry,0),(da,ry,fz),(da,0,fz),paint); g.quad((da+dw,ry,0),(da+dw,0,0),(da+dw,0,fz),(da+dw,ry,fz),paint); g.box(da,da+dw,0,ry,-.05,.14,'stone')
        g.box(da,da+dw,ry,ry+.06,2.12,2.18,paint); g.quad((da,ry+.02,2.18),(da+dw,ry+.02,2.18),(da+dw,ry+.02,fz),(da,ry+.02,fz),'glass')
        for u0,u1,z0,z1 in ((0,.12,.14,2.12),(dw-.12,dw,.14,2.12),(.12,dw-.12,2.0,2.12),(.12,dw-.12,.14,.40),(.12,dw-.12,.90,1.02)): g.box(da+u0,da+u1,ry,ry+.045,z0,z1,paint)
        g.box(da+.12,da+dw-.12,ry+.015,ry+.03,.40,.90,paint); g.quad((da+.12,ry+.02,1.02),(da+dw-.12,ry+.02,1.02),(da+dw-.12,ry+.02,2.0),(da+.12,ry+.02,2.0),'glass'); g.box(da+.10,da+dw-.10,ry-.004,ry+.002,.17,.36,'metal|.8|.58|.26|.3|.4')
        hx=da+(.07 if door=='r' else dw-.07); g.tube([(hx,ry-.01,1.0),(hx,ry-.07,1.02),(hx,ry-.07,1.28),(hx,ry-.01,1.30)],.011,'metal|.85|.62|.28|.2|.2',8)
        g.quad((da-.2,ry+1.6,0),(da+dw+.2,ry+1.6,0),(da+dw+.2,ry+1.6,fz),(da-.2,ry+1.6,fz),'flat|.10|.06|.045|.8')
    if sign:
        nn=smat.startswith('neon'); t=text_mesh(sign,font,ssize,.006 if nn else .03,smat,.0015 if nn else .004,name='sign_'+sign.replace(' ','_')); place(t,g.T,((x0+x1)/2,-.115,fz+.26-ssize*.36)); SIGNS.append(t)
        for i in range(lamps): lampbox(g,x0+W*(i+.5)/lamps,fz+.80,grp,out=.42,power=14)
    if awn:
        d=1.05; z1=fz+.0; z0=z1-.42; m='cloth|awning.jpg|.5|.62'; n=24
        vs=[]; 
        for i in range(n+1): u=x0+.05+(W-.1)*i/n; vs+=[(u,-.13,z1),(u,-d,z0+.012*math.sin(i*1.3)),(u,-d-.01,z0-.17-.012*math.sin(i*1.3))]
        g.add(vs,[(3*i+a_,3*i+3+a_,3*i+4+a_,3*i+1+a_) for i in range(n) for a_ in (0,1)],m,[[(vs[k][0],0 if k%3==0 else (.9 if k%3==1 else 1.05)) for k in (3*i+a_,3*i+3+a_,3*i+4+a_,3*i+1+a_)] for i in range(n) for a_ in (0,1)],True)
        g.tube([(x0+.05,-d+.02,z0),(x1-.05,-d+.02,z0)],.014,'iron',8)
        for u in (x0+.08,x1-.08): g.tube([(u,-.1,z0-.35),(u,-d+.02,z0)],.010,'iron',8)
    return (x0,0,W,H-.02,.0)

def chimney(g,x,y,z,n=4,brick='brick|stock|.8|.4'):
    w=.34*n+.2; g.box(x-w/2,x+w/2,y-.28,y+.28,z,z+1.35,brick); g.box(x-w/2-.05,x+w/2+.05,y-.33,y+.33,z+1.18,z+1.27,brick); g.box(x-w/2-.03,x+w/2+.03,y-.31,y+.31,z+1.35,z+1.42,'stone')
    for i in range(n): g.push(Matrix.Translation((x-w/2+.27+i*.34,y,z+1.42))).lathe([(.13,0),(.12,.05),(.10,.10),(.095,.42),(.12,.46),(.12,.50),(.09,.52)],'flat|.34|.17|.10|.75',14).pop()
def bird(g,x,y,z,a=0): 
    g.push(Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')).lathe([(.001,.03),(.045,.05),(.055,.09),(.04,.14),(.02,.17),(.026,.19),(.02,.215),(.001,.225)],'flat|.09|.09|.11|.6',10).box(-.012,.012,.02,.16,.05,.08,'flat|.07|.07|.09|.6').pop()

def T_(p0,p1):
    a=Vector((p0[0],p0[1],0)); b=Vector((p1[0],p1[1],0)); x=(b-a).normalized(); z=Vector((0,0,1)); y=z.cross(x); m=Matrix.Identity(4)
    for i in range(3): m[i][0]=x[i]; m[i][1]=y[i]; m[i][2]=z[i]; m[i][3]=a[i]
    return m,(b-a).length

def house(name,p0,p1,floors=3,brick='brick|red|.55|.5',gh=3.35,fh=2.95,style='key',win=(.98,1.62),paint=CREAM,stone='stone',lit=.35,shops=None,plain=None,roof='parapet',depth=7,cor=1.0,bays=None,quo=False,grp='prac',pipes=(1,),strings=True,seed=0,skipwin=(),ground='shop',back=None):
    """one terrace house: shop below, sash windows above, cornice, parapet, chimneys"""
    global R; R=random.Random(hash((name,seed))%99991 if False else sum(map(ord,name))*7+seed)
    m,W=T_(p0,p1); g=Geo(); g.T=m; H=gh+floors*fh+.35; holes=[]
    n=bays or max(1,round(W/1.9)); pit=W/n; w,h=win
    for f in range(floors):
        hh=h*(1 if f==0 else .92 if f==1 else .78); z=gh+f*fh+.72
        for i in range(n):
            if (f,i) in skipwin: continue
            x=i*pit+(pit-w)/2; L=R.random()<lit
            holes.append(sash(g,x,z,w,hh,paint=paint,lit=(R.choice(WARM)+'|%.1f|%d'%(R.uniform(1.6,3.2),R.random()<.35)) if L else None,bars=R.choice((1,1,1)) if style!='six' else 2,lintel=style if style in('key','hood','stone') else 'stone',stone=stone,grp='amb' if (L and R.random()<.5) else grp))
    if shops:
        for s in shops: holes.append(shop(g,**s)[:4]+(.02,))
    elif ground=='plain':
        dz=2.35; x=W*.5-.5; holes.append((x,.16,1.0,dz,.18)); door(g,x,.16,1.0,dz)
        for xx in ([W*.5-2.1,W*.5+1.1] if W>4.6 else []): holes.append(sash(g,xx,.95,1.0,1.75,paint=paint,stone=stone,lit=None))
    g.wall(W,H,holes,brick,rev=.11)
    if strings: string(g,W,gh+.12,stone)
    cornice(g,W,H-.05,stone,cor)
    top=H+.55*cor
    g.wall(W,.75,[],brick,z0=top,y=.12); g.box(-.05,W+.05,.02,.42,top+.75,top+.84,stone)
    # sides, back and roof so that light does not leak
    for x in (0,W): g.quad((x,.0,0),(x,depth,0),(x,depth,top+.75),(x,.0,top+.75),brick)
    g.quad((W,depth,0),(0,depth,0),(0,depth,top+.75),(W,depth,top+.75),brick); g.quad((0,.42,top),(W,.42,top),(W,depth,top),(0,depth,top),'slate')
    if roof=='slope':
        g.quad((0,.5,top+.2),(W,.5,top+.2),(W,depth/2,top+2.4),(0,depth/2,top+2.4),'slate')
    if quo: quoins(g,0,0,H-.1,stone,1); quoins(g,W,0,H-.1,stone,-1)
    for s in pipes:
        if s==1: pipe(g,W-.10,0,H-.1)
        elif s==0: pipe(g,.10,0,H-.1)
    chimney(g,W*.18,depth*.45,top+(1.6 if roof=='slope' else .2),R.choice((3,4))); 
    if W>5: chimney(g,W*.85,depth*.6,top+.2,4)
    o=g.done('H_'+name); return g,W,H

def door(g,x,z,w,h,paint='paint|.10|.012|.018|.16|.15',rev=.18):
    y=rev; t=.05; f=.06; fr='paint|.45|.41|.34|.3|.2'
    g.box(x,x+f,y-.03,y+.08,z,z+h,fr); g.box(x+w-f,x+w,y-.03,y+.08,z,z+h,fr); g.box(x+f,x+w-f,y-.03,y+.08,z+h-f,z+h,fr); dz=2.02; g.box(x+f,x+w-f,y-.02,y+.07,z+dz,z+dz+.05,fr)
    g.quad((x+f,y+.02,z+dz+.05),(x+w-f,y+.02,z+dz+.05),(x+w-f,y+.02,z+h-f),(x+f,y+.02,z+h-f),'glass'); g.quad((x,y+.5,z+dz),(x+w,y+.5,z+dz),(x+w,y+.5,z+h),(x,y+.5,z+h),'dark')
    a,b=x+f,x+w-f; g.box(a,b,y+.01,y+.05,z,z+dz,paint); c=(a+b)/2
    for u0,u1 in ((a+.07,c-.035),(c+.035,b-.07)):
        for z0,z1 in ((.12,.62),(.74,1.36),(1.48,1.90)): g.box(u0,u1,y-.002,y+.02,z+z0,z+z1,paint); g.box(u0+.035,u1-.035,y-.012,y+.02,z+z0+.035,z+z1-.035,paint)
    br='metal|.88|.64|.28|.2|.25'; g.push(Matrix.Translation((c,y+.0,z+1.42))@Matrix.Rotation(math.radians(90),4,'X')).lathe([(.055,0),(.055,.012),(.03,.02),(.012,.035)],br,16).pop(); g.tube([(c-.035,y-.02,z+1.42),(c-.032,y-.035,z+1.36),(c,y-.04,z+1.335),(c+.032,y-.035,z+1.36),(c+.035,y-.02,z+1.42)],.008,br,8); g.box(c-.12,c+.12,y-.006,y+.01,z+.92,z+.975,br); g.push(Matrix.Translation((b-.06,y,z+1.02))@Matrix.Rotation(math.radians(90),4,'X')).lathe([(.018,0),(.014,.03),(.028,.045),(.032,.06),(.022,.075),(.001,.08)],br,14).pop()

# ---------------------------------------------------------------- street lamp (gas lantern on a cast post)
_LP={}
def lamp_mesh():
    if _LP: return _LP
    g=Geo(); m='iron'
    g.lathe([(.20,0),(.20,.06),(.17,.08),(.165,.34),(.18,.36),(.18,.40),(.12,.46),(.105,.52),(.12,.55),(.12,.58),(.085,.62),(.075,1.0),(.09,1.03),(.09,1.07),(.066,1.12),(.052,2.55),(.07,2.60),(.075,2.64),(.05,2.70),(.045,2.86),(.06,2.90),(.03,2.95)],m,28)
    for k in range(8): a=k*math.pi/4; g.tube([(.080*math.cos(a),.080*math.sin(a),1.12),(.062*math.cos(a),.062*math.sin(a),2.54)],.010,m,6)
    g.tube([(-.36,0,2.72),(.36,0,2.72)],.013,m,10)
    for s in (-1,1): g.push(Matrix.Translation((s*.36,0,2.72))).lathe([(.001,-.028),(.024,-.018),(.028,0),(.024,.018),(.001,.028)],m,12,cap=False).pop()
    for k in range(4):
        a=k*math.pi/2+math.pi/4; c,s=math.cos(a),math.sin(a); P=[]
        for t in np.linspace(0,1,14): r=.05+.13*math.sin(t*math.pi*.5)+.03*math.sin(t*math.pi); P.append((c*r,s*r,2.86+.16*t-.05*math.sin(t*math.pi)))
        g.tube(P,.010,m,8)
    lantern(g,3.0)
    e=Geo(); 
    for k in range(4): a=k*math.pi/2; e.push(Matrix.Translation((.035*math.cos(a),.035*math.sin(a),3.24))).lathe([(.001,0),(.014,.008),(.016,.045),(.010,.062),(.001,.066)],'emit|1|.74|.42|16',10,cap=False).pop()
    _LP['post']=g.done('lamp_post',.0025).data; o=bpy.data.objects['lamp_post']; o.hide_render=True; o.location=(0,0,-50); _LP['obj']=o
    q=e.done('lamp_mantle',0); q.hide_render=True; q.location=(0,0,-50); _LP['mantle']=q.data; return _LP
def lantern(g,z,s=1.0,m='iron'):
    """four-sided lantern: tapered glass, roof with a vent, finial"""
    b,t,h=.125*s,.215*s,.46*s; C=[(-1,-1),(1,-1),(1,1),(-1,1)]
    g.box(-b-.02,b+.02,-b-.02,b+.02,z,z+.028,m); g.lathe([(.05,z-.05),(.07,z-.02),(.09,z)],m,16)
    for (a,c) in C: g.tube([(a*b,c*b,z+.02),(a*t,c*t,z+h)],.010*s,m,8)
    for i in range(4):
        (a0,c0),(a1,c1)=C[i],C[(i+1)%4]; g.tube([(a0*t,c0*t,z+h),(a1*t,c1*t,z+h)],.012*s,m,8); g.add([(a0*b,c0*b,z+.03),(a1*b,c1*b,z+.03),(a1*t,c1*t,z+h),(a0*t,c0*t,z+h)],[(0,1,2,3)],'glass')
    e=t+.055*s; R0=[(a*e,c*e,z+h) for a,c in C]; R1=[(a*e*.98,c*e*.98,z+h+.03*s) for a,c in C]; R2=[(a*.085*s,c*.085*s,z+h+.20*s) for a,c in C]
    vs=R0+R1+R2; fs=[]
    for i in range(4): j=(i+1)%4; fs+=[(i,j,4+j,4+i),(4+i,4+j,8+j,8+i)]
    g.add(vs,fs+[(3,2,1,0)],m)
    g.lathe([(.075*s,z+h+.19*s),(.07*s,z+h+.27*s),(.11*s,z+h+.285*s),(.10*s,z+h+.31*s),(.05*s,z+h+.36*s),(.018*s,z+h+.38*s),(.018*s,z+h+.41*s),(.03*s,z+h+.43*s),(.024*s,z+h+.46*s),(.001,z+h+.50*s)],m,18)
def lamp(x,y,rot=0,power=70,col=(1,.60,.27),grp='prac',tag=None):
    L=lamp_mesh(); 
    for k,d in (('post',L['post']),('mantle',L['mantle'])):
        o=bpy.data.objects.new('lamp_%s_%s'%(k,tag or ''),d); bpy.context.scene.collection.objects.link(o); o.location=(x,y,.10); o.rotation_euler=(0,0,rot)
        if k=='post':
            md=o.modifiers.new('bev','BEVEL'); md.width=.0025; md.segments=1; md.limit_method='ANGLE'; md.angle_limit=.66
        else: o.lightgroup=grp
    light('POINT',(x,y,3.40),col,power,.035,grp,name='lamp_light'); META.setdefault('lamps',[]).append([x,y,3.40])

# ---------------------------------------------------------------- ground
_k=[(random.Random(i).uniform(.35,1.5),random.Random(i+50).uniform(0,6.283),random.Random(i+99).uniform(0,6.283)) for i in range(9)]
DIPS=[(.5,7.0,2.4,1.5,.020),(-6.2,5.6,3.6,1.1,-.013),(-9.2,2.6,1.6,3.0,-.008),(-4.4,2.6,.6,.45,.013),(4.3,1.7,1.0,1.6,.013),(2.2,-4.6,1.8,.9,.014),(-2.6,-5.4,1.2,1.0,.012),(.6,13,1.0,2.0,.012),(1.2,20,1.4,2.4,.012)]      # where the puddles stay
def hz(x,y): 
    s=0
    for i,(k,a,p) in enumerate(_k): s=s+np.sin(k*(np.cos(a)*x+np.sin(a)*y)+p)/(1+k*.7)
    s=s*.0062
    for (cx,cy,rx,ry,d) in DIPS: s=s-d*np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
    return s
def setts(cells,name='setts',seed=1):
    """cells: list of (cx,cy,ang,a,b)"""
    C=np.array(cells,np.float32); n=len(C); rng=np.random.default_rng(seed); nu,nv=7,6
    u,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv)); u=np.sign(u)*np.abs(u)**.72; v=np.sign(v)*np.abs(v)**.72; u=u.ravel(); v=v.ravel(); k=len(u)
    r=(np.abs(u)**7+np.abs(v)**7)**(1/7); prof=-.010*np.clip(r,0,1)**5-.050*np.clip((r-.93)/.10,0,1)**1.5
    a=C[:,3:4]*.5*rng.uniform(.90,1.0,(n,1)); b=C[:,4:5]*.5*rng.uniform(.90,1.0,(n,1)); an=C[:,2:3]+rng.normal(0,.035,(n,1))
    x=u[None]*a+rng.normal(0,.0022,(n,k)); y=v[None]*b+rng.normal(0,.0022,(n,k)); ca,sa=np.cos(an),np.sin(an)
    X=C[:,0:1]+x*ca-y*sa; Y=C[:,1:2]+x*sa+y*ca
    Z=hz(X,Y)+prof[None]+rng.normal(0,.0035,(n,1))+u[None]*rng.normal(0,.0035,(n,1))+v[None]*rng.normal(0,.0035,(n,1))+rng.normal(0,.0011,(n,k))
    co=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32)
    f=[]; 
    for j in range(nv-1):
        for i in range(nu-1): q=j*nu+i; f.append((q,q+1,q+nu+1,q+nu))
    f=np.array(f); F=(f[None]+(np.arange(n)*k)[:,None,None]).reshape(-1,4).astype(np.int32)
    me=bpy.data.meshes.new(name); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
    ul=me.uv_layers.new(name='UVMap'); off=rng.uniform(0,9,(n,2)); U=np.stack([x*1.1+off[:,0:1],y*1.1+off[:,1:2]],-1).reshape(-1,2).astype(np.float32); ul.data.foreach_set('uv',U[F.ravel()].ravel())
    at=me.attributes.new('rnd','FLOAT','POINT'); at.data.foreach_set('value',np.repeat(rng.random(n),k).astype(np.float32))
    me.materials.append(MAT('sett')); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def slabs(g_T,W,d0,d1,name,z=.11,seed=0,kerb=True,t0=None,t1=None,e0=.3,e1=.3):
    """pavement along a facade: flagstones plus granite kerb, local y from -d1 to -d0; t0,t1 are mitre tangents at the ends"""
    rr=random.Random(seed+len(name)); g=Geo(); g.T=g_T; rows=max(1,round((d1-d0-.16)/.62)); rh=(d1-d0-.16)/rows
    lo=lambda y:(-y*t0+.002) if t0 is not None else -e0
    hi=lambda y:W+y*t1-.002 if t1 is not None else W+e1
    def piece(xa,xb,y0,y1,zz,th,first,last,mat='slab',rag=.002):
        e=.004; a0,a1=(lo(y0),lo(y1)) if first else (xa+e,xa+e); b0,b1=(hi(y0),hi(y1)) if last else (xb-e,xb-e)
        if b0-a0<.02 and b1-a1<.02: return
        t=[rr.gauss(0,rag) for _ in range(4)]; P=[(a0,y0+e),(b0,y0+e),(b1,y1-e),(a1,y1-e)]; g.add([(x,y,zz+k) for (x,y),k in zip(P,t)]+[(x,y,zz-th) for x,y in P],[(0,1,2,3),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],mat)
    def run(y0,y1,wa,wb,th,rag):
        L=min(lo(y0),lo(y1)); H=max(hi(y0),hi(y1)); m0=max(lo(y0),lo(y1)); m1=min(hi(y0),hi(y1)); cuts=[]; x=m0+rr.uniform(.25,wb)
        while x<m1-.25: cuts.append(x); x+=rr.uniform(wa,wb)
        X=[L]+cuts+[H]
        for i in range(len(X)-1): piece(X[i],X[i+1],y0,y1,z+rr.gauss(0,.0025),th,i==0,i==len(X)-2,rag=rag)
    for r in range(rows): y1=-d0-r*rh; run(y1-rh,y1,.55,1.05,.05,.002)
    if kerb: run(-d1,-d1+.155,.8,1.2,.23,.0008)
    m=min(0,lo(0)); g.quad((lo(-d1+.05),-d1+.05,z-.02),(hi(-d1+.05),-d1+.05,z-.02),(hi(0),0.05,z-.02),(lo(0),0.05,z-.02),'grit')
    o=g.done('pave_'+name,.006,2); me=o.data; r2=np.random.default_rng(seed); val=r2.random(len(me.vertices)//8+1); rnd=np.repeat(val,8)[:len(me.vertices)].astype(np.float32); at=me.attributes.new('rnd','FLOAT','POINT'); at.data.foreach_set('value',rnd); return o
