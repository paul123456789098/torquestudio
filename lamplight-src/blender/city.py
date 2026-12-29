import sys,os,math,json,random
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() and os.path.exists(globals().get('__file__','')) else os.path.expanduser('~/claude-blend/assets/re_lamplight')
sys.path.insert(0,HERE)
import quarter; from quarter import *
import kit
RIGHT=[(3.3,8.2),(3.5,15.2),(2.7,22.6),(0.2,29.8),(-4.0,36.4),(-9.8,41.6)]
LEFT=[(-2.7,8.2),(-2.7,14.4),(-3.4,20.8),(-5.6,27.2),(-9.4,33.0),(-14.6,37.6)]
RING=[(-11.5,8.2),(-2.7,8.2),(3.3,8.2),(3.62,8.26),(9.0,3.7),(9.7,-2.3),(9.3,-5.3),(7.0,-8.0),(-.9,-9.8),(-6.6,-8.8),(-11.5,-5.2)]
OPEN={(1,2):'street',(5,6):'alley',(8,9):'park'}
FOV=42.0; HT=math.tan(math.radians(FOV)/2); ASP=1512/827
def orb(yaw,fx,R=2.65,z=1.92,pitch=3.4):
    """camera that keeps the lamp at fx of the half width while the square turns behind it"""
    a=math.radians(yaw)+math.atan(fx*HT*ASP); return dict(p=(-R*math.sin(a),-R*math.cos(a),z),yaw=yaw,pitch=pitch,fov=FOV)
KY=216.0; KC=(-4.6,-3.4)                     # kiosk: which way it is looked at, middle of its counter
def before(c,yaw,dist,fx,z,pitch):
    a=math.radians(yaw); d=(math.sin(a),math.cos(a)); r=(math.cos(a),-math.sin(a)); o=fx*HT*ASP*dist; return dict(p=(c[0]-d[0]*dist-r[0]*o,c[1]-d[1]*dist-r[1]*o,z),yaw=yaw,pitch=pitch,fov=FOV)
STOPS={ # position, yaw (deg clockwise from +Y), pitch, vertical fov
 'A':orb(-12,.53,pitch=4.0),
 'B':orb(38,-.56,pitch=5.0),
 'C':orb(100,.54,pitch=4.5),
 'D':orb(150,-.56,R=3.1,pitch=8.0),
 'E':orb(195,.32,R=2.9,pitch=3.0),
 'F':dict(p=(-1.18,1.31,1.92),yaw=206.7,pitch=2.7,fov=math.degrees(2*math.atan(.268))),
 'J':dict(p=(-1.9,1.5,3.2),yaw=239,pitch=0.5,fov=FOV),
 'G':dict(p=(-5.1,2.2,6.02),yaw=270,pitch=0,fov=FOV),
 'H':dict(p=(-5.1,2.2,2.15),yaw=270,pitch=0,fov=FOV),
 'K':dict(p=(-5.1,2.2,4.085),yaw=270,pitch=0,fov=FOV),
 'I':dict(p=(-2.77,-.2,1.92),yaw=309,pitch=3.8,fov=FOV),
 'M':orb(69,-.01,pitch=4.75),       # half way from the cherries to the alley, a small view that closes what the two big ones see too flat
}
def world(strength=1.0):
    w=bpy.data.worlds.new('sky'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; n=nt.nodes; l=nt.links; bg=n['Background']
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],sp.inputs[0])
    r=n.new('ShaderNodeValToRGB'); cr=r.color_ramp; cols=[(.0,(.066,.032,.048)),(.49,(.088,.042,.060)),(.53,(.072,.038,.064)),(.62,(.036,.026,.062)),(.80,(.016,.016,.046)),(1,(.009,.010,.030))]
    while len(cr.elements)<len(cols): cr.elements.new(.5)
    for e,(p,c) in zip(cr.elements,cols): e.position=p; e.color=(*c,1)
    m=n.new('ShaderNodeMath'); m.operation='MULTIPLY_ADD'; m.inputs[1].default_value=.5; m.inputs[2].default_value=.5; l.new(sp.outputs[2],m.inputs[0]); l.new(m.outputs[0],r.inputs[0])
    # low clouds lit by the town
    mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.2); l.new(tc.outputs['Generated'],mp.inputs[0])
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.6; ns.inputs['Detail'].default_value=8; ns.inputs['Roughness'].default_value=.62; ns.inputs['Distortion'].default_value=.35; l.new(mp.outputs[0],ns.inputs['Vector'])
    mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.40; mr.inputs[2].default_value=.72; mr.inputs[3].default_value=.55; mr.inputs[4].default_value=2.0; l.new(ns.outputs[0],mr.inputs[0])
    mx=n.new('ShaderNodeVectorMath'); mx.operation='SCALE'; l.new(r.outputs[0],mx.inputs[0]); l.new(mr.outputs[0],mx.inputs['Scale']); l.new(mx.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength
    w.lightgroup='amb'
def inside(x,y,pad):
    ok=np.ones_like(x,bool); n=len(RING)
    for i in range(n):
        if i==2: continue                    # the tiny return at the corner of the street
        a=np.array(RING[i]); b=np.array(RING[(i+1)%n]); d=(b-a)/np.linalg.norm(b-a); nx,ny=d[1],-d[0]      # inward normal for a clockwise ring
        q=(x-a[0])*nx+(y-a[1])*ny; ok&=q>(0.0 if OPEN.get((i,(i+1)%n))=='street' else pad)
    return ok
def ground():
    cells=[]; r=.70
    while r<15:
        k=max(8,round(2*math.pi*r/.172)); a0=random.Random(int(r*100)).uniform(0,1)
        for i in range(k): t=(i+a0)/k*2*math.pi; cells.append((r*math.sin(t),r*math.cos(t),-t,2*math.pi*r/k,.128))
        r+=.128
    C=np.array(cells); C=C[inside(C[:,0],C[:,1],1.52)]
    for (mx,my,mr) in COVERS: C=C[np.hypot(C[:,0]-mx,C[:,1]-my)>mr+.085]
    # street: rows across a bending centre line
    P=[np.array([(a[0]+b[0])/2,(a[1]+b[1])/2]) for a,b in zip(LEFT,RIGHT)]; Hw=[(math.dist(a,b))/2-1.18 for a,b in zip(LEFT,RIGHT)]
    st=[]; s_acc=0
    for (p,q,h0,h1) in zip(P,P[1:],Hw,Hw[1:]):
        L=np.linalg.norm(q-p); d=(q-p)/L; nrm=np.array([d[1],-d[0]]); k=int(L/.118); an=math.atan2(-d[0],d[1])
        for i in range(k):
            t=(i+.5)/k; c=p+(q-p)*t; hw=h0+(h1-h0)*t; m=int(2*hw/.176); off=(i%2)*.088
            for j in range(m+1):
                u=-hw+off+j*.176
                if u<hw: st.append((c[0]+nrm[0]*u,c[1]+nrm[1]*u,an,.176,.118))
    d=ALD; o=(np.array(RING[5])+np.array(RING[6]))/2; nrm=np.array([d[1],-d[0]]); an=math.atan2(-d[0],d[1])
    for i in range(int(15/.118)):
        c=o+d*(i*.118+.06)
        for j in range(19): u=-1.55+(i%2)*.088+j*.176; st.append((c[0]+nrm[0]*u,c[1]+nrm[1]*u,an,.176,.118)) if u<1.55 else None
    setts(C.tolist(),'setts_square',2); setts(st,'setts_street',3)
    n=300; X,Y=np.meshgrid(np.linspace(-14,27,n),np.linspace(-14,46,n)); Z=hz(X,Y)-.0135+np.random.default_rng(1).normal(0,.0016,X.shape)
    me=bpy.data.meshes.new('grit'); vs=np.stack([X,Y,Z],-1).reshape(-1,3); f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; me.from_pydata(vs.tolist(),[],f); me.materials.append(MAT('grit')); o=bpy.data.objects.new('grit',me); bpy.context.scene.collection.objects.link(o)
    g=Geo(); z=-.0215; g.quad((-14,-14,z),(27,-14,z),(27,46,z),(-14,46,z),'water'); g.done('water',0)
COVERS=[(-1.15,4.1,.36),(5.2,-.6,.36),(-6.9,1.2,.36)]
ALD=np.array([.991,-.132])                   # which way the alley runs
def pave(p0,p1,d=1.5,seed=0,**k): m,W=T_(p0,p1); slabs(m,W,0,d,'%.1f_%.1f'%p0,seed=seed,**k)
def fan(c,a0,a1,r0,r1,seed,z=.11):
    """pavement that goes round a building corner, angles in degrees counterclockwise from +X"""
    rr=random.Random(seed); g=Geo(); n=max(2,round(abs(a1-a0)/34)); A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; R=[r0+(r1-r0)*i/n for i in range(n+1)]; P=lambda a,r,z:(c[0]+math.cos(a)*r,c[1]+math.sin(a)*r,z)
    for i in range(n):
        for (f0,f1) in ((.0,.46),(.47,.885)):
            e=.004; zz=z+rr.gauss(0,.0025); K=5; aa=[A[i]+(A[i+1]-A[i])*(k/K*(1-.02)+.01) for k in range(K+1)]; q=lambda k:R[i]+(R[i+1]-R[i])*k/K
            top=[P(aa[k],q(k)*f0+e,zz) for k in range(K+1)]+[P(aa[k],q(k)*f1-e,zz) for k in range(K,-1,-1)]; m=len(top); s_=1 if a1<a0 else -1
            F=[tuple(range(m))[::1 if s_>0 else -1]]+[((k+1)%m,k,k+m,(k+1)%m+m)[::1 if s_>0 else -1] for k in range(m)]; g.add(top+[(x,y,zz-.05) for x,y,_ in top],F,'slab')
        K=4
        for k in range(K):
            b0=A[i]+(A[i+1]-A[i])*(k+.02)/K; b1=A[i]+(A[i+1]-A[i])*(k+.98)/K; q0=R[i]+(R[i+1]-R[i])*k/K; q1=R[i]+(R[i+1]-R[i])*(k+1)/K; v=[P(b0,q0-.155,-.12),P(b1,q1-.155,-.12),P(b1,q1,-.12),P(b0,q0,-.12),P(b0,q0-.155,z),P(b1,q1-.155,z),P(b1,q1,z),P(b0,q0,z)]; F=[(3,2,6,7),(0,1,5,4)[::-1],(0,3,7,4)[::-1],(1,2,6,5),(4,5,6,7)]
            g.add(v,F if a1>a0 else [f[::-1] for f in F],'slab')
    g.done('fan%d'%seed,.006,2); me=bpy.data.objects['fan%d'%seed].data; at=me.attributes.new('rnd','FLOAT','POINT'); at.data.foreach_set('value',np.random.default_rng(seed).random(len(me.vertices)//8+1).repeat(8)[:len(me.vertices)].astype(np.float32))
def bollard(g,x,y,z=.11): g.push(Matrix.Translation((x,y,z))).lathe([(.085,0),(.085,.05),(.066,.07),(.058,.12),(.050,.60),(.062,.63),(.062,.66),(.048,.70),(.050,.76),(.066,.80),(.070,.85),(.058,.90),(.030,.93),(.001,.94)],'iron',24); [g.tube([(.052*math.cos(a),.052*math.sin(a),.13),(.046*math.cos(a),.046*math.sin(a),.59)],.007,'iron',6) for a in [k*math.pi/4 for k in range(8)]]; g.pop()
def cover(g,x,y,r):
    z=float(hz(x,y))+.002; g.push(Matrix.Translation((x,y,z))); g.lathe([(r+.05,-.05),(r+.05,.004),(r+.006,.006),(r+.004,-.012)],'iron',48,cap=False); g.lathe([(r,-.02),(r,.002),(r-.012,.004),(.001,.004)],'iron',48,cap=False)
    k=.052
    for i in range(-8,9):
        for j in range(-8,9):
            u=(i+(j%2)*.5)*k; v=j*k*.87
            if math.hypot(u,v)<r-.045 and not (abs(v)<.02 and abs(abs(u)-.2)<.05): g.lathe_at=None; g.push(Matrix.Translation((u,v,.004))).lathe([(.019,0),(.016,.006),(.001,.006)],'iron',8,cap=False).pop()
    g.pop()
def leaves(n,seed,zone):
    """fallen leaves, wet, stuck to the stones"""
    r=random.Random(seed); g=Geo(); C=['flat|.30|.13|.022|.32','flat|.42|.21|.030|.30','flat|.20|.075|.018|.34','flat|.34|.10|.020|.30']
    k=0
    while k<n:
        x,y,h=zone(r); k+=1; a=r.uniform(0,6.283); L=r.uniform(.030,.055); w=L*r.uniform(.5,.75); z=h+.006; c,s_=math.cos(a),math.sin(a); f=lambda u,v,t:(x+c*u-s_*v,y+s_*u+c*v,z+t+r.uniform(0,.004)); q=r.uniform(.002,.010)
        g.add([f(-L,0,0),f(-L*.35,-w,q),f(L*.35,-w*.8,q),f(L,0,0),f(L*.35,w*.8,q),f(-L*.35,w,q),f(0,0,0)],[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],r.choice(C),None,True)
    g.done('leaves%d'%seed,0)
def props():
    g=Geo(); r=RING
    for a in (-78,-42,-8): q=math.radians(a); R=1.5-(a+90)/90*.32-.24; bollard(g,-2.7+math.cos(q)*R,8.2+math.sin(q)*R)
    for a in (190,222): q=math.radians(a); bollard(g,3.4+math.cos(q)*1.06,8.2+math.sin(q)*1.06)
    for (x,y,rr) in COVERS: cover(g,x,y,rr)
    g.done('props',.002,1)
    def z1(q):       # drifts along the kerbs
        i=q.choice([0,0,3,4,6,7,9]); p0,p1=np.array(r[i]),np.array(r[(i+1)%len(r)]); d=(p1-p0)/np.linalg.norm(p1-p0); n=np.array([d[1],-d[0]]); t=q.random(); on=q.random()<.35; o=1.5+(-.35 if on else .06)+abs(q.gauss(0,.16)); P=p0+(p1-p0)*t+n*o; return P[0],P[1],(.112 if o<1.5 else float(hz(P[0],P[1])))
    def z2(q): a=q.uniform(0,6.283); R=q.uniform(1.4,6.5); x,y=R*math.sin(a),R*math.cos(a); return x,y,float(hz(x,y))
    leaves(260,3,z1); leaves(150,4,z2)
def sign3d(txt,T,loc,font,size,depth,mat,grp=None,align='LEFT',bev=.004,space=1.0):
    t=text_mesh(txt,font,size,depth,mat,bev,align,'s_'+txt.replace(' ','_'),space); place(t,T,loc)
    if grp: t.lightgroup=grp
    return t
def far_block(x,y,w,d,h,ang,seed):
    g=Geo(); g.push(Matrix.Translation((x,y,0))@Matrix.Rotation(ang,4,'Z')); g.box(-w/2,w/2,-d/2,d/2,0,h,'flat|.035|.028|.030|.9'); r=random.Random(seed); e=em(g,'amb')
    for f in range(int(h/3.1)):
        for i in range(int(w/1.7)):
            if r.random()<.30:
                xx=-w/2+.5+i*1.7; zz=1+f*3.1; m=r.choice(['glow|1|.58|.24|.13','glow|1|.66|.32|.09','glow|1|.50|.20|.17','glow|.62|.74|1|.06'])
                for (u0,u1) in ((0,.38),(.42,.80)):
                    for (v0,v1) in ((0,.68),(.72,1.4)): e.quad((xx+u0,-d/2-.02,zz+v0),(xx+u1,-d/2-.02,zz+v0),(xx+u1,-d/2-.02,zz+v1),(xx+u0,-d/2-.02,zz+v1),m)
    g.done('far',0)
def street():
    a=RIGHT; b=LEFT
    # right side, seen from the street: left end is the far one
    house('R1',a[1],a[0],3,'brick|dark|.4|.6',style='key',shops=[dict(x0=.2,x1=6.5,paint='paint|.10|.013|.02|.18|.2',wall=(.10,.62,.58),art='night-diner',sign='NIGHT DINER',font='tilt-neon-400',ssize=.36,smat='neon|.10|.85|.80|.55',grp='prac',lamps=0,e=2.2)],lit=.45,seed=3)
    house('R2',a[2],a[1],3,'brick|stock|.75|.5',style='hood',shops=[dict(x0=.3,x1=7.2,paint='paint|.02|.022|.05|.2|.2',wall=(.60,.16,.78),art='disco-dynasty',sign='DISCO DYNASTY',font='monoton-400',ssize=.40,smat='neon|1|.10|.50|.60',lamps=0,e=2.2)],lit=.5,seed=5)
    house('R3',a[3],a[2],3,'stucco|.46|.36|.28|.6',style='hood',shops=[dict(x0=.3,x1=7.4,paint='paint|.16|.012|.02|.16|.2',wall=(.95,.12,.08),art='velvet-sevens',sign='VELVET SEVENS',font='limelight-400',ssize=.44,smat='neon|1|.46|.10|.62',lamps=0,e=2.6)],lit=.5,seed=6)
    house('R4',a[4],a[3],4,'brick|red|.6|.5',style='key',shops=[dict(x0=.3,x1=7.5,paint='paint|.02|.05|.04|.2|.2',wall=(.42,.66,.22),art='lantern-rush',sign='LANTERN RUSH',font='abril-fatface-400',ssize=.36)],lit=.5,seed=8)
    house('R5',a[5],a[4],3,'brick|plum|.6|.5',style='stone',lit=.5,seed=9)
    house('L1',(-2.7,8.46),b[1],3,'brick|stock|.8|.5',style='key',shops=[dict(x0=.6,x1=6.2,paint='paint|.12|.02|.012|.2|.2',wall=(1,.22,.26),art='cherry-fuse',sign='CHERRY FUSE',font='rye-400',ssize=.32)],lit=.4,seed=12)
    house('L2',b[1],b[2],3,'brick|red|.6|.5',style='hood',shops=[dict(x0=.3,x1=6.3,paint='paint|.03|.02|.06|.2|.2',wall=(.30,.26,.95),art='alley-magic',sign='ALLEY MAGIC',font='cinzel-decorative-900',ssize=.32)],lit=.4,seed=13)
    house('L3',b[2],b[3],2,'stucco|.40|.36|.33|.7',style='key',ground='plain',lit=.5,seed=14)
    house('L4',b[3],b[4],3,'brick|dark|.5|.5',style='stone',ground='plain',lit=.5,seed=15)
    for i in range(5): pave(a[i+1],a[i],1.18,i,e1=0 if i==0 else .3); pave(b[i],b[i+1],1.18,i+20,e0=0 if i==0 else .3)
    for k,(x,y) in enumerate([(2.25,11.0),(-1.62,13.2),(2.32,17.4),(-2.05,19.8),(1.35,24.0),(-3.75,25.8),(-.95,30.2),(-6.9,30.8)]): lamp(x,y,rot=.2*k,tag='st%d'%k)
def ring():
    r=RING; n=len(r)
    # tall limewashed end wall: the screen for the light
    m,W=T_(r[0],r[1]); g=Geo(); g.T=m; H=10.2; M='whitebrick|.62|.57|.50|.42|.5'
    g.wall(W,H,[],M,rev=.11); cornice(g,W,H,'stone',.8,dent=False); g.box(-.05,W+.05,-.03,.4,H+.45,H+.55,'stone'); pipe(g,W-.17,0,H-.05); g.box(-.02,W,-.035,.02,.0,.38,'stone'); g.quad((W,0,0),(W,.25,0),(W,.25,H+1),(W,0,H+1),M); g.quad((0,.4,H+.5),(W,.4,H+.5),(W,7,H+.5),(0,7,H+.5),'slate'); g.done('H_signwall')
    META['signwall']=dict(T=[list(x) for x in m],W=W)
    gable(); blank('CL',r[4],r[5],'stucco|.60|.53|.45|.55',8.8); alley(); blank('CR',r[6],r[7],'whitebrick|.58|.55|.52|.35|.7',7.6,door_=False)
    garage(); park(); house('FB',r[9],r[10],3,'brick|dark|.45|.5',style='stone',bays=2,ground='plain',lit=.5,seed=24); windows_house()
    U=[]
    for i in range(n): d=np.array(r[(i+1)%n])-np.array(r[i]); U.append(d/np.linalg.norm(d))
    turn=lambda i:math.tan(math.acos(max(-1,min(1,float(np.dot(U[i-1],U[i])))))/2)       # half of the turn at corner i
    for i in range(n):
        if i in(1,2): continue
        j=(i+1)%n; pave(r[i],r[j],1.5,i+40,t0=None if i==3 else turn(i),t1=None if i==0 else turn(j),e0=.112 if i==3 else 0,e1=0)
    fan((-2.7,8.2),-90,0,1.5,1.18,71); fan((3.42,8.2),180,229.7,1.30,1.5,72); props()
def blank(name,p0,p1,mat,H,door_=True):
    """plain end wall with a cornice, a door and a pipe"""
    m,W=T_(p0,p1); g=Geo(); g.T=m; ho=[]
    if door_:
        dh=(W-1.55,.14,1.0,2.3,.2); ho=[dh]; door(g,dh[0],.14,1.0,2.3,'paint|.018|.050|.075|.2|.35',rev=.2); g.box(dh[0]-.12,dh[0]+1.12,-.05,.05,2.44,2.70,'stone'); g.box(dh[0]-.14,dh[0],-.03,.1,0,2.44,'stone'); g.box(dh[0]+1.0,dh[0]+1.14,-.03,.1,0,2.44,'stone')
    g.wall(W,H,ho,mat,rev=.2); cornice(g,W,H,'stone',.8,dent=False); g.box(-.05,W+.05,-.03,.4,H+.45,H+.55,'stone'); g.box(-.02,W+.02,-.04,.02,0,.42,'stone'); pipe(g,W-.18,0,H-.05)
    for x in ((0,) if door_ else (0,W)): g.quad((x,0,0),(x,6,0),(x,6,H+.5),(x,0,H+.5),mat)       # beside the door the alley has a wall of its own
    g.quad((0,.4,H+.5),(W,.4,H+.5),(W,6,H+.5),(0,6,H+.5),'slate'); lampwall(g,W-.62 if door_ else W*.52,3.15); g.done('H_'+name)
def gable():
    """big plain gable end: the screen for the light"""
    m,W=T_(RING[3],RING[4]); g=Geo(); g.T=m; B='whitebrick|.60|.53|.45|.62|.55'; H=6.9; old=[(.55,3.1,.78,1.3,.05)]
    g.wall(W,H,old,B,rev=.2); pk=[(0,H),(W,H),(W,H+.25),(W*.60,H+1.9),(W*.40,H+1.9),(0,H+.25)]; g.add([(x,0,z) for x,z in pk],[tuple(range(6))],B); g.add([(x,7,z) for x,z in pk],[tuple(range(6))[::-1]],B)
    for (x0,z0),(x1,z1) in zip(pk[2:],pk[3:]+[pk[0]]): g.quad((x0,-.06,z0+.0),(x1,-.06,z1+.0),(x1,.36,z1+.07),(x0,.36,z0+.07),'stone'); g.quad((x0,.3,z0),(x1,.3,z1),(x1,7,z1),(x0,7,z0),'slate')
    g.quad((0,0,0),(0,7,0),(0,7,H+1),(0,0,H+1),B); g.quad((W,7,0),(W,0,0),(W,0,H+1),(W,7,H+1),B)
    for x,z,w,h,_ in old: g.quad((x,.05,z),(x+w,.05,z),(x+w,.05,z+h),(x,.05,z+h),'brick|stock|.5|.4'); g.box(x-.1,x+w+.1,-.03,.04,z-.1,z,'stone'); g.box(x-.1,x+w+.1,-.015,.04,z+h,z+h+.2,'stone')
    for xx,zz in ((1.9,6.4),(3.5,7.5),(5.2,6.4)):      # wall-tie plates
        for a in (0,math.pi/4,math.pi/2,3*math.pi/4): c,s_=math.cos(a)*.17,math.sin(a)*.17; g.tube([(xx-c,-.022,zz-s_),(xx+c,-.022,zz+s_)],.020,'iron',6)
        g.push(Matrix.Translation((xx,-.02,zz))@Matrix.Rotation(math.pi/2,4,'X')).lathe([(.05,0),(.045,.02),(.02,.035)],'iron',12).pop()
    pipe(g,.30,0,H+.2); g.box(-.02,W+.02,-.04,.02,0,.35,'stone'); chimney(g,W*.5,.62,H+1.8,5); g.done('H_gable'); META['gable']=dict(T=[list(x) for x in m],W=W)
def alley():
    d=ALD; a=np.array(RING[5]); b=np.array(RING[6]); L=13.5; B1='brick|dark|.45|.8'; B2='brick|stock|.8|.8'
    # left wall seen from inside: from the mouth going deep reads right to left, so p0 is the mouth for the left wall
    p0,p1=tuple(a),tuple(a+d*L); m,W=T_(p0,p1); g=Geo(); g.T=m; h=[]
    h.append((2.0,.12,.95,2.2,.2)); door(g,2.0,.12,.95,2.2,'paint|.03|.05|.055|.3|.6'); h.append(sash(g,4.6,1.5,.9,1.3,lit=WARM[0]+'|2.4|0')); h.append(sash(g,8.4,1.4,.9,1.3,lit=None)); h.append(sash(g,2.2,4.4,.9,1.4,lit=None)); h.append(sash(g,6.4,4.4,.9,1.4,lit=WARM[2]+'|2.2|0'))
    g.wall(W,8,h,B1); pipe(g,3.6,0,8); pipe(g,7.5,0,8); g.tube([(3.6,-.07,3.2),(5.2,-.07,3.35),(7.5,-.07,3.4)],.03,'iron',8); g.box(1.2,1.5,-.24,0,1.3,1.75,'flat|.16|.15|.14|.5'); g.box(-.02,W,-.05,.02,0,.3,'stone'); lampwall(g,1.0,3.35,60); lampwall(g,5.4,3.2,80); lampwall(g,10.2,3.2,80)
    text=sign_plate(g,.95,2.62,'GOLD ALLEY'); g.done('H_alleyL')
    p0,p1=tuple(b+d*L),tuple(b); m,W=T_(p0,p1); g=Geo(); g.T=m; h=[]
    h.append((W-4.2,.12,1.05,2.2,.2)); door(g,W-4.2,.12,1.05,2.2,'paint|.09|.03|.015|.3|.6'); h.append(sash(g,W-7.4,1.4,.95,1.35,lit=None)); h.append(sash(g,W-3.4,4.2,.9,1.4,lit=WARM[1]+'|1.6|0')); h.append(sash(g,W-7,4.2,.9,1.4,lit=None))
    g.wall(W,7.4,h,B2); pipe(g,W-2.4,0,7.4); pipe(g,W-8.6,0,7.4); g.box(-.02,W,-.05,.02,0,.3,'stone'); crate(g,W-6.0,-.55,.02); crate(g,W-6.75,-.5,.02,.8); crate(g,W-6.3,-.52,.64,.7); bins(g,W-1.5); g.done('H_alleyR')
    # end of the alley: arch
    p0,p1=tuple(a+d*L),tuple(b+d*L); m,W=T_(p0,p1); g=Geo(); g.T=m; g.wall(W,8,[(W/2-.8,0,1.6,2.9,.6),sash(g,W/2-.5,4.2,1.0,1.5,lit=WARM[3]+'|3|0')],'brick|plum|.5|.6'); em(g).quad((W/2-.8,2.5,0),(W/2+.8,2.5,0),(W/2+.8,2.5,2.9),(W/2-.8,2.5,2.9),'emit|1|.52|.22|.55'); g.box(W/2-.95,W/2-.8,-.05,.1,0,2.9,'stone'); g.box(W/2+.8,W/2+.95,-.05,.1,0,2.9,'stone'); g.box(W/2-1.0,W/2+1.0,-.06,.1,2.9,3.2,'stone'); g.done('H_alleyE')
    c=Geo(); q=lambda t,s,z:(a[0]+(b[0]-a[0])*s+d[0]*t,a[1]+(b[1]-a[1])*s+d[1]*t,z)
    cable(c,[q(1.5,0,4.4),q(2.0,1,4.7)],sag=.25); cable(c,[q(5,0,5.0),q(5.5,1,4.8)],sag=.22); cable(c,[q(5,0,5.3),q(8.5,1,5.6)],sag=.3); c.done('cables',0)
def sign_plate(g,x,z,txt):
    W=.092*len(txt)+.10; g.box(x-W/2,x+W/2,-.022,0,z-.10,z+.10,'paint|.012|.02|.085|.16|.1'); g.box(x-W/2+.012,x+W/2-.012,-.026,-.02,z-.088,z+.088,'paint|.012|.02|.085|.12|.1'); t=text_mesh(txt,'barlow-condensed-600',.125,.002,'paint|.75|.73|.68|.2|.05',name='pl'); place(t,g.T,(x,-.0275,z-.043)); return t
def lampwall(g,x,z,power=48,grp='prac'):
    g.box(x-.05,x+.05,-.02,0,z-.38,z+.12,'iron'); g.tube([(x,-.01,z-.25),(x,-.16,z-.30),(x,-.32,z-.22),(x,-.36,z-.06)],.014,'iron',10); g.tube([(x,-.01,z+.05),(x,-.2,z+.02),(x,-.34,z-.08)],.010,'iron',8)
    g.push(Matrix.Translation((x,-.36,z-.03))@Matrix.Scale(.92,4)); lantern(g,0); e=em(g,grp); e.lathe([(.001,.10),(.02,.115),(.024,.17),(.014,.20),(.001,.205)],'emit|1|.70|.38|13',10,cap=False); g.pop()
    p=g.T@Vector((x,-.36,z+.24)); light('POINT',p,(1,.60,.27),power,.03,grp,name='wall_lamp')
def crate(g,x,y,z,s=1.0,m='planks'):
    w,d,h=.62*s,.5*s,.42*s; 
    for zz in (0,.15*s,.30*s): 
        g.box(x,x+w,y,y+.018,z+zz,z+zz+.11*s,m); g.box(x,x+w,y+d-.018,y+d,z+zz,z+zz+.11*s,m); g.box(x,x+.018,y,y+d,z+zz,z+zz+.11*s,m); g.box(x+w-.018,x+w,y,y+d,z+zz,z+zz+.11*s,m)
    for a in (0,w-.05): g.box(x+a,x+a+.05,y-.014,y,z,z+h,m)
    g.box(x,x+w,y,y+d,z,z+.02,m)
def bins(g,x):
    for i,(dx,h) in enumerate(((0,.86),(.62,.80))):
        g.push(Matrix.Translation((x+dx,-.42,.02))).lathe([(.22,0),(.235,.05),(.25,h-.06),(.27,h-.05),(.27,h-.01),(.28,h),(.29,h+.02),(.27,h+.05),(.12,h+.11),(.05,h+.12),(.05,h+.15),(.001,h+.155)],'metal|.42|.43|.45|.35|.6',30).pop()
def garage():
    """low workshops with a flat roof, a tall blind wall behind them: the raccoon runs up there"""
    m,W=T_(RING[7],RING[8]); g=Geo(); g.T=m; H=2.35; B='brick|dark|.5|.5'; h=[(.75,.1,2.55,1.88,.25),(4.75,.1,2.55,1.88,.25)]
    g.wall(W,H,h,B)
    for x,z,w,hh,_ in h:
        n=15
        for i in range(n): g.box(x,x+w,.14+.012*(i%2),.17,z+hh*i/n,z+hh*(i+1)/n-.006,'paint|.030|.040|.046|.38|.5')
        g.box(x-.12,x+w+.12,-.05,.05,z+hh,z+hh+.24,'stone'); g.box(x-.12,x,-.03,.2,0,z+hh,'stone'); g.box(x+w,x+w+.12,-.03,.2,0,z+hh,'stone')
    g.extr([(0,H),(.05,H+.02),(.06,H+.10),(.12,H+.14),(.12,H+.18),(0,H+.20)],-.02,W+.02,'stone'); g.wall(W,.42,[],B,z0=H+.18,y=.1); g.box(-.04,W+.04,.0,.36,H+.60,H+.68,'stone'); g.quad((0,.36,H+.15),(W,.36,H+.15),(W,3.1,H+.15),(0,3.1,H+.15),'slate'); lampwall(g,7.72,2.08,26)
    tank(g,.95,1.55,H+.15); vent(g,2.35,1.3,H+.15,.8); chimney(g,7.45,1.7,H+.15,2); g.box(.0,.02,0,3,0,H+.6,B); g.box(W-.02,W,0,3,0,H+.6,B); bird(g,2.5,.18,H+.68,1.0); bird(g,2.72,.18,H+.68,2.0); bird(g,5.9,.18,H+.68,.2); pipe(g,W-.2,0,H); g.box(-.02,W+.02,-.04,.02,0,.3,'stone'); g.done('H_garage')
    g=Geo(); g.T=m@Matrix.Translation((-1.5,3.0,0)); W2=W+2.4; ho=[sash(g,W2-1.5,5.0,.95,1.5,lit=WARM[1]+'|1.8|0'),sash(g,W2-1.5,8.4,.95,1.5,lit=None)]
    g.wall(W2,14,ho,'whitebrick|.58|.55|.54|.45|.65'); cornice(g,W2,13.9); g.quad((0,.4,14.4),(W2,.4,14.4),(W2,5,14.4),(0,5,14.4),'slate'); g.quad((0,0,0),(0,5,0),(0,5,14.4),(0,0,14.4),'brick|red|.7|.4'); g.quad((W2,5,0),(W2,0,0),(W2,0,14.4),(W2,5,14.4),'brick|red|.7|.4'); pipe(g,W2-2.0,3.5,14); chimney(g,3,2,14.5,5); chimney(g,8,2,14.5,4); g.done('H_behind')
def tank(g,x,y,z):
    r=.95; h=1.7; b=1.25
    for a in range(4): c,s=math.cos(a*math.pi/2+.785)*r*.8,math.sin(a*math.pi/2+.785)*r*.8; g.box(x+c-.05,x+c+.05,y+s-.05,y+s+.05,z,z+b,'planks')
    for zz in (.35,1.05): 
        k=r*.57; g.box(x-k,x+k,y-k-.03,y-k+.03,z+zz,z+zz+.08,'planks'); g.box(x-k,x+k,y+k-.03,y+k+.03,z+zz,z+zz+.08,'planks')
    g.box(x-r,x+r,y-r,y+r,z+b,z+b+.08,'planks'); g.push(Matrix.Translation((x,y,z+b+.08))); n=34
    for i in range(n): t=2*math.pi*i/n; g.push(Matrix.Rotation(t,4,'Z')).box(r-.05,r,-math.pi*r/n+.004,math.pi*r/n-.004,0,h,'planks').pop()
    for zz in (.15,.55,1.0,1.5): g.lathe([(r+.002,zz),(r+.014,zz+.004),(r+.014,zz+.034),(r+.002,zz+.038)],'metal|.35|.28|.22|.5|.7',40,cap=False)
    g.lathe([(r+.14,h),(r+.10,h+.05),(.1,h+.85),(.05,h+.9),(.05,h+1.02),(.001,h+1.04)],'slate',34); g.pop()
def vent(g,x,y,z,s=1): g.push(Matrix.Translation((x,y,z))@Matrix.Scale(s,4)).lathe([(.10,0),(.10,.6),(.14,.62),(.20,.75),(.20,.95),(.14,1.08),(.02,1.12),(.001,1.12)],'metal|.45|.45|.47|.35|.5',22).pop()
def park():
    """railings, wet lawn and bare trees, lights far away"""
    m,W=T_(RING[8],RING[9]); g=Geo(); g.T=m; g.box(-.3,W+.3,-.12,.22,0,.34,'stone'); n=int(W/.125)
    for i in range(n+1): x=W*i/n; g.box(x-.009,x+.009,.03,.048,.34,1.52,'iron'); g.push(Matrix.Translation((x,.039,1.52))).lathe([(.010,0),(.022,.03),(.014,.07),(.001,.12)],'iron',8,cap=False).pop()
    for z in (.46,1.38): g.box(-.1,W+.1,.018,.060,z,z+.022,'iron')
    for i in range(4): x=W*i/3; g.box(x-.03,x+.03,.01,.07,.34,1.62,'iron'); g.push(Matrix.Translation((x,.039,1.62))).lathe([(.05,0),(.05,.015),(.03,.03),(.055,.07),(.055,.10),(.03,.135),(.001,.15)],'iron',14).pop()
    g.quad((-8,.22,.02),(W+8,.22,.02),(W+8,40,.02),(-8,40,.02),'flat|.012|.018|.010|.35')
    r=random.Random(3)
    for (x,y,s) in ((.8,3.2,1.0),(5.6,5.2,1.15),(3.4,10,1.1),(-2.5,8,1.1),(9.5,9,1.2)): tree(g,x,y,s,r)
    g.done('park',.002,1)
    for i in range(16):
        x,y=r.uniform(-9,W+9),r.uniform(16,34); z=r.uniform(2.6,3.6); p=m@Vector((x,y,z)); e=em(g,'prac'); e.T=m; e.push(Matrix.Translation((x,y,z))).lathe([(.001,-.09),(.08,-.05),(.09,0),(.08,.05),(.001,.09)],'emit|1|.62|.28|9',10,cap=False).pop(); g.T=m
        light('POINT',p,(1,.60,.28),60,.08,'prac',name='park_lamp')
def tree(g,x,y,s,r):
    def br(p,d,L,rad,lv):
        n=5; P=[p]; q=p; dd=d
        for i in range(n): dd=(dd+Vector((r.gauss(0,.12),r.gauss(0,.12),r.gauss(.02,.08)))).normalized(); q=q+dd*(L/n); P.append(q)
        g.sweep([(rad*math.cos(a*math.pi/3.5),rad*math.sin(a*math.pi/3.5)) for a in range(7)],P,'flat|.030|.024|.020|.6',cap=False,scale=[1-.42*i/n for i in range(n+1)])
        if lv>0:
            for i in range(3 if lv>2 else 4): k=r.uniform(.45,1); base=P[min(n,int(k*n))]; a=r.uniform(0,6.283); nd=(dd*.75+Vector((math.cos(a)*.8,math.sin(a)*.8,.25))).normalized(); br(base,nd,L*r.uniform(.58,.76),rad*.52,lv-1)
    br(Vector((x,y,0)),Vector((0,0,1)),2.6*s,.13*s,4)
def windows_house():
    """the house with eight windows, 4 by 2, plain blinds in a light group of their own"""
    m,W=T_(RING[10],RING[0]); g=Geo(); g.T=m; B='brick|red|.35|.4'; H=9.5; ho=[]; bl=[]
    cx=7.4; pit=2.14; w,h=1.52,2.10; FR='paint|.46|.41|.33|.28|.14'
    for f,z in enumerate((1.10,4.42)):
        for i in range(4):
            x=cx+(i-1.5)*pit-w/2; rv=.11; t=.055; y=rv; zt=z+h-.46; ho.append((x,z,w,h,rv)); bl.append([x,z,w,h])
            for x0,x1,z0,z1 in ((x,x+t,z,z+h),(x+w-t,x+w,z,z+h),(x+t,x+w-t,z,z+.07),(x+t,x+w-t,z+h-t,z+h),(x+t,x+w-t,zt-.03,zt+.03)): g.box(x0,x1,y-.01,y+.09,z0,z1,FR)
            for k in (1,2): c=x+t+(w-2*t)*k/3; g.box(c-.013,c+.013,y+.004,y+.05,zt+.03,z+h-t,FR)
            g.quad((x+t,y+.03,z+.07),(x+w-t,y+.03,z+.07),(x+w-t,y+.03,z+h-t),(x+t,y+.03,z+h-t),'glass')
            e=em(g,'win'); yb=rv+.15; e.quad((x+.02,yb,z+.02),(x+w-.02,yb,z+.02),(x+w-.02,yb,z+h-.02),(x+.02,yb,z+h-.02),'blind|1|.74|.44|1.15|1',[(0,0),(1,0),(1,1),(0,1)])
            g.extr([(0,z-.13),(.085,z-.13),(.095,z-.045),(.09,z-.02),(-rv,z+.004)],x-.09,x+w+.09,'stone'); n=9
            for k in range(n): u0=x-.10+(w+.20)*k/n; u1=x-.10+(w+.20)*(k+1)/n; o=-.055 if k==n//2 else -.028; g.box(u0+.004,u1-.004,o,.05,z+h,z+h+(.32 if k==n//2 else .25),'stone')
        for x in (.75,W-1.62): ho.append(sash(g,x,z,.92,h-.1,lintel='key',lit=None))
    g.wall(W,H,ho,B,rev=.11); string(g,W,3.80); cornice(g,W,H-.1,'stone',1.0); g.wall(W,.8,[],B,z0=H+.5,y=.12); g.box(-.05,W+.05,.02,.42,H+1.3,H+1.39,'stone'); g.box(-.02,W+.02,-.04,.02,0,.62,'stone'); quoins(g,0,.6,H-.1,side=1); quoins(g,W,.6,H-.1,side=-1); g.quad((0,.4,H+.6),(W,.4,H+.6),(W,7,H+.6),(0,7,H+.6),'slate'); pipe(g,2.55,0,H-.1); pipe(g,W-1.84,0,H-.1); chimney(g,3,3,H+.6,5); chimney(g,9.5,3,H+.6,5)
    for x in (0,W): g.quad((x,0,0),(x,7,0),(x,7,H+1),(x,0,H+1),B)
    g.done('H_windows'); META['windows']=dict(T=[list(x) for x in m],rects=bl)
def kiosk():
    """green timber kiosk with two ticket windows"""
    c=Vector((*KC,0)); ang=math.radians(KY); d=Vector((math.sin(ang),math.cos(ang),0)); x=Vector((d.y,-d.x,0)); T=Matrix.Identity(4)
    for i in range(3): T[i][0]=x[i]; T[i][1]=d[i]; T[i][2]=(0,0,1)[i]; T[i][3]=c[i]-d[i]*.95
    g=Geo(); g.T=T; P='enamel|.012|.046|.030|.21'; P2='enamel|.42|.35|.22|.26'; W,D=1.55,1.9
    g.box(-W-.12,W+.12,-.12,D+.12,0,.16,'stone'); wz,ww,wh=1.10,1.12,1.12; X=[(-1.27,wz,ww,wh,.10),(.15,wz,ww,wh,.10)]
    g.wall(2*W,2.55,[(q[0],q[1],q[2],q[3],.10) for q in X],P,x0=-W,z0=.16); 
    for s in (-1,1): g.box(s*W-.09 if s>0 else -W-.03,W+.03 if s>0 else -W+.09,-.05,.05,.16,2.72,P)
    g.box(-.12,.12,-.05,.02,.16,2.55,P)
    for (x0,z,w,h,_) in X:                       # frames, panels under the counter
        for a,b,e,f in ((x0-.05,x0,z-.05,z+h+.05),(x0+w,x0+w+.05,z-.05,z+h+.05)): g.box(a,b,-.045,.02,e,f,P2)
        g.box(x0,x0+w,-.045,.02,z+h,z+h+.05,P2); g.quad((x0,.10,z),(x0+w,.10,z),(x0+w,.10,z+h),(x0,.10,z+h),'dark'); g.box(x0-.02,x0+w+.02,-.03,.0,.28,.92,P); g.box(x0+.05,x0+w-.05,-.018,.01,.35,.85,P); g.box(x0+.09,x0+w-.09,-.030,.0,.39,.81,P)
    g.box(-W-.06,W+.06,-.34,.05,.985,1.035,'wood|.36|.20|.11|.22'); g.extr([(.30,.95),(.32,.955),(.335,.985)],-W-.06,W+.06,P)
    for s in (-W+.12,0,W-.12): g.extr([(0,.70),(.05,.72),(.16,.82),(.28,.93),(.30,.985)],s-.03,s+.03,P)
    for xx in (-W,W): g.quad((xx,0,.16),(xx,D,.16),(xx,D,2.72),(xx,0,2.72),P)
    g.quad((W,D,.16),(-W,D,.16),(-W,D,2.72),(W,D,2.72),P)
    g.box(-W-.02,W+.02,-.11,.02,2.56,2.98,P); g.box(-W+.10,W-.10,-.125,-.10,2.62,2.92,'enamel|.010|.026|.018|.16')
    g.extr([(.11,2.98),(.15,3.0),(.18,3.05),(.30,3.09),(.31,3.15),(0,3.20)],-W-.14,W+.14,P)
    for i in range(int(2*W/.12)): u=-W+.06+i*.12; g.box(u-.028,u+.028,-.28,-.10,3.0,3.05,P2)
    R0=[(-W-.30,-.30,3.18),(W+.30,-.30,3.18),(W+.30,D+.30,3.18),(-W-.30,D+.30,3.18)]; R1=[(-.7,.75,3.95),(.7,.75,3.95),(.7,D-.75,3.95),(-.7,D-.75,3.95)]
    g.add(R0+R1,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],'metal|.16|.34|.29|.45|.35'); g.push(Matrix.Translation((0,D/2,3.92))).lathe([(.16,0),(.14,.06),(.05,.12),(.04,.28),(.07,.33),(.05,.40),(.001,.50)],'metal|.85|.62|.28|.25|.3',20).pop()
    t=sign3d('THE PROMISE',T,(0,-.130,2.685),'playfair-display-sc-900',.235,.016,'metal|.95|.68|.30|.20|.1',align='CENTER',bev=.003)
    n=17; e=em(g)
    for i in range(n): u=-W+.02+(2*W-.04)*i/(n-1); e.push(Matrix.Translation((u,-.20,2.965))).lathe([(.001,-.0310),(.0085,-.0293),(.0155,-.0252),(.0206,-.0190),(.0234,-.0112),(.0238,-.0025),(.0217,.0065),(.0178,.0145),(.0138,.0208),(.0108,.0262)],'emit|1|.66|.32|5',26,cap=False).pop(); g.push(Matrix.Translation((u,-.20,2.965))).lathe([(.0104,.0225),(.0142,.0262),(.0142,.0440),(.0105,.0500)],'metal|.80|.60|.30|.30|.2',20,cap=False).pop()
    e.T=g.T; q=T@Vector((0,-1.75,2.75)); light('AREA',q,(1,.70,.42),42,(2.8,.5),'prac',rot=T.to_3x3()@Vector((0,1.75,-.75)),name='kiosk_wash')
    for i in range(1,n,2): u=-W+.02+(2*W-.04)*i/(n-1); light('POINT',T@Vector((u,-.245,2.945)),(1,.64,.32),1.9,.03,'prac',name='kiosk_bulb')
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name.startswith('kiosk_'): o.visible_glossy=False
    g.done('kiosk',.004,2); META['kiosk']=dict(T=[list(r) for r in T],wins=[q[:4] for q in X])
def title():
    """page title as channel letters on the wall: lit face, dark returns, light spilling back on the brick"""
    m=T_(RING[0],RING[1])[0]; g=Geo(); g.T=m; x0=1.02; sz=1.42
    for txt,z,mat,glow in (('Light Up',4.02,'emit|1|.93|.84|.95',(1,.86,.70)),('Every Spin',2.70,'emit|1|.60|.012|.90',(1,.60,.10))):
        f=sign3d(txt,m,(x0,-.215,z),'kanit-700',sz,.012,mat,'sign',bev=.0,space=.98); f.visible_diffuse=True
        r=sign3d(txt,m,(x0,-.145,z),'kanit-700',sz,.13,'paint|.030|.020|.022|.3|.2',None,bev=.0045,space=.98)
        xs=[v.co.x for v in f.data.vertices]; w=max(xs)-min(xs); META.setdefault('title',[]).append([x0+min(xs),z,w,sz])
        for i in range(7): p=m@Vector((x0+w*(i+.5)/7,-.045,z+sz*.33)); light('AREA',p,glow,2.6,(w/7*.8,sz*.42),'sign',rot=m.to_3x3()@Vector((0,1,0)),name='halo')
        for zz in (z+.18,z+.76): g.box(x0-.05,x0+w+.1,-.075,-.045,zz,zz+.035,'iron')
    for i in range(6): x=x0+.15+i*.92; g.box(x,x+.03,-.05,0,2.80,4.86,'iron')
    g.done('title_rails')
def blade(T,x,z,txt,font,size,mat,board,w=.62,h=None,grp='prac',vertical=True,out=.12,side=-1):
    """sign that sticks out of the facade so it reads from the square"""
    g=Geo(); g.T=T; h=h or (len(txt)*size*.98+.3 if vertical else size*1.7); L=w if vertical else max(w,len(txt)*size*.62+.3)
    g.box(x-.05,x+.05,-out-L,-out,z,z+h,board); g.box(x-.062,x+.062,-out-L-.015,-out-L+.02,z-.015,z+h+.015,'iron'); g.box(x-.062,x+.062,-out-.02,-out+.015,z-.015,z+h+.015,'iron'); g.box(x-.062,x+.062,-out-L,-out,z+h,z+h+.02,'iron'); g.box(x-.062,x+.062,-out-L,-out,z-.02,z,'iron')
    for zz in (z+.18,z+h-.18): g.box(x-.02,x+.02,-out,0,zz-.02,zz+.02,'iron')
    M=T@Matrix.Translation((x,-out-L/2,z))@Matrix.Rotation(math.radians(90*side),4,'Z')       # reads towards the square
    if vertical:
        for i,ch in enumerate(txt):
            if ch==' ': continue
            t=text_mesh(ch,font,size,.018,mat,.003,name='bl'); place(t,M,(0,-.066,h-.15-(i+1)*size*.98+size*.20)); 
            if mat.startswith(('neon','emit')): t.lightgroup=grp
    else:
        t=text_mesh(txt,font,size,.018,mat,.003,name='bl'); place(t,M,(0,-.066,h/2-size*.34))
        if mat.startswith(('neon','emit')): t.lightgroup=grp
    g.done('blade',.004)
def blades():
    a=RIGHT; b=LEFT; TR=lambda i:T_(a[i+1],a[i])[0]; TL=lambda i:T_(b[i],b[i+1])[0]; LR=lambda i:math.dist(a[i],a[i+1])
    blade(TR(0),LR(0)-4.4,3.3,'NIGHT DINER','tilt-neon-400',.27,'neon|.06|.80|.78|.85','paint|.012|.02|.03|.16|.2',w=.52,side=1)
    blade(TL(0),3.2,3.75,'CHERRY FUSE','rye-400',.23,'metal|.95|.68|.30|.22|.1','paint|.13|.010|.016|.16|.2',w=.5,h=.62,vertical=False)
    blade(TL(1),1.6,3.6,'ALLEY MAGIC','cinzel-decorative-900',.24,'neon|.46|.20|1|1.1','paint|.02|.014|.05|.16|.2',w=.46)
    blade(TR(1),LR(1)-2.6,3.6,'DISCO DYNASTY','bungee-inline-400',.30,'neon|1|.08|.46|.95','paint|.03|.010|.03|.16|.2',w=.54,side=1)
    blade(TR(2),LR(2)-2.4,3.8,'VELVET SEVENS','limelight-400',.40,'neon|1|.40|.06|.95','paint|.12|.010|.016|.16|.2',w=.66,side=1)
def lanterns():
    """red paper lanterns on wires across the street"""
    W=Geo(); G=Geo(); e=em(G,'prac'); r=random.Random(4)
    for (ax,ay,az),(bx,by,bz),n in (((3.36,10.4,5.5),(-2.7,11.6,5.7),5),((3.5,14.0,5.6),(-2.7,13.6,5.5),5),((3.1,19.0,5.6),(-3.2,18.2,5.7),5),((2.2,24.2,5.8),(-4.6,23.4,5.6),5),((.9,28.2,5.8),(-6.2,28.2,5.7),4)):
        cable(W,[(ax,ay,az),(bx,by,bz)],r=.007,sag=.42,n=22)
        for i in range(n):
            t=(i+.75)/(n+.5); x=ax+(bx-ax)*t; y=ay+(by-ay)*t; z=az+(bz-az)*t-.42*4*t*(1-t); s=r.uniform(.17,.215); W.tube([(x,y,z),(x,y,z-.10)],.004,'iron',5)
            pr=[(s*.42,-s*1.0)]+[(s*(1-.10*(k%2))*math.sin(math.pi*(k+2)/16)**.62,-s*math.cos(math.pi*(k+2)/16)*1.0) for k in range(13)]+[(s*.42,s*1.0)]
            e.push(Matrix.Translation((x,y,z-.10-s))).lathe(pr,'paper|1|.062|.012|.31',20,cap=False).pop()
            for q in (-1,1): W.push(Matrix.Translation((x,y,z-.10-s+q*s*1.0))).lathe([(s*.43,-.018),(s*.45,-.01),(s*.45,.01),(s*.43,.018)],'metal|.85|.62|.26|.3|.3',18).pop()
            W.tube([(x,y,z-.10-2*s),(x,y,z-.10-2*s-.16)],.008,'flat|.32|.03|.02|.7',6)
    W.done('lantern_wires',0)
LZ=1.83                                      # height of the lamp inside the lantern
def centre(show=False):
    g=Geo(); g.lathe([(.86,0),(.86,.13),(.82,.15),(.62,.17),(.62,.30),(.58,.34),(.47,.38),(.455,.95),(.50,1.0),(.56,1.03),(.58,1.08),(.58,1.14),(.55,1.17),(.001,1.18)],'stone',72); o=g.done('pedestal',.004); o.visible_camera=show
    b=Geo(); b.box(-.31,.31,-.31,.31,1.18,1.27,'iron'); b.box(-.42,.42,-.42,.42,2.22,2.30,'iron')
    for a in(-1,1):
        for c in(-1,1): b.tube([(a*.29,c*.29,1.27),(a*.39,c*.39,2.22)],.024,'iron',8)
    b.lathe([(.62,2.30),(.58,2.33),(.20,2.52),(.09,2.60),(.06,2.68),(.001,2.76)],'iron',4)
    if show:
        for i in(-1,0,1): b.push(Matrix.Translation((i*.205-.1,0,LZ-.02))@Matrix.Rotation(math.pi/2,4,'Y')).lathe([(.27,0),(.27,.2)],'emit|1|.8|.5|1.2',40).pop()
        b.tube([(.44,0,1.62),(.55,-.05,1.95),(.57,-.08,2.12)],.014,'metal|.6|.6|.62|.2|.2',10); b.push(Matrix.Translation((.57,-.08,2.17))).lathe([(.001,-.055),(.04,-.04),(.055,0),(.04,.04),(.001,.055)],'paint|.55|.01|.02|.1|.0',24).pop()
    q=b.done('lantern_proxy',0); q.visible_camera=show; light('POINT',(0,0,LZ),(1,1,1),900,.045,'lamp',name='LAMP')
def beyond():
    """a terrace on the far side of the park"""
    p,q=np.array([9.0,-30.0]),np.array([-27.0,-23.0]); n=5; K=[('brick|dark|.5|.5',4,'key'),('stucco|.40|.36|.33|.7',3,'hood'),('brick|stock|.75|.5',4,'stone'),('brick|plum|.6|.5',3,'key'),('brick|red|.6|.5',4,'hood')]
    for i in range(n): a=p+(q-p)*i/n; b=p+(q-p)*(i+1)/n; house('P%d'%i,tuple(a),tuple(b),K[i][1],K[i][0],style=K[i][2],ground='plain',lit=.42,seed=60+i)
def bulbs():
    """strings of warm bulbs over the square"""
    W=Geo(); G=Geo(); e=em(G,'prac'); S=[((8.95,3.3,6.6),(9.1,-5.6,6.4),13,.75),((9.0,-5.7,6.2),(6.85,-8.10,3.75),8,.28),((.55,-9.45,3.62),(-3.6,-4.2,3.9),12,.62)]
    for p,q,n,sg in S:
        cable(W,[p,q],r=.006,sag=sg,n=30)
        for i in range(n):
            t=(i+.5)/n; x,y,z=[p[k]+(q[k]-p[k])*t for k in range(3)]; z-=sg*4*t*(1-t); W.push(Matrix.Translation((x,y,z-.055))).lathe([(.012,0),(.016,.012),(.016,.045),(.010,.055)],'flat|.02|.02|.02|.5',10).pop()
            e.push(Matrix.Translation((x,y,z-.095))).lathe([(.001,-.0345),(.0095,-.0328),(.0180,-.0280),(.0245,-.0205),(.0284,-.0110),(.0290,-.0010),(.0268,.0100),(.0222,.0200),(.0172,.0290),(.0132,.0365),(.0104,.0420)],'emit|1|.62|.28|5',22,cap=False).pop()
            if i%3==1: light('POINT',(x,y,z-.15),(1,.62,.30),9,.03,'prac',name='bulb')
    W.done('bulb_wires',0)
def bicycle(x,y,ang,lean=.16,col='paint|.012|.075|.080|.16|.12'):
    """an old town bicycle standing against something on its left side; x,y is the middle of the bottom, ang the way it points"""
    g=Geo(); z0=float(hz(x,y)) if inside(np.array([x]),np.array([y]),1.5)[0] else .112; g.T=Matrix.Translation((x,y,z0))@Matrix.Rotation(ang,4,'Z')@Matrix.Rotation(lean,4,'X'); R=.345; A_,B_=(-.52,0,R+.012),(.54,0,R+.012); st='metal|.62|.62|.64|.24|.2'; tyre='flat|.012|.012|.013|.55'
    for c0 in (A_,B_):
        g.push(Matrix.Translation(c0)@Matrix.Rotation(math.pi/2,4,'X')); tor=lambda r,q,m,k=10:g.sweep([(q*math.cos(a*2*math.pi/k),q*math.sin(a*2*math.pi/k)) for a in range(k)],[(r*math.cos(t*2*math.pi/56),r*math.sin(t*2*math.pi/56),0) for t in range(56)],m,closed=True)
        tor(R,.019,tyre); tor(R-.021,.0105,st,8); g.lathe([(.001,-.045),(.016,-.045),(.016,-.02),(.010,-.018),(.010,.018),(.016,.02),(.016,.045),(.001,.045)],st,14,cap=False)
        for i in range(28): a=i*2*math.pi/28; b=a+(.32 if i%2 else -.32)*(1 if i%4<2 else -1); g.tube([(.014*math.cos(b),.014*math.sin(b),.022*(1 if i%2 else -1)),((R-.03)*math.cos(a),(R-.03)*math.sin(a),0)],.0013,st,4)
        g.pop(); s0,s1=(40,205) if c0 is A_ else (-8,150); g.sweep([(.026,-.004),(.018,.004),(0,.008),(-.018,.004),(-.026,-.004),(0,.002)],[(c0[0]+(R+.034)*math.cos(math.radians(a)),0,c0[2]+(R+.034)*math.sin(math.radians(a))) for a in np.linspace(s0,s1,26)],col,up=(0,1,0))
    bb=(-.075,0,.295); seat=(-.215,0,.80); hd,hl=(.375,0,.86),(.415,0,.685); T1=lambda p,q,r,m=col:g.tube([p,q],r,m,12)
    T1(bb,seat,.0155); T1((-.20,0,.755),(.382,0,.835),.014); T1(bb,(.412,0,.70),.0165); T1(hd,hl,.019)
    for s in (-1,1): T1((bb[0],s*.02,bb[2]),(A_[0],s*.058,A_[2]),.0095); T1((-.195,s*.014,.735),(A_[0],s*.058,A_[2]),.0075); g.tube(curve([(.418,s*.030,.665),(.434,s*.052,.60),(.468,s*.054,.47),(B_[0],s*.052,B_[2])]),.0095,col,10)
    g.tube([(.366,0,.86),(.352,0,.955),(.372,0,.985),(.40,0,1.0)],.011,st,10); g.tube(curve([(.10,-.265,.965),(.20,-.275,.985),(.32,-.225,1.0),(.40,-.08,1.005),(.40,.08,1.005),(.32,.225,1.0),(.20,.275,.985),(.10,.265,.965)]),.0105,st,10)
    for s in (-1,1): g.tube([(.095,s*.264,.964),(.205,s*.275,.986)],.0165,'flat|.10|.045|.022|.5',10)
    T1(seat,(-.235,0,.905),.0125,st); g.push(Matrix.Translation((-.245,0,.925))); g.add([(.17,0,.012),(.13,.020,.014),(.02,.034,.016),(-.06,.078,.030),(-.115,.082,.040),(-.128,0,.044),(-.115,-.082,.040),(-.06,-.078,.030),(.02,-.034,.016),(.13,-.020,.014)]+[(.165,0,-.018),(.12,.022,-.020),(.02,.040,-.028),(-.06,.086,-.030),(-.118,.090,-.022),(-.134,0,-.018),(-.118,-.090,-.022),(-.06,-.086,-.030),(.02,-.040,-.028),(.12,-.022,-.020)],[tuple(range(10))]+[(i,(i+10),(i+1)%10+10,(i+1)%10) for i in range(10)],'flat|.13|.055|.025|.42',None,True); g.pop()
    g.push(Matrix.Translation((bb[0],-.052,bb[2]))@Matrix.Rotation(math.pi/2,4,'X')).lathe([(.082,-.003),(.090,-.003),(.090,.003),(.082,.003)],st,40,cap=False).pop()
    for a,s in ((.6,-1),(.6+math.pi,1)): e_=(bb[0]+.165*math.cos(a),s*.066,bb[2]-.165*math.sin(a)); T1((bb[0],s*.058,bb[2]),e_,.0085,st); g.box(e_[0]-.045,e_[0]+.045,min(e_[1],e_[1]+s*.085),max(e_[1],e_[1]+s*.085),e_[2]-.011,e_[2]+.011,tyre)
    for q in range(5): g.sweep([(.0028*math.cos(k*1.2566),.0028*math.sin(k*1.2566)) for k in range(5)],[(x_,y_,.70+.052*q) for x_,y_ in ((.470-.004*q,-.145-.006*q),(.655+.012*q,-.145-.006*q),(.655+.012*q,.145+.006*q),(.470-.004*q,.145+.006*q))],'flat|.30|.17|.07|.6',closed=True)
    for i in range(9):
        t=i/8; g.tube([(.655,-.145+.29*t,.70),(.703,-.169+.338*t,.908)],.0024,'flat|.30|.17|.07|.6',5); g.tube([(.470,-.145+.29*t,.70),(.454,-.169+.338*t,.908)],.0024,'flat|.30|.17|.07|.6',5)
        g.tube([(.470+.185*t,-.145,.70),(.454+.249*t,-.169,.908)],.0024,'flat|.30|.17|.07|.6',5); g.tube([(.470+.185*t,.145,.70),(.454+.249*t,.169,.908)],.0024,'flat|.30|.17|.07|.6',5); g.tube([(.470+.185*t,-.145,.70),(.470+.185*t,.145,.70)],.0022,'flat|.30|.17|.07|.6',5)
    T1((.44,0,.715),(.45,0,.77),.02,st); g.push(Matrix.Translation((.462,0,.655))@Matrix.Rotation(math.pi/2,4,'Y')).lathe([(.001,-.03),(.028,-.022),(.040,.006),(.041,.018),(.034,.024),(.001,.027)],st,20,cap=False).pop(); g.done('bicycle_%.1f'%x,0)
def curve(P,k=6):
    """smooth line through the points"""
    P=[Vector(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; O=[]
    for i in range(1,len(Q)-2):
        a,b,c_,d=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(k): t=j/k; O.append(tuple(.5*((2*b)+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t*t*t)))
    return O+[tuple(P[-1])]
def cafe(x,y,ang,z=.112):
    """small round table and two bentwood chairs"""
    g=Geo(); ir='paint|.014|.030|.024|.25|.2'; wd='wood|.34|.17|.08|.3'; g.push(Matrix.Translation((x,y,z))@Matrix.Rotation(ang,4,'Z')); g.lathe([(.001,.735),(.30,.735),(.312,.742),(.312,.755),(.300,.762),(.001,.762)],'metal|.80|.60|.30|.30|.2',44,cap=False); g.lathe([(.040,.10),(.024,.14),(.020,.40),(.030,.44),(.020,.48),(.022,.70),(.06,.735)],ir,18,cap=False)
    for k in range(3): a=k*2*math.pi/3; g.tube([(.02*math.cos(a),.02*math.sin(a),.16),(.14*math.cos(a),.14*math.sin(a),.12),(.25*math.cos(a),.25*math.sin(a),.012)],.013,ir,10)
    for s in (-1,1):
        g.push(Matrix.Translation((s*.62,.04*s,0))@Matrix.Rotation(math.pi/2 if s>0 else -math.pi/2,4,'Z')@Matrix.Rotation(.12*s,4,'Z')); g.lathe([(.001,.452),(.17,.452),(.195,.458),(.198,.470),(.185,.480),(.001,.474)],wd,36,cap=False)
        for q in (-1,1): g.tube([(q*.135,-.13,.452),(q*.165,-.175,.0)],.0125,ir,10); g.tube([(q*.17,.20,.0),(q*.150,.155,.44)],.0125,ir,10)
        g.tube(curve([(-.150,.155,.44),(-.170,.185,.64),(-.135,.215,.82),(0,.225,.885),(.135,.215,.82),(.170,.185,.64),(.150,.155,.44)]),.0125,ir,10); g.tube(curve([(-.10,.165,.47),(-.090,.200,.64),(-.045,.214,.745),(0,.216,.770),(.045,.214,.745),(.090,.200,.64),(.10,.165,.47)]),.0095,ir,8); g.sweep([(.0085*math.cos(k*.785),.0085*math.sin(k*.785)) for k in range(8)],[(.150*math.cos(t*2*math.pi/28),.150*math.sin(t*2*math.pi/28),.24) for t in range(28)],ir,closed=True); g.pop()
    g.push(Matrix.Translation((.06,-.05,.762))).lathe([(.030,0),(.036,.006),(.034,.052),(.030,.052),(.028,.010),(.001,.010)],'flat|.62|.58|.52|.25',18,cap=False).pop(); g.pop(); g.done('cafe_%.1f'%x,.0008,1)
def shrub(x,y,z=.112,r=.23,seed=0,h=.40):
    """clipped bush in a painted tub"""
    g=Geo(); q=random.Random(seed); g.push(Matrix.Translation((x,y,z))@Matrix.Rotation(q.uniform(-.2,.2),4,'Z')); w=.19; m='paint|.020|.040|.034|.26|.2'
    for s in range(4): g.push(Matrix.Rotation(s*math.pi/2,4,'Z')); g.box(-w,w,-w,-w+.02,.03,h,m); g.box(-w+.04,w-.04,-w-.012,-w,.08,h-.06,m); g.box(-w-.012,-w+.022,-w-.012,-w+.022,0,h+.03,m); g.pop()
    g.quad((-w,-w,h-.03),(w,-w,h-.03),(w,w,h-.03),(-w,w,h-.03),'flat|.030|.018|.012|.9'); g.tube([(0,0,h-.05),(.01,0,h+.20)],.018,'flat|.06|.04|.025|.8',8); cz=h+.10+r; L=['flat|.030|.075|.018|.45','flat|.045|.100|.024|.42','flat|.022|.055|.016|.5']
    for i in range(1500):
        a=q.uniform(0,6.283); c0=q.uniform(-1,1); s0=math.sqrt(1-c0*c0); rr=r*(q.uniform(.80,1.02) if i%6 else q.uniform(1.0,1.10)); n=Vector((s0*math.cos(a),s0*math.sin(a),c0)); p=n*rr+Vector((0,0,cz)); t=n.cross(Vector((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1)))).normalized(); b=(n.cross(t)*q.uniform(.6,1)+n*q.uniform(-.2,.8)).normalized(); l=q.uniform(.016,.030); g.add([tuple(p-t*l*.5),tuple(p+b*l*.8+n*.003),tuple(p+t*l*.5),tuple(p-b*l*.8)],[(0,1,2,3)],L[i%3],None,True)
    g.pop(); g.done('shrub_%.1f_%.1f'%(x,y),0)
def bench(x,y,ang,z=.112):
    """cast ends, wooden slats"""
    g=Geo(); g.push(Matrix.Translation((x,y,z))@Matrix.Rotation(ang,4,'Z')); wd='planks'
    for s in (-.78,.78):
        for P in ([(s,-.22,0),(s,-.20,.20),(s,-.23,.40),(s,-.10,.425),(s,.20,.40),(s,.27,.62),(s,.33,.86)],[(s,.30,0),(s,.24,.18),(s,.20,.40)],[(s,-.20,.42),(s,-.24,.56),(s,-.16,.63),(s,.05,.64),(s,.26,.62)],[(s,-.20,.20),(s,.0,.15),(s,.24,.18)]): g.tube(P,.018,'iron',10)
    for i in range(5): v=-.215+i*.092; g.box(-.86,.86,v,v+.070,.436-.004*i,.464-.004*i,wd)
    for i in range(4): t=i/3; g.box(-.86,.86,.215+.085*t,.240+.085*t,.52+.105*i,.585+.105*i,wd)
    g.pop(); g.done('bench_%.1f'%x,.004,2)
def life():
    """things people leave in a street"""
    cafe(-2.02,10.35,math.pi/2+.12); bicycle(2.86,9.72,math.pi/2+.08,lean=.13)
    m,W=T_(RING[4],RING[5]); dh=W-1.55
    for k,u in enumerate((dh-.36,dh+1.36)): p=m@Vector((u,-.30,0)); shrub(p.x,p.y,seed=11+k)
    for k,(x,y) in enumerate(((-2.42,14.75),(2.38,15.6))): shrub(x,y,seed=21+k,r=.21)
    m,W=T_(RING[8],RING[9]); p=m@Vector((W*.40,-.42,0)); d=m.to_3x3()@Vector((1,0,0)); bench(p.x,p.y,math.atan2(d.y,d.x))
LEAF=[(0,-.12,0),(.30,-.06,.05),(.46,.16,.09),(.22,.34,.03),(.17,.62,.02),(0,1.0,-.07),(-.17,.62,.02),(-.22,.34,.03),(-.46,.16,.09),(-.30,-.06,.05),(0,.24,-.05)]
def leaf(g,p,n,l,mat,q,down=.9):
    """a lobed leaf at p that faces n, its tip looks down"""
    n=Vector(n).normalized(); b=Vector((q.gauss(0,.45),q.gauss(0,.2),-down)); b=(b-n*b.dot(n)); b=b.normalized() if b.length>1e-3 else n.orthogonal().normalized(); t=b.cross(n); p=Vector(p)
    g.add([tuple(p+(t*a+b*c+n*d)*l) for a,c,d in LEAF],[(10,i,(i+1)%10) for i in range(10)],mat,None,True)
IVY=['flat|.022|.060|.016|.40','flat|.034|.084|.020|.36','flat|.016|.044|.014|.45','flat|.060|.105|.026|.40','flat|.085|.060|.018|.45']
def ivy(g,seed=5,keep=None):
    """climbs beside the rain pipe and leans over the first window"""
    q=random.Random(seed); free=lambda x,z:not any(a-.06<x<a+w+.06 and b-.10<z<b+h+.06 for a,b,w,h in (keep or ()))
    def grow(x,z,a,n,r,up,wide,dens):
        P=[]
        for i in range(n):
            a+=q.gauss(0,.30); a+=(up-a)*.22; x2,z2=x+math.sin(a)*.085,z+math.cos(a)*.085
            if not free(x2,z2): a=up+q.choice((-.5,.5)); x2,z2=x+math.sin(a)*.05,z+abs(math.cos(a))*.085
            if not free(x2,z2): break
            x,z=x2,z2; P.append((x,-.010-.012*q.random(),z)); k=1-i/n
            for j in range(int(dens*(.45+.55*k)+q.random())):
                px,pz=x+q.gauss(0,wide*(.35+.65*k)),z+q.gauss(0,.06)
                if free(px,pz): leaf(g,(px,-.016-.13*q.random()**1.5*(.4+.6*k),pz),(q.gauss(0,.42),-1,q.gauss(.22,.32)),q.uniform(.040,.088),IVY[min(4,int(q.random()**1.25*4.3))] if q.random()>.05 else IVY[4],q)
            if i>4 and q.random()<.085 and n>16: grow(x,z,up+q.choice((-1,1))*q.uniform(.6,1.3),int(n*q.uniform(.22,.42)),r*.6,up+q.choice((-1,1))*.7,wide*.7,dens*.75)
        if len(P)>2: g.tube(P,r,'flat|.060|.040|.024|.8',6)
    for x,n in ((2.78,96),(2.98,84),(3.16,66),(2.70,60)): grow(x,.12,0,n,.012,0,.105,7)
    grow(3.10,6.86,1.2,34,.009,1.46,.060,7); grow(3.15,7.10,1.0,30,.008,1.35,.07,6); grow(3.12,3.62,1.3,20,.007,1.57,.045,5)
def windowbox(g,xc,z,seed=0,pet=((.55,.012,.030),(.70,.030,.060))):
    """a trough of geraniums on two brackets under a sill"""
    q=random.Random(seed); w=.67; y0,y1=-.315,-.115; zt=z-.050; zb=zt-.19; m='paint|.018|.045|.040|.24|.25'
    g.box(xc-w,xc+w,y0,y0+.016,zb,zt,m); g.box(xc-w,xc+w,y1-.016,y1,zb,zt,m); g.box(xc-w,xc-w+.016,y0+.016,y1-.016,zb,zt,m); g.box(xc+w-.016,xc+w,y0+.016,y1-.016,zb,zt,m); g.box(xc-w,xc+w,y0,y1,zb-.004,zb+.010,m); g.box(xc-w-.012,xc+w+.012,y0-.014,y0-.001,zt-.034,zt+.002,m); g.quad((xc-w,y0,zt-.03),(xc+w,y0,zt-.03),(xc+w,y1,zt-.03),(xc-w,y1,zt-.03),'flat|.030|.018|.012|.9')
    for k in (-.44,.44): g.tube([(xc+k,-.005,zb-.20),(xc+k,-.05,zb-.16),(xc+k,-.16,zb-.10),(xc+k,-.28,zb-.012)],.009,'iron',8); g.tube([(xc+k,-.005,zb-.010),(xc+k,y0,zb-.010)],.008,'iron',8); g.box(xc+k-.02,xc+k+.02,-.012,0,zb-.24,zb+.01,'iron')
    for i in range(760):
        u=q.uniform(-w-.02,w+.02); v=q.uniform(y0-.05,y1+.015); h=(.17+.05*math.sin(u*9+seed))*q.random()**.8*(1-.5*abs(u/w)**4); leaf(g,(xc+u,v,zt+h),(q.gauss(0,.5),-.75+q.gauss(0,.4),.7+q.gauss(0,.35)),q.uniform(.030,.055),IVY[i%4],q,.4)
    for i in range(13):
        u=q.uniform(-w,w); n=q.randint(4,11); P=[(xc+u,y0+.03,zt)]+[(xc+u+q.gauss(0,.012)*j,y0-.024-.010*math.sin(j),zt+.01-.030*j) for j in range(n)]; g.tube(P,.0022,IVY[3],4)
        for j,p in enumerate(P[1:]):
            for _ in (0,1): leaf(g,(p[0]+q.gauss(0,.018),p[1]-.012*q.random(),p[2]),(q.gauss(0,.5),-1,q.gauss(.2,.4)),q.uniform(.026,.044),IVY[(i+j)%4],q)
    for i in range(15):
        u=(i+.5)/15*2*w-w+q.gauss(0,.03); v=q.uniform(y0-.03,y1-.02); h=q.uniform(.12,.25); c=Vector((xc+u,v,zt+h)); g.tube([(xc+u*.96,v+.02,zt),tuple(c)],.0022,IVY[3],4); mt='flat|%.3f|%.3f|%.3f|.5'%pet[i%len(pet)]; R=q.uniform(.026,.040)
        for k in range(46):
            d=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(.25,1))).normalized(); t=d.orthogonal().normalized(); t.rotate(Matrix.Rotation(q.uniform(0,6.28),3,d)); b=d.cross(t); o=c+d*R*q.uniform(.75,1.05); s=q.uniform(.008,.0125); g.add([tuple(o-t*s),tuple(o+b*s+d*.003),tuple(o+t*s),tuple(o-b*s+d*.003)],[(0,1,2,3)],mt,None,True)
def cat(T,loc,s=1.0,turn=0.):
    """a black cat that sits and watches the street"""
    nu,nv=24,14; S=np.array([(math.sin(math.pi*j/nv)*math.cos(2*math.pi*i/nu),math.sin(math.pi*j/nv)*math.sin(2*math.pi*i/nu),-math.cos(math.pi*j/nv)) for j in range(nv+1) for i in range(nu)]); FS=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)]; VV=[]; FF=[]
    def ball(c,r,rot=None): m=np.array(Matrix.Translation(c)@(rot or Matrix())@Matrix.Diagonal((*r,1))); b=len(VV)*len(S); VV.append(S@m[:3,:3].T+m[:3,3]); FF.extend((x+b,y+b,z+b,w+b) for x,y,z,w in FS)
    def rod(a,b,r0,r1):
        a,b=Vector(a),Vector(b)
        for i in range(30): t=i/29; ball(a.lerp(b,t),(r0+(r1-r0)*t,)*3)
    ball((0,.050,.086),(.084,.090,.086)); ball((0,.012,.170),(.060,.064,.112),Matrix.Rotation(.16,4,'X')); ball((0,-.016,.236),(.046,.046,.050)); ball((0,-.034,.292),(.0535,.050,.0455)); ball((0,-.074,.280),(.0235,.018,.0165))
    for k in (-1,1):
        ball((k*.024,-.066,.286),(.018,.016,.015)); rod((k*.030,-.030,.175),(k*.029,-.062,.020),.0215,.0150); ball((k*.029,-.074,.013),(.0175,.026,.013)); ball((k*.062,.026,.062),(.036,.064,.060)); ball((k*.062,-.052,.014),(.0165,.032,.0135))
        a,b=Vector((k*.0285,-.024,.312)),Vector((k*.0445,-.022,.362))
        for i in range(26): t=i/25; ball(a.lerp(b,t),(.0265*(1-t)**.85+.0026,.0125*(1-t)+.0024,.007))
        ball((k*.030,-.050,.281),(.024,.026,.021))
    P=curve([(.020,.120,.030),(.085,.100,.022),(.122,.040,.020),(.130,-.030,.018),(.132,-.078,.010),(.134,-.094,-.030),(.136,-.092,-.105),(.150,-.092,-.165),(.185,-.092,-.195)],5)
    P=[Vector(P[i]).lerp(Vector(P[i+1]),j/4) for i in range(len(P)-1) for j in range(4)]
    for i,p in enumerate(P): t=i/(len(P)-1); ball(p,(.0145*(1-t)+.0100*t,)*3)
    me=bpy.data.meshes.new('cat'); me.from_pydata([tuple(v) for v in np.concatenate(VV)],[],FF); me.update(); o=bpy.data.objects.new('cat',me); bpy.context.scene.collection.objects.link(o); o.matrix_world=T@Matrix.Translation(loc)@Matrix.Rotation(turn,4,'Z')@Matrix.Scale(s,4)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.0032*s; r.use_smooth_shade=True; f=o.modifiers.new('s','SMOOTH'); f.factor=.5; f.iterations=9; me.materials.append(MAT('flat|.010|.0088|.0092|.42'))
    g=Geo(); g.T=o.matrix_world.copy()
    for k in (-1,1): g.push(Matrix.Translation((k*.0205,-.0795,.2985))@Matrix.Rotation(k*.34,4,'Z')@Matrix.Rotation(k*-.22,4,'Y')@Matrix.Diagonal((1.0,.55,.72,1))).lathe([(.0004,-.0080),(.0046,-.0066),(.0070,-.0038),(.0080,0),(.0070,.0038),(.0046,.0066),(.0004,.0080)],'glow|.60|.52|.06|.16',18,cap=False).pop().push(Matrix.Translation((k*.0205+k*.0014,-.0835,.2985))@Matrix.Diagonal((.30,.35,.70,1))).lathe([(.0004,-.0080),(.0070,-.0038),(.0080,0),(.0070,.0038),(.0004,.0080)],'flat|.002|.002|.002|.15',12,cap=False).pop()
    g.done('cat_eyes',0)
def front_garden():
    """the house with the questions: ivy, boxes with flowers, two lamps, a bench, a bicycle and a cat"""
    m,W=T_(RING[10],RING[0]); g=Geo(); g.T=m; cx,pit=7.4,2.14; X=[cx+(i-1.5)*pit for i in range(4)]; K=[(x-.76,z,1.52,2.10) for x in X for z in (1.10,4.42)]+[(.75,1.10,.92,2.0),(.75,4.42,.92,2.0)]
    ivy(g,5,K); g.done('ivy',0); g=Geo(); g.T=m
    for i,z,s in ((1,4.42,1),(3,4.42,2),(0,1.10,3),(2,1.10,4)): windowbox(g,X[i],z,s)
    g.done('boxes',0); g=Geo(); g.T=m; lampwall(g,cx,5.70,30); lampwall(g,cx,2.46,30); g.done('house_lamps',.0015,2)
    cat(m,(X[3]+.40,-.040,1.106),.95,-.35)
    p=m@Vector((X[1]+.02,-.34,0)); bicycle(p.x,p.y,math.pi/2,lean=-.085,col='paint|.14|.016|.014|.18|.12'); p=m@Vector((X[0]+.05,-.46,0)); bench(p.x,p.y,math.pi/2); p=m@Vector((cx+pit,-.36,0)); shrub(p.x,p.y,seed=31,r=.24)
def haze(): pass
def build(show=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); kit._M.clear(); quarter._LP.clear(); E.clear(); SIGNS.clear(); META.clear()
    sc=bpy.context.scene; vl=sc.view_layers[0]
    for n in ('amb','prac','lamp','win'): vl.lightgroups.add(name=n)
    world(2.1); street(); ring(); kiosk(); blades(); lanterns(); beyond(); bulbs(); ground(); centre(show); life(); front_garden()
    for i,(x,y,w,d,h,a) in enumerate([(12,24,14,8,19,.5),(20,14,12,8,17,1.1),(-17,20,12,8,16,-.7),(-20,4,12,8,18,-1.5),(31.5,-7.5,15,8,18,1.75),(16,-26,12,8,18,2.6),(-24,-10,12,8,17,-1.9),(2,48,22,9,16,.1),(-22,42,18,9,15,-.5)]): far_block(x,y,w,d,h,-a,i)
    for t in SIGNS:
        if t.data.materials and t.data.materials[0].name.startswith('neon'): t.lightgroup='prac'
    for grp,g in E.items():
        g.T=Matrix(); g.stack=[]; o=g.done('EMIT_'+grp,0); o.lightgroup=grp
    json.dump(dict(META=META,STOPS=STOPS,RING=RING,LEFT=LEFT,RIGHT=RIGHT),open(os.path.join(HERE,'meta.json'),'w'))
PLX,PLY=.772,.407
def plate_size(st,W):
    W,hx,hy={'F':(W*15//13,.620,.360),'I':(W,PLX,.48),'J':(W,.800,.520)}.get(st,(W,PLX,PLY)); W=W//2*2; return W,int(round(W*hy/hx/2)*2),hx,hy
def camera(st,aspect=1512/827,over=1.0,hx=None):
    s=STOPS[st] if isinstance(st,str) else st; c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o)
    o.location=s['p']; y,p=math.radians(s['yaw']),math.radians(s['pitch']); d=Vector((math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p))); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.sensor_fit='HORIZONTAL' if hx else 'VERTICAL'; c.angle=2*math.atan(hx if hx else math.tan(math.radians(s['fov'])/2)*over); c.clip_end=300; c.clip_start=.02; bpy.context.scene.camera=o; return o
