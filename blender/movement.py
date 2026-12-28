"""The movement behind the coin. Own frame: +Z towards the viewer, x right, y up (seen from the back). z=0 is the main plate."""
import numpy as np, math, geo, parts, logo
from parts import *
from collections import defaultdict
RM=.752
B=(.300,.352); W=(.487,.082); C=(.196,-.112); TT=(.330,-.318); FO=(.182,-.436); E=(.014,-.468); PA=(-.108,-.452); A=(-.305,-.385); R=(-.302,.326)
TOP=.074; BOT=.042
class Part:
    def __init__(s,name,pivot=(0,0,0)): s.name=name; s.pivot=pivot; s.M=defaultdict(geo.Mesh)
def text_poly(font,s,size,track=0.):
    """outline of a string in font units scaled to cap height = size, origin at baseline left"""
    from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=TTFont(font); cm=f.getBestCmap(); gs=f.getGlyphSet(); k=size/f['OS/2'].sCapHeight; x=0; out=[]
    for ch in s:
        g=cm[ord(ch)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); L=[];cur=[]
        for op,a in p.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='curveTo':
                p0=np.array(cur[-1]); a1,b1,c1=map(np.array,a)
                for t in np.arange(1,9)/8: cur.append(tuple((1-t)**3*p0+3*(1-t)**2*t*a1+3*(1-t)*t*t*b1+t**3*c1))
            elif op=='qCurveTo':
                pts=[np.array(cur[-1])]+[np.array(q) for q in a]; q0=pts[0]
                for i in range(1,len(pts)-1):
                    q2=pts[i+1] if i==len(pts)-2 else (pts[i]+pts[i+1])/2
                    for t in np.arange(1,6)/5: cur.append(tuple((1-t)**2*q0+2*(1-t)*t*pts[i]+t*t*q2))
                    q0=q2
            elif op in('closePath','endPath'):
                if len(cur)>2: L.append(cur)
        P=None
        for c in L:
            q=Polygon(c).buffer(0); P=q if P is None else P.symmetric_difference(q)
        if P is not None: out.append((affinity.translate(P,x*1.,0),x,gs[g].width))
        x+=gs[g].width+track/k
    return [(affinity.scale(p,k,k,origin=(0,0)),a*k,w*k) for p,a,w in out],(x-track/k)*k
def arc_text(m,font,s,size,r,a0,z,track=.0,center=(0,0),out=True):
    """letters set on a circle, centred on angle a0; out=True reads from outside top"""
    G,L=text_poly(font,s,size,track)
    for p,x,w in G:
        u=x+w/2-L/2; sgn=-1 if out else 1; a=a0+sgn*u/r; q=affinity.translate(p,-(x+w/2),(r if out else -r)); q=affinity.rotate(q,math.degrees(a)-90 if out else math.degrees(a)+90,origin=(0,0)); q=affinity.translate(q,*center)
        for g,Rg in rings(q): cap(m,[orient(clean(P,1e-5),i==0) for i,P in enumerate(Rg)],z)
def line_text(m,font,s,size,c,ang,z,track=0.):
    G,L=text_poly(font,s,size,track)
    for p,x,w in G:
        q=affinity.translate(p,-L/2,-size/2); q=affinity.rotate(q,ang,origin=(0,0)); q=affinity.translate(q,*c)
        for g,Rg in rings(q): cap(m,[orient(clean(P,1e-5),i==0) for i,P in enumerate(Rg)],z)

def build(font):
    S=Part('mv'); M=S.M; P=[S]; mats=lambda D,top='geneva',side='sideb':(D[top],D['pol_b'],D[side])
    disc=circle((0,0),RM,280)
    # ---------- main plate with turned recesses ----------
    rec=[(A,.262,-.030),(R,.262,-.022),(E,.112,-.016),(C,.225,-.014),(TT,.168,-.010),(FO,.152,-.012),(PA,.09,-.016)]
    hol=unary_union([circle(c,r) for c,r,_ in rec]); plate(disc.difference(hol),-.02,.0,.003,M['perl'],M['pol_b'],M['sideb'],step=.018,area=2.6e-4)
    done=Point(9,9).buffer(.1)
    for c,r,z in rec:
        d=circle(c,r-.0002).difference(done.buffer(.0002)); done=done.union(circle(c,r)); 
        for g,Rg in rings(d): cap(M['perl' if r>.2 else 'turnp'],[orient(clean(dens(q,.01)),i==0) for i,q in enumerate(Rg)],z,1.2e-4)
        for g,Rg in rings(circle(c,r)): q=orient(clean(Rg[0]),True); i,a,b=offs(q,.0); wall(M['sideb'],q[::-1],q[::-1],z,-.003,-a[::-1],-b[::-1],(1,0))
    # ---------- bridges, cut from one disc by three curves ----------
    gap=.0065
    K1=LineString(spline([(-.030,.95),(-.022,.70),(.004,.52),(-.012,.34),(.030,.17),(.150,.070),(.290,-.030),(.44,-.075),(.62,-.085),(.95,-.105)]))
    K2=LineString(spline([(-.95,.055),(-.66,.025),(-.44,.018),(-.22,.022),(-.05,.045),(.045,.135)]))
    K3=LineString(spline([(-.052,-.95),(-.058,-.70),(-.050,-.58),(-.088,-.40),(-.066,-.22),(-.02,-.06),(.055,.125)]))
    cut=unary_union([k.buffer(gap,16) for k in (K1,K2,K3)]); pcs=list(disc.buffer(-.004).difference(cut).geoms)
    pick=lambda q:[g for g in pcs if g.contains(Point(q))][0]
    bar,rot,trn=pick((.5,.45)),pick((-.62,.12)),pick((.5,-.3))
    # barrel bridge: sinks for the two winding wheels
    sink=unary_union([circle(B,.236),circle(W,.129)]); bar=smooth_poly(bar,.012)
    plate(bar.difference(circle(B,.212)).difference(circle(W,.10)),BOT,TOP-.014,.002,M['turnp'],M['pol_b'],M['sideb'],area=6e-4)
    plate(bar.difference(sink),TOP-.02,TOP,.0095,*mats(M),area=5e-4)
    # rotor bridge: crescent round the rotor
    rot=smooth_poly(rot.difference(circle(R,.268)),.012); plate(rot,BOT-.03,TOP,.0095,*mats(M),area=5e-4)
    # train bridge: windows over the third and fourth wheels and the centre wheel
    def sector(c,r0,r1,a0,a1): 
        t=np.radians(np.linspace(a0,a1,60)); o=[(c[0]+r1*math.cos(q),c[1]+r1*math.sin(q)) for q in t]+[(c[0]+r0*math.cos(q),c[1]+r0*math.sin(q)) for q in t[::-1]]; return Polygon(o).buffer(0)
    win=unary_union([smooth_poly(sector(C,.052,.186,-6,128),.014),smooth_poly(sector(TT,.050,.156,-66,74),.014),smooth_poly(sector(FO,.046,.142,-152,-22),.014),smooth_poly(sector(C,.052,.186,150,232),.014)])
    trn=smooth_poly(trn.difference(circle(E,.108)).union(capsule(FO,E,.040)).difference(win).difference(cut),.010); trn=max(trn.geoms,key=lambda g:g.area) if hasattr(trn,'geoms') else trn
    plate(trn,BOT,TOP,.0095,*mats(M),area=5e-4)
    # pallet bridge, low
    pb=smooth_poly(capsule((-.200,-.600),(-.060,-.640),.040).union(capsule((-.120,-.62),PA,.030)).intersection(disc.buffer(-.01)),.01); plate(pb,.018,.046,.005,M['brushs'],M['pol_b'],M['sideb'],area=4e-4)
    # balance cock: swelling arm from the foot to the staff
    foot=smooth_poly(circle((-.575,-.175),.072).union(circle((-.500,-.110),.060)).union(circle((-.625,-.262),.052)).convex_hull.intersection(disc.buffer(-.008)),.01)
    arm=unary_union([circle(c,r) for c,r in zip(spline([(-.555,-.185),(-.495,-.215),(-.425,-.275),(-.36,-.335),A],10),np.interp(np.linspace(0,1,41),[0,.3,.7,1],[.080,.056,.040,.046]))]); cock=smooth_poly(foot.union(arm).union(circle(A,.062)),.012)
    plate(cock,BOT+.034,TOP+.030,.0095,*mats(M,'geneva2'),area=5e-4); plate(foot,-.002,BOT+.036,.003,*mats(M),area=None)
    zc=TOP+.030
    # regulator: index and swan neck
    plate(affinity.translate(affinity.rotate(circle((0,0),.050).difference(circle((0,0),.036)).union(LineString(spline([(.044,0),(.095,.004),(.140,.0)],10)).buffer(.0055,8)).difference(circle((0,0),.036)),62,origin=(0,0)),*A),zc,zc+.007,.0025,M['blue'],M['blue'],M['blue'],step=.006,area=None)
    sw=LineString(spline([(-.255,-.215),(-.215,-.170),(-.225,-.120),(-.280,-.105),(-.330,-.135),(-.352,-.185),(-.392,-.215)],12)); plate(sw.buffer(.0050,8).union(circle((-.392,-.215),.017)),zc-.001,zc+.008,.0022,M['blue'],M['blue'],M['blue'],step=.006,area=None); screw(M,(-.392,-.215),.0105,zc+.007)
    # ---------- jewels and screws ----------
    for c,r,z in ((C,.0225,TOP),(TT,.0195,TOP),(FO,.0185,TOP),(E,.0165,TOP),(PA,.013,.046),(A,.0225,zc+.002),((.043,.428),.0150,TOP),((.602,-.012),.0165,TOP)): jewel(M,c,r,z)
    for c,r,z in (((.095,.655),.021,TOP),((.655,.245),.021,TOP),((.505,.520),.0,TOP),((.655,-.235),.021,TOP),((.235,-.662),.021,TOP),((.045,-.255),.021,TOP),((-.688,.100),.019,TOP),((-.075,.655),.021,TOP),((-.060,.105),.019,TOP),((-.570,-.168),.024,zc),((-.635,-.262),.014,zc),((-.190,-.606),.016,.046),((.092,.190),.015,TOP)):
        if r: ringprof(M['pol'],c,[(r*1.34,z-.004),(r*1.34,z+.0022),(r*1.16,z+.0022),(r*1.10,z-.004)],[0,.001,.001,0],56); screw(M,c,r,z-.001)
    # chaton screws round the three big jewels
    for c,rr in ((C,.052),(TT,.046)):
        for k in range(3): a=math.radians(k*120+30); screw(M,(c[0]+rr*math.cos(a),c[1]+rr*math.sin(a)),.0062,TOP-.001,h=.004)
    # engraving
    arc_text(M['ink'],font,'PUT YOUR CASH TO WORK',.0215,.262,math.radians(96),TOP+.0004,.0062,B)
    arc_text(M['ink'],font,'EARN INTEREST EVERY DAY',.0168,.7165,math.radians(133),TOP+.0004,.0068)
    arc_text(M['ink'],font,'WITHDRAW AT ANY TIME',.0190,.7120,math.radians(-44),TOP+.0004,.0060,out=False)
    # ---------- going train ----------
    def wheel(name,c,N,rt,rr,z,nsp=5,wsp=.018,hub=.034,h=.013,rim=.022,pin=None,top='turn',tw=.06):
        p=Part(name,(c[0],c[1],0)); D=p.M; bl=gear(N,rt,rr).difference(spokes(rr-rim,hub,nsp,wsp,.006,tw)); plate(bl,z,z+h,.0028,D[top],D['pol_b'],D['sideb'],step=.006,area=1.6e-4)
        plate(circle((0,0),hub*.62),z+h-.001,z+h+.010,.003,D['turn'],D['pol_b'],D['sideb'],step=.004,area=None); ringprof(D['pol'],(0,0),[(.0085,z),(.0085,TOP-.004),(.004,TOP+.0005),(.0002,TOP+.0008)],[0,.002,.001,0],24)
        if pin: plate(gear(pin[0],pin[1],pin[1]*.66,tip=.42,root=.7),z-.028,z+h+.018,.0015,D['turn'],D['pol_b'],D['sideb'],step=.004,area=None)
        P.append(p); return p
    wheel('w_center',C,84,.2045,.1925,.022,5,.022,.040,pin=(12,.034)); wheel('w_third',TT,72,.1500,.1390,.006,5,.018,.034,pin=(10,.028)); wheel('w_fourth',FO,70,.1380,.1275,.020,5,.017,.032,pin=(10,.026))
    p=Part('w_escape',(E[0],E[1],0)); P.append(p); plate(escape(20,.0945,.066).difference(spokes(.056,.021,4,.010,.004)),.014,.024,.002,p.M['blue'],p.M['blue'],p.M['blue'],step=.005,area=None); plate(circle((0,0),.017),.023,.032,.003,p.M['turn'],p.M['pol_b'],p.M['sideb'],step=.004,area=None); ringprof(p.M['pol'],(0,0),[(.007,0),(.007,TOP-.004),(.0002,TOP+.0006)],[0,.002,0],20)
    # pallet fork with two ruby stones
    p=Part('pallet',(PA[0],PA[1],0)); P.append(p); a=math.atan2(A[1]-PA[1],A[0]-PA[0]); ax=lambda u,v:(u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a))
    fk=unary_union([capsule((0,0),ax(.115,0),.0075),circle((0,0),.018),LineString([ax(.110,-.017),ax(.130,-.016),ax(.146,-.012)]).buffer(.0045,8),LineString([ax(.110,.017),ax(.130,.016),ax(.146,.012)]).buffer(.0045,8),capsule(ax(.110,-.017),ax(.110,.017),.006),LineString(spline([ax(-.045,.066),ax(-.018,.040),(0,0),ax(-.018,-.040),ax(-.045,-.066)],8)).buffer(.0085,8)]); plate(smooth_poly(fk,.002),.026,.036,.002,p.M['brushs'],p.M['pol_b'],p.M['sideb'],step=.005,area=None)
    for s in (1,-1): c=ax(-.056,s*.070); plate(affinity.translate(affinity.rotate(box(-.012,-.005,.012,.005),math.degrees(a)+s*52,origin=(0,0)),*c),.020,.038,.001,p.M['ruby'],p.M['ruby'],p.M['ruby'],step=.006,area=None)
    # ---------- balance ----------
    p=Part('balance',(A[0],A[1],0)); P.append(p); D=p.M; z=.034
    bal=circle((0,0),.226,200).difference(circle((0,0),.200,200)).union(affinity.rotate(LineString([(-.21,0),(.21,0)]).buffer(.0095,8).union(circle((0,0),.030)),18,origin=(0,0))); plate(bal,z,z+.022,.004,D['turn'],D['pol_b'],D['sideb'],step=.007,area=3e-4)
    for k in range(16):
        a=2*np.pi*(k+.5)/16+math.radians(18); q=geo.Mesh(); geo.revolve(q,[(.0002,.0),(.0085,.0),(.0085,.016),(.0060,.0195),(.0002,.0195)][::1],[0,.001,.002,.002,0],12,2); v,f,n=q.get(); 
        A3=np.array([[0,0,-1],[0,1,0],[1,0,0]]).T; c,s=math.cos(a),math.sin(a); Rz=np.array([[c,-s,0],[s,c,0],[0,0,1]]); Q=Rz@A3; D['gold'].add(v@Q.T+np.array([c*.224,s*.224,z+.011]),f,n@Q.T)
    ringprof(D['pol'],(0,0),[(.030,z+.021),(.030,z+.030),(.012,z+.032),(.0075,z+.034),(.0075,TOP+.026),(.003,TOP+.031),(.0002,TOP+.0315)],[0,.003,.002,.002,.002,.001,0],32); plate(circle((0,0),.028),.018,.026,.002,D['pol_b'],D['pol_b'],D['sideb'],step=.004,area=None); plate(affinity.translate(circle((0,0),.0062),.020*math.cos(math.radians(200)),.020*math.sin(math.radians(200))),.012,.027,.001,D['ruby'],D['ruby'],D['ruby'],step=.003,area=None)
    # ---------- winding: ratchet and crown ----------
    p=Part('ratchet',(B[0],B[1],0)); P.append(p); D=p.M; z=TOP-.013; plate(gear(96,.2145,.2035,tip=.4,root=.66).difference(circle((0,0),.030)),z,z+.0165,.0035,D['snail'],D['pol_b'],D['sideb'],step=.006,area=2e-4); zz=z+.0165
    ringprof(D['pol'],(0,0),[(.062,zz-.002),(.062,zz+.004),(.050,zz+.004),(.046,zz-.002)],[0,.0015,.0015,0],72); plate(circle((0,0),.0455),zz-.006,zz+.003,.002,D['turn'],D['pol_b'],D['sideb'],step=.004,area=None); screw(D,(0,0),.030,zz+.003,40,h=.011)
    for k in range(3): a=math.radians(90+k*120); screw(D,(.130*math.cos(a),.130*math.sin(a)),.0135,zz-.002,h=.006)
    p=Part('crown',(W[0],W[1],0)); P.append(p); D=p.M; plate(gear(52,.1185,.1080,tip=.4,root=.66).difference(circle((0,0),.040)),z,z+.0165,.0032,D['snail'],D['pol_b'],D['sideb'],step=.006,area=2e-4); plate(circle((0,0),.0395),z,zz+.004,.003,D['turn'],D['pol_b'],D['sideb'],step=.004,area=None); screw(D,(0,0),.024,zz+.004,15,h=.009)
    # ---------- micro rotor: heavy half blued, the porcupine rides upright ----------
    p=Part('rotor',(R[0],R[1],0)); P.append(p); D=p.M; z=.030; Ro=.254; Ri=.182
    lower=box(-1,-1,1,.006); heavy=smooth_poly(circle((0,0),Ro,240).difference(circle((0,0),Ri-.004,200)).intersection(lower),.005); web=smooth_poly(circle((0,0),Ri,200).union(circle((0,0),Ro,240).intersection(lower)),.004)
    plate(web,z,z+.014,.003,D['sunb'],D['pol_b'],D['sideb'],area=4e-4); plate(heavy,z+.012,z+.050,.0065,D['flinb'],D['blue'],D['blue'],area=4e-4)
    ringprof(D['blue'],(0,0),[(Ro-.012,z+.049),(Ro-.012,z+.0525),(Ro-.017,z+.0525),(Ro-.017,z+.049)],[0,.001,.001,0],240) if False else None
    plate(circle((0,0),Ri,200).difference(circle((0,0),Ri-.013,200)).intersection(box(-1,.010,1,1)),z+.012,z+.021,.0022,D['pol_b'],D['pol_b'],D['sideb'],step=.008,area=None)
    for Q,J in logo.porcupine(width=.236,cx=.006,cy=.066,step=.10): geo.chisel(D['blue'],Q,J,z+.0135,.005,.62,step=.0024,bev=.0008)
    jewel(D,(0,-.070),.0165,z+.0145)
    for a in (-60,60): screw(D,(.112*math.sin(math.radians(a)),-.112*math.cos(math.radians(a))),.011,z+.013,h=.007)
    # ---------- hairspring: blued ribbon, twelve turns; the browser breathes it by radius ----------
    p=Part('spring',(A[0],A[1],0)); P.append(p); n=1150; t=np.linspace(0,1,n); th=t*2*np.pi*11.6+.6; r=.036+(.150-.036)*t; w=.00115; z0,z1=.0600,.0705
    cs=np.stack([np.cos(th),np.sin(th)],1); q=geo.Mesh(); up=np.tile([0,0,1.],(n,1)); er=np.concatenate([cs,np.zeros((n,1))],1)
    pt=lambda k,zz: np.concatenate([cs*(r+k*w)[:,None],np.full((n,1),zz)],1)
    geo.strip(q,pt(1,z0),pt(1,z1),er,er,False); geo.strip(q,pt(1,z1),pt(-1,z1),up,up,False); geo.strip(q,pt(-1,z1),pt(-1,z0),-er,-er,False); v,f,nn=q.get(); p.M['spring'].add(v,f,nn)
    ringprof(M['pol'],(A[0]+.150*math.cos(th[-1]),A[1]+.150*math.sin(th[-1])),[(.0085,.056),(.0085,.080),(.0002,.080)],[0,.0015,0],24)
    # ---------- day ring ----------
    p=Part('days',(0,0,0)); P.append(p); D=p.M; zi,zo=.080,.094; q=geo.Mesh(); geo.revolve(q,[(.872,.070),(.872,zo),(.768,zi),(.768,.060)],[0,.003,.004,0],400,4); v,f,n=q.get(); D['dayb'].add(v,f,n)
    slope=lambda r: zi+(zo-zi)*(r-.768)/(.872-.768)+.0006
    T=geo.Mesh()
    for k,d in enumerate(('MON','TUE','WED','THU','FRI','SAT','SUN')): arc_text(T,font,d,.0400,.800,math.pi/2-k*2*math.pi/7,0,.0080)
    for k in range(364):
        a=math.pi/2-(k+.5)*2*math.pi/364; big=k%52==25; r0=.852 if not big else .846; w=.0011 if not big else .0022; c,s=math.cos(a),math.sin(a); t=np.array([-s,c])*w; o=np.array([c,s]); q4=np.array([o*r0-t,o*.863-t,o*.863+t,o*r0+t]); T.add(np.concatenate([q4,np.zeros((4,1))],1),[[0,1,2],[0,2,3]],np.tile([0,0,1.],(4,1)))
    v,f,n=T.get(); v[:,2]=np.array([slope(q) for q in np.hypot(v[:,0],v[:,1])]); D['print'].add(v,f,n)
    # fixed index over the ring, twelve o'clock
    ix=Polygon([(-.0165,.884),(.0165,.884),(0,.846)]).buffer(.002,4); plate(ix,.096,.104,.002,M['redix'],M['redix'],M['redix'],step=.006,area=None)
    # floor under the day ring, so nothing shows through the gap
    q=geo.Mesh(); geo.revolve(q,[(.8975,.112),(.8860,.104),(.8860,.066),(.8600,.066)],[0,.002,.003,0],360,3); v,f,n=q.get(); M['pol_b'].add(v,f,n)
    # inner wall between ring and movement
    ringprof(M['pol'],(0,0),[(.768,.058),(.756,.058),(.7535,.050),(.7535,-.01)],[0,.002,.001,0],320)
    return P
