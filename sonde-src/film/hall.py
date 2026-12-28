# the hall: an old turbine house, now full of servers. x across, y along the axis, z up, mm
from fx import *
import racks, bed, random
HX=13000; Y0,Y1=-9000,54000; BAY=9000; SILL,SPR,WR=10400,16400,2750; HZ=21500
AIS=2350
def mats():
    # brick under old white paint, soot in the upper part
    m,g,o=new('brick'); c=g('ShaderNodeTexCoord',out=3); gx=g('ShaderNodeSeparateXYZ',{0:c}); ge=g('ShaderNodeNewGeometry',out=1); nx=g.m('ABSOLUTE',(g('ShaderNodeSeparateXYZ',{0:ge}),0)); hor=g('ShaderNodeMix',{0:g.m('GREATER_THAN',nx,.5),2:(gx,0),3:(gx,1)},data_type='FLOAT'); v=g('ShaderNodeCombineXYZ',{0:hor,1:(gx,2)})
    b=g('ShaderNodeTexBrick',{'Vector':v,'Scale':1.0,'Mortar Size':.055,'Mortar Smooth':.4,'Brick Width':2.4,'Row Height':.75,'Color1':(.40,.38,.35,1),'Color2':(.50,.48,.44,1),'Mortar':(.30,.29,.27,1)})
    s=tex(g,'smudge',c,3200); q=tex(g,'grime',c,7000); t=g.mix(g.m('MULTIPLY',q,.75),g.mix(g.ramp(s,.3,.75),b,(.58,.56,.52)),(.085,.080,.075)); h=g.m('ADD',g.m('MULTIPLY',(b,1),-1.),g.m('MULTIPLY',s,.6)); bm=g('ShaderNodeBump',{'Height':h,'Strength':.6,'Distance':.12}); p=g('ShaderNodeBsdfPrincipled',{'Base Color':t,'Roughness':.82,'Normal':bm}); g.put(o,'Surface',p)
    # sealed concrete: quiet clouds, saw-cut joints, tyre scuffs, a worn painted line along the racks
    m,g,o=new('floor'); c=g('ShaderNodeTexCoord',out=3); a=tex(g,'concrete',c,6100); a2=tex(g,'concrete',c,1450,.8); a3=tex(g,'concrete',c,410,.3); sp=g('ShaderNodeSeparateColor',{0:a}); s2=g('ShaderNodeSeparateColor',{0:a2}); s3=g('ShaderNodeSeparateColor',{0:a3}); sc=tex(g,'scratch',c,1500,.5); sc2=tex(g,'scratch',c,5200,.15); du=tex(g,'dust',c,1900,.2); sm=tex(g,'smudge',c,2600)
    xy=g('ShaderNodeSeparateXYZ',{0:c}); jo=None
    for k,per in((0,23.5),(1,30.)): w=g.m('PINGPONG',(xy,k),per/2); w=g.m('MINIMUM',w,g.m('SUBTRACT',per/2,w)) if k else w; e=g.ramp(w,.025,.055,1.,0.); jo=e if jo is None else g.m('MAXIMUM',jo,e)
    tone=g.m('ADD',g.m('MULTIPLY',(sp,0),.45),g.m('ADD',g.m('MULTIPLY',(s2,0),.30),g.m('MULTIPLY',(s3,0),.25))); col=g.mix(g.ramp(tone,.25,.78),(.062,.060,.057),(.150,.147,.140))
    tyre=g.m('MULTIPLY',g.ramp(g.m('ABSOLUTE',g.m('SUBTRACT',g.m('ABSOLUTE',g.m('ADD',(xy,0),g.m('MULTIPLY',g.m('SINE',g.m('MULTIPLY',(xy,1),.021)),1.4))),6.1)),.25,.62,1.,0.),g.ramp((s2,1),.35,.75)); col=g.mix(g.m('MULTIPLY',tyre,.42),col,(.022,.022,.022))
    ln=g.m('ABSOLUTE',g.m('SUBTRACT',g.m('ABSOLUTE',(xy,0)),19.6)); line=g.m('MULTIPLY',g.ramp(ln,.36,.40,1.,0.),g.ramp(g.m('ADD',(s3,1),g.m('MULTIPLY',(sc2,0),-.6)),.36,.50)); col=g.mix(g.m('MULTIPLY',line,.85),col,(.42,.40,.35))
    col=g.mix(jo,col,(.020,.019,.018)); col=g.mix(g.m('MULTIPLY',du,.30),col,(.24,.23,.215))
    ro=g.m('ADD',g.ramp((sp,1),.20,.85,.13,.25),g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',sm,.5),.22),g.m('ADD',g.m('MULTIPLY',sc,.16),g.m('ADD',g.m('MULTIPLY',sc2,.20),g.m('ADD',g.m('MULTIPLY',du,.20),g.m('MULTIPLY',line,.22)))))); h=g.m('SUBTRACT',g.m('ADD',g.m('MULTIPLY',(sp,2),.35),g.m('MULTIPLY',(s2,2),.30)),g.m('ADD',g.m('MULTIPLY',jo,1.3),g.m('MULTIPLY',sc,.08))); bm=g('ShaderNodeBump',{'Height':h,'Strength':.16,'Distance':.05}); p=g('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':g.m('MAXIMUM',ro,.08),'Normal':bm,'Specular IOR Level':.55}); g.put(o,'Surface',p)
    surf('girder',(.055,.060,.062),.55,smudge=.12,dust=.7,scr=.4,tile=2400,var=.2); surf('roof',(.050,.050,.052),.8,smudge=.1,tile=5000,var=.25); surf('muntin',(.030,.032,.034),.5,dust=.5,tile=900)
    # the sky behind old wired glass
    m,g,o=new('sky'); c=g('ShaderNodeTexCoord',out=3); n=g('ShaderNodeTexNoise',{'Vector':c,'Scale':.012,'Detail':5.,'Roughness':.55}); n2=tex(g,'smudge',c,2600); k=g('ShaderNodeValue'); k.outputs[0].default_value=1.; k.label='SKY'; cc=g('ShaderNodeRGB'); cc.outputs[0].default_value=(.32,.52,1.,1); cc.label='SKYC'; xy=g('ShaderNodeSeparateXYZ',{0:c}); wn=g('ShaderNodeTexWhiteNoise',{'Vector':g('ShaderNodeCombineXYZ',{0:g.m('FLOOR',g.m('DIVIDE',(xy,0),11.)),1:g.m('FLOOR',g.m('DIVIDE',(xy,1),5.)),2:g.m('FLOOR',g.m('DIVIDE',g.m('SUBTRACT',(xy,2),6.),9.))})},noise_dimensions='3D'); pn=g.m('ADD',.80,g.m('MULTIPLY',(wn,0),.34)); e=g('ShaderNodeEmission',{'Color':cc,'Strength':g.m('MULTIPLY',pn,g.m('MULTIPLY',k,g.m('MULTIPLY',g.ramp((n,0),.25,.75,.35,1.5),g.ramp(n2,.1,.9,.55,1.25))))}); g.put(o,'Surface',e); SKY.update(k=k,c=cc); m.cycles.emission_sampling='NONE'
SKY={}
def arch(cy,n=18): return [(cy-WR,SILL),(cy+WR,SILL),(cy+WR,SPR)]+[(cy+WR*math.cos(math.pi*i/n),SPR+WR*math.sin(math.pi*i/n)) for i in range(1,n)]+[(cy-WR,SPR)]
BW,BS,BP=8800,6000,12200                                    # the great window at the far end: half width, sill, spring line
def big(n=40): return [(-BW,BS),(BW,BS),(BW,BP)]+[(BW*math.cos(math.pi*i/n),BP+BW*math.sin(math.pi*i/n)) for i in range(1,n)]+[(-BW,BP)]
def bigbars():
    G=Group('bigbars')
    for i in range(1,16):
        x=-BW+2*BW*i/16; zt=BP+math.sqrt(max(0,BW*BW-x*x)); w=260 if i%4==0 else 70; G.add(box(w,90 if w<100 else 260,zt-BS,0,1,(x,Y1,(BS+zt)/2)),'muntin')
    z=BS+900; j=0
    while z<BP+BW-150: hw=BW if z<BP else math.sqrt(max(0,BW*BW-(z-BP)**2)); G.add(box(2*hw,80,190 if j%4==3 else 60,0,1,(0,Y1,z)),'muntin'); z+=900; j+=1
    G.build(); G=Group('bigsky'); bm=bmesh.new(); vs=[bm.verts.new((x*U,(Y1+900)*U,z*U)) for x,z in((-BW-300,BS-300),(BW+300,BS-300),(BW+300,BP+BW+300),(-BW-300,BP+BW+300))]; bm.faces.new(vs); G.add(bm,'sky'); q=G.build(); skyray(q)
def skyray(o):
    o.visible_shadow=False; o.visible_volume_scatter=False; o.visible_diffuse=False
def shell(closed=()):
    G=Group('walls'); bays=list(range(0,6))
    for sx in(1,-1):
        for k in bays:
            cy=k*BAY; op=arch(cy); lo=[rr(BAY,HZ,1,cy,HZ/2,1),op]
            if (sx,k) in closed: G.add(box(200,2*WR+300,SPR+WR-SILL+300,0,1,(sx*(HX+470),cy,(SILL+SPR+WR)/2)),'brick')
            bm=plate(lo,620,0,1,'YZ',(0,0,0)); G.add(bm,'brick',Matrix.Translation((-(HX)*U,0,0)) if sx==-1 else Matrix.Translation((HX*U,0,0))@Matrix.Scale(-1,4,(1,0,0)))
            G.add(box(560,1300,HZ-900,18,1,(sx*(HX-240),cy+BAY/2,(HZ-900)/2)),'brick'); G.add(box(760,1560,420,20,1,(sx*(HX-300),cy+BAY/2,HZ-1000)),'brick'); G.add(box(700,1500,900,20,1,(sx*(HX-280),cy+BAY/2,450)),'brick')
            G.add(box(300,2*WR+500,260,16,1,(sx*(HX-120),cy,SILL-130)),'brick')
    G.add(plate([rr(2*HX+1400,HZ+4000,1,0,HZ/2,1),big()],700,0,1,'XZ',(0,Y1,0)),'brick'); G.add(box(2*HX+1400,600,HZ+4000,0,1,(0,Y0,HZ/2)),'brick'); G.build(angle=30)
    # crane runway: riveted girders on both sides
    G=Group('runway')
    for sx in(1,-1):
        x=sx*(HX-900); L=Y1-Y0; cy=(Y0+Y1)/2; G.add(box(420,L,40,4,1,(x,cy,9250)),'girder'); G.add(box(420,L,40,4,1,(x,cy,8350)),'girder'); G.add(box(30,L,900,2,1,(x,cy,8800)),'girder'); G.add(box(90,L,120,6,1,(x,cy,9330)),'girder')
        for k in range(int(L/1500)): G.add(box(400,24,860,2,1,(x,Y0+750+k*1500,8800)),'girder')
        for k in bays: G.add(box(900,360,700,10,1,(sx*(HX-600),k*BAY+BAY/2,8000)),'girder')
    G.build(angle=30)
    # roof trusses and deck
    G=Group('truss'); n=12; W=HX-200; za,zb=HZ-600,HZ+3400
    def rod(a,b,w,h=None):
        a,b=Vector(a),Vector(b); d=b-a; M=Matrix.Translation((a+b)/2*U)@d.to_track_quat('Y','Z').to_matrix().to_4x4(); G.add(box(w,d.length,h or w,0,1),'girder',M)
    top=lambda x: zb-(zb-za-1500)*abs(x)/W
    rod((-W,0,za),(W,0,za),180,240)
    for s in(1,-1): rod((0,0,top(0)),(s*W,0,top(W)),180,240)
    X=[-W+2*W*i/n for i in range(n+1)]
    for i,x in enumerate(X):
        rod((x,0,za),(x,0,top(x)),110)
        if i<n: a,b=(X[i],X[i+1]) if X[i]<0 else (X[i+1],X[i]); rod((a,0,za) if True else 0,(b,0,top(b)),100)
    t=G.build(angle=30); c=move([t],coll('trussc'))
    for k in range(12): inst(c,(0,k*BAY/2,0))
    G=Group('deck')
    for s in(1,-1):
        for k in range(9): x=s*W*(k+.5)/9; G.add(box(150,Y1-Y0,200,0,1,(x,(Y0+Y1)/2,top(x)+230)),'girder')
        a=math.atan2(zb-za-1500,W); G.add(box(W/math.cos(a)+300,Y1-Y0,60,0,1),'roof',Matrix.Translation(Vector((s*W/2,(Y0+Y1)/2,(top(0)+top(W))/2+420))*U)@Matrix.Rotation(s*a,4,'Y'))
    G.build(angle=30)
    # window bars
    G=Group('bars')
    for i in range(1,12): 
        y=-WR+2*WR*i/12; zt=SPR+math.sqrt(max(0,WR*WR-y*y)); w=70 if i%4==0 else 34; G.add(box(60,w,zt-SILL,0,1,(0,y,(SILL+zt)/2)),'muntin')
    z=SILL+520; j=0
    while z<SPR+WR-100: hw=WR if z<SPR else math.sqrt(max(0,WR*WR-(z-SPR)**2)); G.add(box(54,2*hw,72 if j%4==3 else 32,0,1,(0,0,z)),'muntin'); z+=520; j+=1
    b=G.build(); c=move([b],coll('barsc'))
    G=Group('skyc'); bm=bmesh.new(); vs=[bm.verts.new((0,y*U,zz*U)) for y,zz in((-WR-200,SILL-200),(WR+200,SILL-200),(WR+200,SPR+WR+200),(-WR-200,SPR+WR+200))]; bm.faces.new(vs); G.add(bm,'sky'); s=G.build(); skyray(s); sc=move([s],coll('skycc')); bigbars()
    for sx in(1,-1):
        for k in bays:
            if (sx,k) in closed: continue
            inst(c,(sx*(HX+150),k*BAY,0)); e=inst(sc,(sx*(HX+700),k*BAY,0))
    G=Group('ground'); bm=bmesh.new(); vs=[bm.verts.new((x*U,y*U,0)) for x,y in((-HX-300,Y0-300),(HX+300,Y0-300),(HX+300,Y1+300),(-HX-300,Y1+300))]; bm.faces.new(vs); G.add(bm,'floor'); G.build()
def overhead(L=6000):
    """what hangs above a row: ladder with bundles, orange fibre duct with corrugated drops, busway with whips. Runs along local X, aisle side is -Y"""
    rnd=random.Random(9); G=Group('over'); z=2420
    for y in(180,640): G.add(box(L,34,96,3,1,(0,y,z)),'busway')
    for k in range(int(L/300)): G.add(box(28,440,24,2,1,(-L/2+150+k*300,410,z-24)),'busway')
    for k in range(26):
        y=210+rnd.random()*400; r=rnd.choice([4,5,6,8]); zz=z-8+r+rnd.random()*34; ph=rnd.random()*6; G.add(tube([(-L/2+L*i/26,y+18*math.sin(ph+i*.5)+rnd.gauss(0,5),zz+3*math.sin(i+ph)) for i in range(27)],r,7),rnd.choice(['cblack','cblack','cgrey','cblue','cblue','corange']))
    # fibre duct
    y=-20; z2=2560
    for s in(-1,1): G.add(box(L,4,96,1,1,(0,y+s*76,z2)),'yellow')
    G.add(box(L,152,4,1,1,(0,y,z2-46)),'yellow')
    for k in range(5): G.add(box(60,172,112,3,1,(-L/2+600+k*1200,y,z2)),'yellow')
    for k in range(5):
        x=-L/2+380+k*1200+rnd.uniform(-80,80); P=[(x,y-60,z2-30),(x,y-120,z2-60),(x+rnd.uniform(-20,20),y-135,z2-180),(x+rnd.uniform(-60,60),y-60,z2-340),(x+rnd.uniform(-70,70),y+40,z2-480)]; q=racks.cat(P,16); rings=[]
        bm=tube(q,19,14); G.add(bm,'yellow')
        for i in range(1,len(q)-1): 
            a,b=Vector(q[i-1]),Vector(q[i+1]); G.add(lathe([(18,-1.6),(22.5,-1.0),(22.5,1.0),(18,1.6)],14,'Z',(0,0,0),False),'yellow',Matrix.Translation(Vector(q[i])*U)@(b-a).to_track_quat('Z','Y').to_matrix().to_4x4())
    # busway
    y=-330; z3=2760; G.add(box(L,92,18,2,1,(0,y,z3+50)),'busway'); G.add(box(L,92,18,2,1,(0,y,z3-50)),'busway'); G.add(box(L,30,96,2,1,(0,y,z3)),'busway')
    for k in range(4):
        x=-L/2+900+k*1400+rnd.uniform(-120,120); G.add(box(240,118,170,6,2,(x,y,z3-140)),'busway'); G.add(box(60,8,60,3,1,(x,y-62,z3-150)),'graphite')
        for j in range(2):
            s=rnd.uniform(-1,1); P=[(x-60+j*120,y,z3-225),(x-60+j*120+s*20,y+10,z3-330),(x+s*160,y+90,z3-470-rnd.random()*120),(x+s*240,y+230,z3-430),(x+s*220,y+400,z3-560),(x+s*200,y+440,z3-690)]; G.add(tube(racks.cat(P,8),9.5,10),'cblack')
    for x in range(int(-L/2)+300,int(L/2),1350):
        for yy in(-330,180,640): G.add(cyl(5,1100,.5,8,'Z',(x,yy,z+640)),'steel')
        G.add(box(41,1200,41,2,1,(x,160,z+1150)),'busway')
    G.add(box(L,120,120,6,1,(0,420,z+1260)),'girder'); return move([G.build(angle=50)],coll('overc'))
def rows(variants=6,nrow=7,seed=1,skip=()):
    racks.kit(); V=[racks.make(100+i) for i in range(variants)]; ov=overhead(); rnd=random.Random(seed); P=[]
    for sx in(1,-1):
        for ri,x0 in enumerate((AIS,AIS+3300,AIS+5300)):
            for g in range(nrow):
                y0=-3000+g*7600
                for i in range(10):
                    face=sx if ri!=1 else sx
                    rz=math.pi/2 if sx==-1 else -math.pi/2
                    if ri==2: rz+=math.pi
                    x=sx*(x0+(1000 if ri==2 else 0)); y=y0+300+i*606; c=V[rnd.randrange(variants)]; dx=rnd.uniform(-3,3)
                    if ri or (sx,g,i) not in skip: inst(c,(x+dx,y,0),rz)
                    if ri==0: P.append((sx,y))
                if ri<2: inst(ov,(sx*x0,y0+300+5*606-300,0),math.pi/2 if sx==-1 else -math.pi/2)
    return P
def haze(dens=.0019,g_=.62,col=(.93,.95,1.)):
    m,g,o=new('haze'); p=g('ShaderNodeVolumeScatter',{'Color':(*col,1),'Density':dens,'Anisotropy':g_}); g.nt.links.new(p.outputs[0],o.inputs['Volume']); G=Group('hazebox'); G.add(box(2*HX-40,Y1-Y0-900,HZ+1500,0,1,(0,(Y0+Y1)/2,(HZ+1500)/2+4)),'haze'); q=G.build(); q.visible_shadow=False if False else True; return q

def skylight(w=900,col=(.42,.60,1.),closed=(),wbig=5200):
    """soft light of the sky through every window"""
    L=[]
    for sx in(1,-1):
        for k in range(6):
            if (sx,k) in closed: continue
            L.append(area((sx*(HX-660),k*BAY,(SILL+SPR+WR)/2),(sx*(HX-5000),k*BAY,(SILL+SPR+WR)/2-1400),(2*WR,SPR+WR-SILL),w,col))
    L.append(area((0,Y1-800,(BS+BP+BW)/2),(0,Y1-9000,(BS+BP+BW)/2-1500),(2*BW,BP+BW-BS),wbig,col)); return L

def props():
    """things people leave behind: slippers by the bed, a step ladder, a crash cart, a coil of cable, a fire extinguisher"""
    rnd=random.Random(4); surf('ladder',(.62,.60,.55),.42,smudge=.1,dust=.4,scr=.5); surf('red',(.34,.018,.012),.28,smudge=.08,scr=.4,dust=.3)
    G=Group('ladder'); 
    for s in(-1,1):
        for f in(0,1): G.add(tube([(s*(250+(0 if f else 40)),(-520 if not f else 520),0),(s*190,-20 if not f else 20,2150)],15,12),'ladder')
        G.add(box(8,560,10,2,1,(s*225,0,1000)),'ladder')
    for k in range(7): z=260+k*285; t=z/2150; G.add(box(2*(290-100*t),85,26,3,2,(0,-520*(1-t)-20*t,z)),'ladder')
    G.add(box(430,170,40,8,2,(0,0,2165)),'ladder'); o=G.build(); o.location=(1650*U,20500*U,0); o.rotation_euler=(0,0,.5)
    G=Group('cart'); 
    for z in(160,640,980): G.add(box(620,480,26,6,2,(0,0,z)),'graphite')
    for sx in(-1,1):
        for sy in(-1,1): G.add(tube([(sx*285,sy*215,90),(sx*285,sy*215,1010)],14,12),'steel'); G.add(cyl(48,26,5,20,'X',(sx*285,sy*215,48)),'rubber')
    G.add(box(430,26,270,8,3,(0,60,1230)),'blackface'); G.add(box(60,40,130,4,2,(0,80,1050)),'graphite'); G.add(box(400,150,22,5,2,(0,-110,1004)),'graphite'); G.add(box(300,240,90,6,2,(-60,0,700)),'blade')
    for k in range(5): G.add(tube(racks.cat([(80+rnd.random()*60,-150+rnd.random()*200,660),(140+rnd.random()*40,-250,560+rnd.random()*60),(60+rnd.random()*120,-262,380+rnd.random()*120),(-40+rnd.random()*80,-240,560)],8),4,8),rnd.choice(['cblue','cblack','cgrey']))
    o=G.build(); o.location=(-1500*U,26800*U,0); o.rotation_euler=(0,0,-.35)
    G=Group('coil'); 
    for k in range(9): r=150+rnd.uniform(-14,14); ph=rnd.random()*6; G.add(tube([(math.cos(a)*r+rnd.uniform(-3,3),math.sin(a)*r+rnd.uniform(-3,3),6+k*9+4*math.sin(a+ph)) for a in [2*math.pi*i/40 for i in range(40)]],5.2,8,True),'cblack')
    G.add(tube(racks.cat([(150,0,8),(230,-160,6),(420,-190,6),(560,-60,6),(760,-90,6)],12),5.2,8),'cblack'); o=G.build(); o.location=(-1780*U,7900*U,0)
    G=Group('ext'); G.add(lathe([(0,0),(70,0),(76,8),(76,420),(60,470),(26,492),(26,520),(0,520)],40,'Z',(0,0,0),False),'red'); G.add(box(70,26,40,5,2,(20,0,545)),'graphite'); G.add(tube(racks.cat([(30,0,535),(95,0,520),(104,0,380),(98,0,160)],8),9,10),'rubber'); o=G.build(); o.location=(2130*U,8300*U,0)
    G=Group('slip')
    for x,y,a in((-40,-20,8),(75,10,-14)):
        M=tr(x,y,0)@rot(a,'Z'); G.add(box(94,262,16,8,3,(0,0,8)),'slipper',M); bm=bmesh.new(); R={}; n=20; m=12
        for i in range(n+1):
            t=math.pi*i/n
            for j in range(m+1): q=j/m; w=48-9*q**2.4; hh=62-34*q**1.6; R[i,j]=bm.verts.new((math.cos(t)*w*U,(-10+134*q)*U,(12+math.sin(t)**.8*hh)*U))
        for i in range(n):
            for j in range(m): bm.faces.new((R[i,j],R[i,j+1],R[i+1,j+1],R[i+1,j]))
        bm.normal_update(); G.add(bm,'slipper',M)
    return G.build()

def alarm(P,edges,power=26.):
    """orange light of the racks that are in trouble, one light group per stretch of the aisle. edges in mm along y, far to near"""
    out=[]
    for sx,y in P:
        for zi in range(len(edges)-1):
            if edges[zi]>=y>edges[zi+1]: l=area((sx*(AIS-70),y,1180),(0,y,1050),(1650,470),power,(1.,.155,.010)); l.rotation_euler=(math.pi/2,0,math.pi/2 if sx==1 else -math.pi/2); l.data.shape='RECTANGLE'; l.data.size=470*U; l.data.size_y=1650*U; l.data.spread=math.radians(150); out.append((zi,l))
    return out
