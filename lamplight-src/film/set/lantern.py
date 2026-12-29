# the lantern: a street lamp that is a slot machine. Origin on top of the stone pedestal, front looks to -y
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() and os.path.exists(globals().get('__file__','')) else os.path.expanduser('~/claude-blend/assets/re_lamplight')
sys.path.insert(0,HERE)
import kit; from kit import *
AX=.632; RR=.249; DW=.188; DG=.012                  # axis of the drums, radius, width of one, gap
BZ,TZ=.262,1.000                                    # bottom and top of the glass
BW,BD,TW,TD=.600,.486,.752,.604                     # body: width and depth, bottom and top
wd=lambda z:(BW+(TW-BW)*(z-BZ)/(TZ-BZ),BD+(TD-BD)*(z-BZ)/(TZ-BZ))
I,B,S_,R_='L_iron','L_brass','L_steel','L_red'
def rrect(w,d,rc,k=5):
    P=[]
    for cx,cy,a0 in ((w/2-rc,d/2-rc,0),(-w/2+rc,d/2-rc,90),(-w/2+rc,-d/2+rc,180),(w/2-rc,-d/2+rc,270)):
        for i in range(k+1): a=math.radians(a0+90*i/k); P.append((cx+rc*math.cos(a),cy+rc*math.sin(a)))
    return P
def loft(g,rings,mat,k=5,smooth=True,cap=(False,False),sub=1):
    """rings: (w,d,z,corner radius) bottom to top"""
    vs=[]; fs=[]; n=4*(k+1)*sub
    def ringp(r):
        P=rrect(r[0],r[1],r[3],k)
        if sub==1: return P
        Q=[]
        for i in range(len(P)): a,b=P[i],P[(i+1)%len(P)]; Q+=[(a[0]+(b[0]-a[0])*j/sub,a[1]+(b[1]-a[1])*j/sub) for j in range(sub)]
        return Q
    for r in rings: vs+=[(x,y,r[2]) for x,y in ringp(r)]
    for i in range(len(rings)-1):
        for j in range(n): j2=(j+1)%n; fs.append((i*n+j,i*n+j2,(i+1)*n+j2,(i+1)*n+j))
    g.add(vs,fs,mat,None,smooth)
    if cap[0]: g.add(vs[:n],[tuple(range(n))[::-1]],mat)
    if cap[1]: g.add(vs[-n:],[tuple(range(n))],mat)
def mould(g,w,d,prof,mat,rc=.012,**k): loft(g,[(w+2*o,d+2*o,z,max(.002,rc+o)) for o,z in prof],mat,**k)
def ball(g,p,r,mat,seg=16,sz=1.0):
    n=max(6,seg//2); g.push(Matrix.Translation(p)).lathe([(max(1e-5,r*math.sin(math.pi*i/n)),-r*sz*math.cos(math.pi*i/n)) for i in range(n+1)],mat,seg,cap=False).pop()
def rivet(g,p,nrm,r,mat,slot=False):
    q=Vector(nrm).to_track_quat('Z','Y').to_matrix().to_4x4(); g.push(Matrix.Translation(p)@q).lathe([(r,0),(r*.96,r*.28),(r*.72,r*.55),(r*.35,r*.70),(1e-5,r*.74)],mat,14,cap=False).pop()
def frame_T(side,z0=BZ):
    """matrix of a glass face: x to the right as seen from outside, y inward, z up along the tilted face"""
    tw=(TW-BW)/2; td=(TD-BD)/2; h=TZ-BZ; out={'f':(0,-1),'b':(0,1),'r':(1,0),'l':(-1,0)}[side]; half=(BD/2 if side in 'fb' else BW/2); tilt=(td if side in 'fb' else tw)
    up=Vector((out[0]*tilt,out[1]*tilt,h)).normalized(); x=Vector((-out[1],out[0],0)); y=up.cross(x); M=Matrix.Identity(4); o=(out[0]*half,out[1]*half,z0)
    for i in range(3): M[i][0]=x[i]; M[i][1]=y[i]; M[i][2]=up[i]; M[i][3]=o[i]
    return M,math.hypot(tilt,h)
def shape(name,loops,depth,bevel,mat,T,res=1):
    """flat cast piece with holes: loops of 2D points, first one is the outline; stands in the xz plane of T"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2; cu.bevel_depth=bevel; cu.bevel_resolution=res
    for L in loops:
        sp=cu.splines.new('POLY'); sp.points.add(len(L)-1); sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,L): p.co=(x,y,0,1)
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    return me,T@Matrix.Rotation(math.pi/2,4,'X')
def put(g,mm,mat):
    me,M=mm; T=g.T.copy(); g.T=T@M; g.add([tuple(v.co) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],mat); g.T=T
def arc(cx,cy,r,a0,a1,n,ry=None): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+(ry or r)*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def leafs(g,n,r0,z0,h,mat,out=.05,wid=.075,a0=0):
    """acanthus-like cast leaves round a neck"""
    U,V=13,9
    for k in range(n):
        a=a0+2*math.pi*k/n; vs=[]
        for i in range(U):
            t=i/(U-1); lob=.70+.30*abs(math.cos(t*math.pi*3.6)); w=wid*math.sin(math.pi*min(1,.16+t*.84)**.72)**.8*lob*(1-.25*t)
            r=r0(t)+out*t**2.6; z=z0+h*(t-.18*t**5)
            for j in range(V):
                v=j/(V-1)*2-1; rib=.006*math.cos(v*math.pi*2.5)*(1-t*.5)+.007*(1-abs(v))**2; rr=r+.004+rib-.012*v*v; x=v*w/2; vs.append((rr*math.cos(a)-x*math.sin(a),rr*math.sin(a)+x*math.cos(a),z-.006*v*v))
        F=[(i*V+j,i*V+j+1,(i+1)*V+j+1,(i+1)*V+j) for i in range(U-1) for j in range(V-1)]; g.add(vs,F,mat,None,True)
        # back side, a little inside, so the leaf has a body
        vb=[(x*(1-.006/max(.05,math.hypot(x,y))),y*(1-.006/max(.05,math.hypot(x,y))),z-.001) for x,y,z in vs]; g.add(vb,[f[::-1] for f in F],mat,None,True)
def volute(g,p0,p1,mat,r=.0085,turns=1.35,flat=1.7):
    """cast scroll in a vertical plane from the neck to a corner"""
    p0,p1=Vector(p0),Vector(p1); h=Vector((p1.x-p0.x,p1.y-p0.y,0)); L=h.length; h.normalize(); H=p1.z-p0.z; P=[]
    for i in range(16): t=i/15; P.append(p0+h*(L*(t**1.6))+Vector((0,0,H*(1-(1-t)**1.7))))
    P2=P; c=p0+h*(.050)+Vector((0,0,-.004)); S=[c+h*(math.cos(a)*q)+Vector((0,0,math.sin(a)*q)) for a,q in [(math.pi+ -a_*1.0,.012+.030*(1-a_/(turns*2*math.pi))) for a_ in np.linspace(turns*2*math.pi,0,26)]]
    sec=[(r*flat*.6*math.cos(q),r*math.sin(q)) for q in np.linspace(0,2*math.pi,9)[:-1]]
    g.sweep(sec,P2,mat,scale=[1.25-.35*i/15 for i in range(16)]); g.sweep(sec,S,mat,scale=[.6+.5*i/25 for i in range(26)]); ball(g,tuple(c),.010,mat,12)
def gear(n,r0,r1,phase=0,slant=.35):
    P=[]
    for i in range(n): a=2*math.pi*i/n+phase; s=2*math.pi/n; P+=[(r0*math.cos(a),r0*math.sin(a)),(r1*math.cos(a+s*slant),r1*math.sin(a+s*slant)),(r1*math.cos(a+s*(slant+.22)),r1*math.sin(a+s*(slant+.22))),(r0*math.cos(a+s*.92),r0*math.sin(a+s*.92))]
    return P
def word(g,txt,font,size,depth,mat,M,align='CENTER',space=1.0,bev=.0012):
    t=text_mesh(txt,font,size,depth,'L_iron',bev,align,'w',space,4); T=g.T.copy(); g.T=T@M@Matrix.Rotation(math.pi/2,4,'X'); g.add([tuple(v.co) for v in t.data.vertices],[tuple(p.vertices) for p in t.data.polygons],mat); g.T=T; bpy.data.objects.remove(t)
RX=Matrix.Rotation(math.pi/2,4,'Y')                  # lathe axis z -> x
def on_axis(x): return Matrix.Translation((x,0,AX))@RX
def base():
    g=Geo()
    g.lathe([(.262,0),(.262,.012),(.256,.018),(.236,.020),(.232,.028),(.214,.034),(.170,.040),(.122,.052),(.098,.068),(.090,.084),(.094,.094),(.106,.098),(.110,.106),(.104,.114),(.092,.118),(.086,.130),(.092,.150),(.112,.172),(.146,.190),(.180,.200)],I,96)
    for k in range(8): a=2*math.pi*(k+.5)/8; g.push(Matrix.Translation((.240*math.cos(a),.240*math.sin(a),.018))@Matrix.Rotation(a,4,'Z')); g.lathe([(.015,0),(.015,.002),(.0125,.003),(.0125,.011),(.0105,.0125),(1e-5,.0125)],S_,6,smooth=False); g.pop()
    leafs(g,8,lambda t:.088+.030*t*t,.060,.128,I,out=.070,wid=.082)
    leafs(g,8,lambda t:.120-.022*t,.034,.060,I,out=.030,wid=.070,a0=math.pi/8)
    n=40
    for k in range(n): a=2*math.pi*k/n; ball(g,(.108*math.cos(a),.108*math.sin(a),.106),.0062,B,10)
    for sx in(-1,1):
        for sy in(-1,1): volute(g,(sx*.085,sy*.070,.118),(sx*.262,sy*.212,.196),I)
    # tray under the glass
    mould(g,.560,.446,[(-.10,.196),(.0,.196),(.012,.200),(.016,.206),(.016,.212),(.030,.216),(.036,.224),(.036,.246),(.030,.252),(.022,.254),(.022,.262),(.012,.266),(-.02,.266),(-.02,.240),(-.10,.236)],I,rc=.014,sub=3)
    loft(g,[(.46,.35,.236,.02),(.02,.02,.2361,.005)],I,sub=2)
    for s in(-1,1):
        for i in range(-9,10):
            if s>0 or abs(i)>5: ball(g,(i*.0315,s*(.223+.0365),.235),.0052,B,8)
        for i in range(-7,8): ball(g,(s*(.280+.0365),i*.0315,.235),.0052,B,8)
    # standards that carry the shaft
    for s in(-1,1):
        x=s*.316
        me=shape('st',[[(-.10,.0),(.10,.0),(.075,.10),(.040,.24),(.036,.345),(.046,.370)]+arc(0,AX-.240,.050,-15,195,12)+[(-.046,.370),(-.036,.345),(-.040,.24),(-.075,.10)],arc(0,.075,.042,0,360,16)[:-1],arc(0,.19,.020,0,360,12,.045)[:-1]],.010,.0016,I,Matrix.Translation((x,0,.240))@Matrix.Rotation(math.pi/2,4,'Z')); put(g,me,I)
        g.push(on_axis(x)); g.lathe([(.030,-.011),(.033,-.009),(.033,.009),(.030,.011)],B,28); g.pop()
    word(g,'LAMPLIGHT','kanit-700',.037,.006,B,Matrix.Translation((0,-.2600,.2215)),space=1.30); return g.done('base',0)
def reels():
    """drums: rims, spokes, shaft; the picture skins are separate"""
    out=[]; X=[(i-1)*(DW+DG) for i in range(3)]
    for i,x in enumerate(X):
        g=Geo(); g.push(Matrix.Translation((x,0,0)))       # turns round its own axis: origin on the axis
        g.push(RX); h=DW/2
        for s in(-1,1):
            z=lambda q:s*(h-q); p=[(RR-.020,z(.010)),(RR-.020,z(.0)),(RR+.002,z(.0)),(RR+.0065,z(.002)),(RR+.0065,z(.0075)),(RR+.002,z(.0095)),(RR-.001,z(.0095))]; g.lathe(p if s<0 else p[::-1],B,96,cap=False)
            n=48
            for k in range(n): a=2*math.pi*k/n; ball(g,((RR+.0062)*math.cos(a),(RR+.0062)*math.sin(a),z(.0048)),.0030,B,6)
        for s in(-1,1):
            zc=s*(h-.004); me=[arc(0,0,RR-.016,0,360,72)[:-1]]
            for k in range(6):
                a0=k*60+7; a1=k*60+53; me.append(arc(0,0,RR-.036,a0,a1,10)+arc(0,0,.056,a1-7,a0+7,5))
            g.push(Matrix.Translation((0,0,zc))@Matrix.Rotation(-math.pi/2,4,'X')); put(g,shape('sp',me,.004,.0010,I,Matrix.Identity(4)),I); g.pop()
            g.lathe([(.040,zc-.006),(.040,zc+.006),(.030,zc+.010*s),(.018,zc+.014*s)] if s>0 else [(.018,zc-.014),(.030,zc-.010),(.040,zc-.006),(.040,zc+.006)],B,28,cap=False)
        g.pop(); g.pop(); out.append(g.done('drum%d'%i,0))
        k=Geo(); k.push(Matrix.Translation((x,0,0))); n=120; h2=h-.0085; vs=[]; uv=[]; F=[]
        for j in range(n+1):
            a=2*math.pi*j/n; vs+=[(-h2,-RR*math.cos(a),RR*math.sin(a)),(h2,-RR*math.cos(a),RR*math.sin(a))]
        for j in range(n): F.append((2*j,2*j+1,2*j+3,2*j+2)); uv.append([(0,j/n),(1,j/n),(1,(j+1)/n),(0,(j+1)/n)])
        k.add(vs,F,'L_skin',uv,True); k.pop(); out.append(k.done('skin%d'%i,0))
    g=Geo(); g.push(on_axis(0)); g.lathe([(.0125,-.352),(.0125,.352)],S_,24)
    for s in(-1,1):
        for z0,r in((.331,.022),(.341,.018)): g.lathe([(r,s*z0-.004),(r,s*z0+.004)],B,6 if r<.02 else 24,smooth=False)
    g.pop(); out.append(g.done('shaft',0))
    b=Geo(); b.push(on_axis(0)); b.lathe([(.013+.030*max(0,1-(t/11-1)**2)**.6,-.100+.200*t/22) for t in range(23)],'L_glow',48,cap=False); b.pop(); out.append(b.done('mantle',0)); return out
def cage():
    g=Geo()
    for sx in(-1,1):
        for sy in(-1,1):
            b=Vector((sx*(BW/2-.006),sy*(BD/2-.006),BZ-.002)); t=Vector((sx*(TW/2-.006),sy*(TD/2-.006),TZ+.004)); n=5; sec=[]
            for q in range(36): a=2*math.pi*q/36; r=.0135*(1+.16*math.cos(a*6)); sec.append((r*math.cos(a),r*math.sin(a)))
            g.sweep(sec,[b.lerp(t,i/n) for i in range(n+1)],I); d=(t-b).normalized(); q=d.to_track_quat('Z','Y').to_matrix().to_4x4()
            for f,k in((.0,1.0),(.055,.8),(.5,.92),(.945,.8),(1.0,1.0)):
                g.push(Matrix.Translation(b.lerp(t,f))@q); g.lathe([(.013*k,-.017*k),(.021*k,-.014*k),(.0235*k,-.007*k),(.0205*k,-.002*k),(.0255*k,.002*k),(.0255*k,.007*k),(.020*k,.012*k),(.013*k,.017*k)],B if f==.5 else I,28,cap=False); g.pop()
    # rails of the faces, mullions, arches
    for side in 'fbrl':
        M,H=frame_T(side); w0=(BW if side in 'fb' else BD); w1=(TW if side in 'fb' else TD); T=g.T; g.T=M; W=lambda z:w0+(w1-w0)*z/H
        for z0,z1 in((.0,.020),(H-.022,H)): g.add([(-W(z0)/2+.01,-.004,z0),(W(z0)/2-.01,-.004,z0),(W(z1)/2-.01,-.004,z1),(-W(z1)/2+.01,-.004,z1),(-W(z0)/2+.01,.012,z0),(W(z0)/2-.01,.012,z0),(W(z1)/2-.01,.012,z1),(-W(z1)/2+.01,.012,z1)],[(0,1,2,3),(4,5,1,0),(3,2,6,7),(5,4,7,6)],I)
        if side in 'fb':
            K=lambda z:(DW+DG)/2*(W(z)/W((AX-BZ)/1.0))
            for s in(-1,1): g.sweep([(.0050,-.0040),(.0050,.0040),(.0022,.0085),(-.0022,.0085),(-.0050,.0040),(-.0050,-.0040)],[(s*K(z),-.002,z) for z in np.linspace(.01,H-.01,6)],B,smooth=False); [rivet(g,(s*K(z),-.0095,z),(0,-1,0),.0062,B) for z in(.030,H*.5,H-.112)]
            # three arches over the drums
            zt=H-.018; hh=.104; holes=[]; C=[(-W(zt)/2-K(zt)+.012)/2-.0,0,(W(zt)/2+K(zt)-.012)/2]; wa=[(W(zt)/2-K(zt)-.040)/2,K(zt)-.016,(W(zt)/2-K(zt)-.040)/2]
            top=[(-W(zt)/2+.012,zt),(W(zt)/2-.012,zt),(W(zt-hh)/2-.012,zt-hh)]; bot=[]
            for c,q in zip(C[::-1],wa[::-1]): bot+=[(c+q,zt-hh)]+arc(c,zt-hh,q,0,180,18,hh*.74)[1:-1]+[(c-q,zt-hh)]
            out=top+bot+[(-W(zt-hh)/2+.012,zt-hh)]
            for c0 in((C[0]+C[1])/2,(C[1]+C[2])/2): holes.append(arc(c0,zt-.024,.010,0,360,14)[:-1]); holes.append([(c0,zt-.044),(c0+.0075,zt-.058),(c0,zt-.078),(c0-.0075,zt-.058)])
            put(g,shape('ar',[out]+holes,.006,.0014,I,Matrix.Translation((0,-.003,0))),I)
            for c in C: g.push(Matrix.Translation((c,-.008,zt-.013))); ball(g,(0,0,0),.0075,B,12); g.pop()
            # low pierced rail
            z0=.018; h2=.044; ol=[(-W(z0)/2+.012,z0),(W(z0)/2-.012,z0),(W(z0+h2)/2-.012,z0+h2),(-W(z0+h2)/2+.012,z0+h2)]; ho=[]
            m=21; pw=(W(z0)-.05)/m
            for i in range(m): c=(i-(m-1)/2)*pw; ho.append(arc(c,z0+.022,pw*.34,0,360,12,.0135)[:-1])
            put(g,shape('lr',[ol]+ho,.005,.0011,I,Matrix.Translation((0,-.003,0))),I)
        else:
            g.sweep([(.0050,-.0040),(.0050,.0040),(.0022,.0085),(-.0022,.0085),(-.0050,.0040),(-.0050,-.0040)],[(0,-.002,z) for z in np.linspace(.01,H-.01,6)],B,smooth=False)
            zc=(AX-BZ)*1.0+.0; g.sweep([(.0045,-.0040),(.0045,.0040),(.0020,.0080),(-.0020,.0080),(-.0045,.0040),(-.0045,-.0040)],[(x,-.002,zc) for x in np.linspace(-W(zc)/2+.01,W(zc)/2-.01,4)],B,smooth=False)
            put(g,shape('ro',[arc(0,zc,.050,0,360,40)[:-1]]+[arc(.024*math.cos(a),zc+.024*math.sin(a),.0145,0,360,16)[:-1] for a in (math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)],.008,.0016,B,Matrix.Translation((0,-.006,0))),B); rivet(g,(0,-.011,zc),(0,-1,0),.010,B)
            for zq in((.020,.080),(H-.082,H-.020)): put(g,shape('sr',[[(-W(zq[0])/2+.012,zq[0]),(W(zq[0])/2-.012,zq[0]),(W(zq[1])/2-.012,zq[1]),(-W(zq[1])/2+.012,zq[1])]]+[arc((i-3)*.066,(zq[0]+zq[1])/2,.022,0,360,18)[:-1] for i in range(7)],.005,.0012,I,Matrix.Translation((0,-.003,0))),I)
        g.T=T
    # pointers of the pay line, one each side, on the front and on the back
    for sy in(-1,1):
        for sx in(-1,1):
            w,d=wd(AX); y=sy*(d/2+.010); x=sx*(w/2-.026); T=g.T; g.T=Matrix.Translation((x,y,AX))@(Matrix.Rotation(math.pi,4,'Z') if sy>0 else Matrix.Identity(4)); s=sx*(-1 if sy>0 else 1)
            put(g,shape('po',[[(s*.020,-.026),(s*.020,.026),(-s*.034,0)][::1 if s>0 else -1]],.010,.0030,R_,Matrix.Identity(4),3),R_); rivet(g,(s*.006,-.008,0),(0,-1,0),.0050,B); g.T=T
    # frame on top of the glass
    mould(g,TW,TD,[(-.03,.984),(.004,.984),(.010,.990),(.012,1.000),(.026,1.004),(.030,1.012),(.030,1.034),(.036,1.038),(.050,1.042),(.058,1.050),(.058,1.058),(.040,1.062),(-.03,1.062),(-.03,1.020)],I,rc=.014,sub=3)
    for s in(-1,1):
        for i in range(-13,14): ball(g,(i*.0285,s*(TD/2+.0305),1.023),.0050,B,8)
        for i in range(-10,11): ball(g,(s*(TW/2+.0305),i*.0285,1.023),.0050,B,8)
    c=g.done('cage',0)
    q=Geo()
    for side in 'fbrl':
        M,H=frame_T(side); w0=(BW if side in 'fb' else BD); w1=(TW if side in 'fb' else TD); q.T=M; q.quad((-w0/2+.01,.004,.005),(w0/2-.01,.004,.005),(w1/2-.01,.004,H-.005),(-w1/2+.01,.004,H-.005),'L_glass',[(0,0),(w0,0),(w0/2+w1/2,H),(w0/2-w1/2,H)])
    return [c,q.done('glass',0)]
def roof():
    g=Geo(); EW,ED=TW+.150,TD+.150; pr=[]
    for i in range(17):
        t=i/16; k=(1-t)**1.55; pr.append((.170+(EW-.170)*k,.170+(ED-.170)*k,1.066+.268*(t**.92)+.010*math.sin(math.pi*t),.012+.004*t))
    loft(g,[(EW-.12,ED-.12,1.058,.012),(EW-.012,ED-.012,1.052,.016),(EW,ED,1.050,.018),(EW+.004,ED+.004,1.056,.018),(EW,ED,1.064,.018)]+pr,I,sub=8)
    loft(g,[(.10,.10,1.075,.01),(EW-.12,ED-.12,1.058,.012)],'L_inner',sub=6)
    # hips and seams
    for sx in(-1,1):
        for sy in(-1,1):
            P=[(sx*(w/2-.006),sy*(d/2-.006),z+.002) for w,d,z,_ in pr]; g.tube(P,.0095,I,10); ball(g,(sx*(EW/2-.004),sy*(ED/2-.004),1.074),.020,B,20); g.push(Matrix.Translation((sx*(EW/2-.004),sy*(ED/2-.004),1.088))).lathe([(.010,0),(.007,.008),(.012,.016),(.0125,.024),(.006,.034),(.0025,.050),(1e-5,.062)],B,16,cap=False).pop()
    for u in(-.5,0,.5):
        for s in(-1,1):
            g.tube([(u*(w-.03),s*(d/2+.0006),z) for w,d,z,_ in pr],.0042,I,8); g.tube([(s*(w/2+.0006),u*(d-.03),z) for w,d,z,_ in pr],.0042,I,8)
    # palmettes along the eaves
    def palm(p,out,k=1.0):
        a=math.atan2(out[1],out[0]); T=g.T; g.T=T@Matrix.Translation(p)@Matrix.Rotation(a-math.pi/2+math.pi,4,'Z')@Matrix.Scale(k,4)
        for q,l in((0,.050),(34,.043),(-34,.043),(66,.034),(-66,.034)):
            g.push(Matrix.Rotation(math.radians(q),4,'Y')@Matrix.Translation((0,0,l*.55))@Matrix.Diagonal((.30,.17,1,1))); g.lathe([(1e-5,-l*.5),(l*.20,-l*.36),(l*.40,-l*.05),(l*.48,l*.18),(l*.34,l*.40),(1e-5,l*.5)],I,14,cap=False); g.pop()
        ball(g,(0,-.004,.006),.010,B,12); [g.tube([(s*.010,0,.0),(s*.030,0,-.002),(s*.040,0,.008),(s*.034,0,.017),(s*.026,0,.013)],.0046,I,8) for s in(-1,1)]; g.T=T
    for s in(-1,1):
        for x in(-.27,0,.27): palm((x,s*(ED/2-.004),1.066),(0,s),1.0 if x else 1.25)
        for y in(-.18,.18): palm((s*(EW/2-.004),y,1.066),(s,0))
    # vent
    g.lathe([(.120,1.318),(.124,1.326),(.112,1.334),(.098,1.338),(.092,1.346)],I,48,cap=False)
    n=14
    for k in range(n):
        a=2*math.pi*k/n; g.push(Matrix.Rotation(a,4,'Z')@Matrix.Translation((.088,0,0))); g.box(-.006,.006,-.0095,.0095,1.344,1.420,I); g.pop()
    g.lathe([(.070,1.344),(.070,1.420)],'L_glow',32,cap=False)
    g.lathe([(.090,1.416),(.100,1.420),(.112,1.418),(.128,1.410),(.130,1.416),(.120,1.426),(.090,1.442),(.060,1.462),(.046,1.474),(.042,1.484)],I,64,cap=False)
    for k in range(16): a=2*math.pi*k/16; ball(g,(.127*math.cos(a),.127*math.sin(a),1.408),.0085,I,10)
    g.lathe([(.040,1.480),(.046,1.486),(.046,1.492),(.030,1.498),(.020,1.506),(.017,1.516),(.024,1.522),(.036,1.532),(.0415,1.546),(.040,1.560),(.030,1.572),(.018,1.580),(.013,1.588),(.016,1.594),(.011,1.602),(.0065,1.622),(.003,1.650),(1e-5,1.664)],B,40,cap=False)
    return g.done('roof',0)
LX=.470                                               # the lever turns here
def lever():
    """gear box on the side stays, arm turns round x at (LX,0,AX)"""
    g=Geo(); w,d=wd(AX); x0=w/2-.004
    g.push(on_axis(0)); g.lathe([(.082,x0),(.082,x0+.007),(.076,x0+.010),(.070,x0+.011),(.064,x0+.020),(.060,x0+.040),(.066,x0+.046),(.066,x0+.052),(.046,x0+.058),(.038,x0+.062),(.034,x0+.072),(.034,LX-.036),(.044,LX-.032),(.044,LX-.026)],I,56); g.lathe([(.022,LX-.030),(.022,LX+.030)],S_,24)
    for k in range(8): a=2*math.pi*k/8; rivet(g,(.0735*math.cos(a),.0735*math.sin(a),x0+.0100),(0,0,1),.0052,B)
    T=g.T; g.T=T@Matrix.Translation((0,0,LX-.058))@Matrix.Rotation(-math.pi/2,4,'X'); put(g,shape('rt',[gear(30,.074,.085)]+[arc(.052*math.cos(a),.052*math.sin(a),.0135,0,360,16)[:-1] for a in [k*math.pi/4 for k in range(8)]],.009,.0011,B,Matrix.Identity(4)),B); g.T=T; g.pop()
    # brace below, pawl on top
    for s in(-1,1): g.tube([(x0+.004,s*.030,AX-.170),(x0+.030,s*.026,AX-.120),(LX-.052,s*.012,AX-.052),(LX-.040,s*.006,AX-.030)],.0085,I,10)
    g.push(Matrix.Translation((x0,0,AX-.185))@RX).lathe([(.050,0),(.050,.006),(.040,.010),(.020,.014)],I,28).pop()
    g.push(Matrix.Translation((LX-.058,.062,AX+.082))@Matrix.Rotation(.5,4,'X')); g.box(-.0045,.0045,-.009,.009,-.034,.030,S_); g.pop(); rivet(g,(LX-.052,.074,AX+.104),(1,0,0),.0070,B); g.tube([(LX-.060,.074,AX+.104),(x0+.040,.060,AX+.080),(x0+.015,.045,AX+.055)],.0062,I,8)
    a=Geo(); a.push(Matrix.Rotation(math.pi/2,4,'Y')).lathe([(.040,-.016),(.044,-.012),(.044,.012),(.040,.016),(.024,.018),(.022,.024),(1e-5,.026)],S_,40).pop()
    for k in range(6): q=2*math.pi*k/6; rivet(a,(.0165,.032*math.cos(q),.032*math.sin(q)),(1,0,0),.0045,B)
    P=[Vector(p) for p in ((0,0,.030),(.003,0,.09),(.014,0,.17),(.036,0,.26),(.056,0,.35),(.064,0,.425))]; Q=[]
    for i in range(len(P)-1):
        for k in range(5):
            t=k/5; p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]; Q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    Q.append(P[-1]); a.tube(Q,.0140,S_,22)
    a.push(Matrix.Translation(P[0])).lathe([(.024,-.012),(.024,.010),(.019,.022),(.0155,.028)],S_,24,cap=False).pop()
    a.push(Matrix.Translation(P[-1])@(P[-1]-P[-2]).to_track_quat('Z','Y').to_matrix().to_4x4()).lathe([(.0150,-.055),(.020,-.050),(.020,-.043),(.0162,-.038),(.0162,-.010),(.023,-.004),(.028,.003),(.028,.010)],B,28,cap=False).pop()
    ball(a,tuple(P[-1]+Vector((.003,0,.060))),.062,R_,56); return [g.done('bracket',0),a.done('arm',0)]
def plate():
    """enamel plate under the lever: what to do"""
    g=Geo(); return None
def pedestal():
    g=Geo(); g.lathe([(.86,-1.18),(.86,-1.05),(.82,-1.03),(.62,-1.01),(.62,-.88),(.58,-.84),(.47,-.80),(.455,-.23),(.50,-.18),(.56,-.15),(.58,-.10),(.58,-.04),(.572,-.022),(.55,-.006),(.52,0),(.40,.0),(.262,.0),(.24,-.002)],'stone',128,cap=False); return g.done('pedestal_top',0)
def make():
    P={'base':base()}; r=reels(); P.update({o.name:o for o in r}); c=cage(); P.update({o.name:o for o in c}); P['roof']=roof(); l=lever(); P.update({o.name:o for o in l}); P['pedestal_top']=pedestal()
    for k,o in P.items():
        if k.startswith(('drum','skin')): o.location=(0,0,AX)
        if k=='arm': o.location=(LX,0,AX)
    return P
# ---------------------------------------------------------------- materials for Cycles
def l_paint(name,c=(.0125,.0135,.0130),rough=.24):
    """thick gloss paint on cast iron: runs, casting texture, bare edges, rain"""
    s=N(name); p=s.n('TexCoord').outputs['Object']; n1=s.noise(7,5,.6,vec=p); n2=s.noise(70,4,.6,vec=p); n3=s.noise(260,2,.5,vec=p); pt=s.n('NewGeometry').outputs['Pointiness']
    ed=s.math('MULTIPLY',s.maprange(pt,.53,.62,0,1),s.maprange(s.noise(30,5,.7,vec=p),.44,.60,0,1),clamp=True)
    col=s.mix(ed,s.mix(s.maprange(n1,.45,.75,0,.6),c,(c[0]*1.9,c[1]*1.5,c[2]*1.3)),(.16,.125,.095)); n=s.bump(n1,.010,.18); n=s.bump(n2,.0016,.35,n); n=s.bump(n3,.0005,.25,n)
    s.bs(col=col,metal=s.math('MULTIPLY',ed,.75),rough=s.fmix(ed,s.fmix(n1,rough*.75,rough*1.45),.40),nor=n,spec=.55); return s.m
def l_brass(name,c=(.80,.52,.20),rough=.20):
    s=N(name); p=s.n('TexCoord').outputs['Object']; n1=s.noise(14,5,.6,vec=p); n2=s.noise(180,2,.5,vec=p); ao=s.n('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.012
    d=s.math('ADD',s.maprange(n1,.45,.72,0,.45),s.maprange(ao.outputs['AO'],.35,.95,.75,0),clamp=True); s.bs(col=s.mix(d,c,(c[0]*.26,c[1]*.19,c[2]*.12)),metal=1,rough=s.fmix(d,rough,.48),nor=s.bump(n2,.0003,.3)); return s.m
def l_simple(name,c,rough,metal=0,coat=0): s=N(name); s.bs(col=c,rough=rough,metal=metal,coat=coat); return s.m
def l_skin(name,file='g_velvet-sevens.jpg',e=2.4,col=0,off=0.0):
    """one third of the picture, four pictures round the drum"""
    s=N(name); u=s.n('UVMap',uv_map='UVMap'); mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(1/3,4,1); mp.inputs['Location'].default_value=(col/3,.5+off,0); s.l(u.outputs[0],mp.inputs[0]); c=s.img(file,mp.outputs[0]); s.bs(col=(.03,.03,.03),rough=.12,emit=c,es=e); return s.m
def l_glass(name): return kit.m_glass(name,.97,.03)
kit.DEFS.update(L_iron=lambda n:l_paint(n),L_brass=lambda n:l_brass(n),L_steel=lambda n:l_simple(n,(.62,.62,.64),.20,1),L_red=lambda n:l_simple(n,(.42,.006,.012),.16,0,1),L_glass=l_glass,L_skin=lambda n,*a:l_skin(n),L_inner=lambda n:l_simple(n,(.55,.50,.42),.6),L_glow=lambda n:kit.m_emit(n,1,.72,.36,6))
if __name__=='__main__':
    import time
    a=sys.argv; mode=a[1]; W=int(a[2]); spp=int(a[3]); out=a[4]; bpy.ops.wm.read_factory_settings(use_empty=True); kit._M.clear(); sc=bpy.context.scene
    for i,f in enumerate((0,1,2)): pass
    P=make(); tri=0; em_=bpy.data.objects.new('turn',None); sc.collection.objects.link(em_); em_.rotation_euler=(0,0,math.radians(-24 if len(a)<8 else float(a[7])))
    for o in P.values():
        if o.name!='pedestal_top': o.parent=em_
    P['arm'].rotation_euler=(math.radians(8),0,0)
    for i in range(3): P['skin%d'%i].data.materials.clear(); P['skin%d'%i].data.materials.append(l_skin('sk%d'%i,col=i))
    for k,o in P.items(): o.data.calc_loop_triangles(); n=len(o.data.loop_triangles); tri+=n; print('%-14s %7d tris %7d verts'%(k,n,len(o.data.vertices)))
    print('total',tri)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; env=a[5] if len(a)>5 else None
    if env and os.path.exists(env):
        t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(env); t.image.colorspace_settings.name='Linear Rec.709'; nt.links.new(t.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=float(a[6]) if len(a)>6 else 1
    else:
        nt.nodes['Background'].inputs[0].default_value=(.05,.045,.09,1); nt.nodes['Background'].inputs[1].default_value=.6
        def al(loc,c,p,s,t=(0,0,.6)): l=bpy.data.lights.new('a','AREA'); l.energy=p; l.color=c; l.size=s; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
        al((-3,-2.4,2.2),(1,.72,.45),60,.9); al((3.2,1.6,1.8),(1,.35,.55),40,.5); al((2.4,-2.6,3.0),(.5,.65,1),30,1.2); al((-1.5,3,2),(1,.6,.3),50,.3)
    c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co
    V={'front':((-.44,-2.61,.74),(0,0,.78),36),'close':((.62,-1.05,1.22),(.18,-.2,.98),30),'side':((2.2,-1.0,.9),(0,0,.78),36),'low':((-.62,-.95,.30),(0,-.1,.42),40),'top':((-1.2,-1.6,1.75),(0,0,1.2),34)}
    sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8; sc.cycles.transparent_max_bounces=12; sc.cycles.caustics_reflective=False; sc.cycles.caustics_refractive=False; sc.cycles.sample_clamp_indirect=6
    sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=1.0; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92
    for m in mode.split(','):
        p,t,f=V[m]; co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.angle=math.radians(f); c.clip_start=.01; sc.render.resolution_x=W; sc.render.resolution_y=int(W*1.05) if m in('front','side') else int(W*.8); t0=time.time(); sc.render.filepath=os.path.join(out,'l_%s.jpg'%m); bpy.ops.render.render(write_still=True); print(m,'%.1f'%(time.time()-t0))
