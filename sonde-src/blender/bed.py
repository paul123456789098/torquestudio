# Sonde rebuild: the bedroom unit. h(cm) turns human centimetres into rack millimetres (1:7).
import numpy as np, random, math, os
from lib import *
import bmesh
import rack
from mathutils import noise
K=10/7.0
def h(*a): return tuple(x*K for x in a) if len(a)>1 else a[0]*K
RW,RD,RH=430,326,210                      # room: width, depth, height in rack mm
RY=4; RZ=6                                 # room origin: front wall plane, floor level inside the unit
BX=(-134,152); BY=(148,320); TZ=34         # bed in cm: top of the mattress 34 cm above the floor
def mats():
    mat('plaster',(.74,.69,.60),0,.85); mat('oak',(.42,.25,.12),0,.48); mat('oakfloor',(.30,.175,.085),0,.5); mat('sheet',(.78,.75,.69),0,.9); mat('duvet',(.80,.77,.71),0,.92)
    mat('pillow',(.82,.79,.74),0,.92); mat('throw',(.62,.11,.03),0,.95); mat('sock',(.33,.34,.35),0,.95); mat('sockaccent',(.80,.14,.03),0,.95); mat('brass',(.80,.56,.26),1,.24)
    mat('opal',(.9,.86,.78),0,.35); mat('book1',(.10,.16,.22),0,.7); mat('book2',(.60,.13,.05),0,.7); mat('book3',(.72,.66,.52),0,.7); mat('page',(.82,.78,.68),0,.9); mat('phone',(.02,.022,.025),0,.2); mat('phoneback',(.30,.32,.34),0,.35)
    mat('rug',(.44,.41,.36),0,.97); mat('slipper',(.20,.21,.22),0,.95); mat('mug',(.80,.78,.73),0,.22); mat('coffee',(.05,.022,.01),0,.15); mat('leaf',(.09,.17,.07),0,.55); mat('pot',(.55,.28,.17),0,.8); mat('frame',(.05,.045,.04),0,.4); mat('print',(.80,.77,.70),0,.7); mat('laptop',(.62,.63,.63),1,.36); mat('blackp',(.03,.03,.03),0,.5)
def bed_xy(x_cm,y_cm):
    """bed-centred human cm -> room mm"""
    return ((BX[0]+BX[1])/2+x_cm*K,(BY[0]+BY[1])/2+y_cm*K)
def from_npz(path,uvs=True):
    p=np.load(path,allow_pickle=True); bm=bmesh.new(); u=bm.loops.layers.uv.new('UVMap')
    cx=(BX[0]+BX[1])/2; cy=(BY[0]+BY[1])/2; vs=[]
    for x,y,z in p['v']: vs.append(bm.verts.new(((cx+x*100*K)*U,(cy+y*100*K)*U,(RZ+z*100*K)*U)))
    uv=p['uv'] if uvs and p['uv'].ndim==2 else None; n=0
    for f in p['f']:
        try: F=bm.faces.new([vs[i] for i in f])
        except ValueError: n+=len(f); continue
        for l in F.loops:
            if uv is not None: l[u].uv=uv[n]
            n+=1
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def from_grid(path):
    import struct
    b=open(path,'rb').read(); nx,ny=struct.unpack('ii',b[:8]); v=np.frombuffer(b[8:],np.float32).reshape(-1,3); X,Y=bed_xy(0,0)
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UVMap'); vs=[bm.verts.new(((X+x*100*K)*U,(Y+y*100*K)*U,(RZ+z*100*K)*U)) for x,y,z in v]
    for j in range(ny-1):
        for i in range(nx-1):
            f=bm.faces.new((vs[j*nx+i],vs[j*nx+i+1],vs[(j+1)*nx+i+1],vs[(j+1)*nx+i]))
            for l,(a,b_) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[u].uv=(a/(nx-1),b_/(ny-1))
    return bm
def thicken(bm,top_cm,seed=0,amp=.6,sub=1):
    """a duvet has loft: push the top out along smoothed normals, close the rim, add soft fine wrinkles"""
    u=bm.loops.layers.uv.active
    if sub: bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1,use_grid_fill=True,smooth=1.0)
    bm.normal_update(); nr={v:v.normal.copy() for v in bm.verts}
    for _ in range(5): nr={v:(nr[v]+sum((nr[e.other_vert(v)] for e in v.link_edges),Vector())/max(1,len(v.link_edges))).normalized() for v in bm.verts}
    if sum(n.z for n in nr.values())<0:
        bmesh.ops.reverse_faces(bm,faces=bm.faces); nr={v:-n for v,n in nr.items()}
    rim={v for v in bm.verts if v.is_boundary}; dist={v:0 for v in rim}; fr=list(rim)
    for k in range(1,7):
        nx=[]
        for v in fr:
            for e in v.link_edges:
                w=e.other_vert(v)
                if w not in dist: dist[w]=k; nx.append(w)
        fr=nx
    co={v:v.co.copy() for v in bm.verts}; T=top_cm*K*U
    for v in bm.verts:
        d=dist.get(v,7); f=math.sqrt(1-(1-min(d/7,1))**2); p=co[v]/U/K
        w=noise.noise(p*.115+Vector((seed,0,0)))*.9+noise.noise(p*.27+Vector((0,seed,3)))*.45+noise.noise(p*.62)*.16
        v.co=co[v]+nr[v]*(T*(.12+.88*f)+w*amp*f*K*U)
    return bm
def pillow(cx,cy,cz,w,d,t,rz,seed,dent=None):
    n=64; m=46; bm=bmesh.new(); u=bm.loops.layers.uv.new('UVMap'); G={}
    for s in(1,-1):
        for i in range(n+1):
            for j in range(m+1):
                a=2*i/n-1; b=2*j/m-1
                if s==-1 and (i in(0,n) or j in(0,m)): G[s,i,j]=G[1,i,j]; continue
                k=(max(0,1-abs(a)**2.6)**.62)*(max(0,1-abs(b)**2.6)**.62); pin=1-.075*(1-abs(b)**2)*abs(a)**3-.0; pin2=1-.085*(1-abs(a)**2)*abs(b)**3
                p=Vector((a*3+seed,b*2.2,s)); wr=noise.noise(p*1.1)*.10+noise.noise(p*2.6)*.05
                crease=.10*math.sin(9*b+3*a+seed)*max(0,abs(a)-.55)+.07*math.sin(11*a+seed)*max(0,abs(b)-.6)
                z=s*t/2*k*(1+wr+crease); 
                if s==1 and dent: z-=dent[2]*math.exp(-((a-dent[0])**2+(b-dent[1])**2)/dent[3])
                if s==-1: z*=.45
                G[s,i,j]=bm.verts.new((a*w/2*pin,b*d/2*pin2,z))
    for s in(1,-1):
        for i in range(n):
            for j in range(m):
                q=[G[s,i,j],G[s,i+1,j],G[s,i+1,j+1],G[s,i,j+1]]; q=q if s==1 else q[::-1]
                try: f=bm.faces.new(q)
                except ValueError: continue
                for l,(x,y) in zip(f.loops,[(i,j),(i+1,j),(i+1,j+1),(i,j+1)] if s==1 else [(i,j+1),(i+1,j+1),(i+1,j),(i,j)]): l[u].uv=(x/n*.35,y/m*.25)
    X,Y=bed_xy(cx,cy)
    M=Matrix.Translation((X*U,Y*U,(RZ+cz*K)*U))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(K*U,4)
    bmesh.ops.transform(bm,matrix=M,verts=bm.verts); return bm
def pillow_npz(path,cx=-66,cy=6,cz=TZ+6,rz=math.pi/2-.06):
    """same pillow in metres for the cloth solver"""
    bm=pillow(cx,cy,cz,72,48,17,rz,1.7,(.1,-.05,3.2,.35)); X,Y=bed_xy(0,0); v=np.array([[(q.co.x/U-X)/K/100,(q.co.y/U-Y)/K/100,(q.co.z/U-RZ)/K/100] for q in bm.verts],np.float32); bm.verts.index_update()
    np.savez_compressed(path,v=v,f=np.array([[q.index for q in f.verts] for f in bm.faces],np.int32),uv=None); bm.free(); print('pillow',v.min(0),v.max(0))
def hbox(sx,sy,sz,x,y,z,b=.6,seg=2):
    """box given in human cm, standing on z"""
    return box(*h(sx,sy,sz),b*K,seg,(x*K,y*K,z*K+sz*K/2))
def rm(x_cm,y_cm): return (-RW/2+x_cm*K, RY+y_cm*K)       # from the left front corner, cm
def room():
    G=Group('room'); x0,x1=-RW/2,RW/2; y0,y1=RY,RY+RD; z0,z1=RZ,RZ+RH; t=3
    G.add(box(RW+8,t,RH+8,0,1,(0,y1+t/2,(z0+z1)/2)),'plaster')
    G.add(box(t,RD,RH+8,0,1,(x0-t/2,(y0+y1)/2,(z0+z1)/2)),'plaster')
    wy,wz=rack.WIN[0],rack.WIN[1]-rack.uz(rack.BED_U)
    G.add(plate([rr(RD,RH+8,.1,(y0+y1)/2,(z0+z1)/2,1),oval(rack.WIN[2],rack.WIN[3],wy,wz,72)],t,.0,1,'YZ',(x1+t,0,0)),'plaster')
    G.add(box(RW+8,RD,t,0,1,(0,(y0+y1)/2,z1+t/2)),'plaster')
    # window sleeve between the room and the side of the rack
    bm=bmesh.new(); A=oval(rack.WIN[2],rack.WIN[3],wy,wz,72); r0=[bm.verts.new((x1*U,a*U,b*U)) for a,b in A]; r1=[bm.verts.new((281*U,a*U,b*U)) for a,b in A]
    for i in range(72): bm.faces.new((r0[i],r1[i],r1[(i+1)%72],r0[(i+1)%72]))
    G.add(bm,'oak')
    G.add(plate([oval(rack.WIN[2]+9,rack.WIN[3]+9,wy,wz,72),oval(rack.WIN[2]-1,rack.WIN[3]-1,wy,wz,72)],3.4,1.0,3,'YZ',(0,0,0)),'oak',Matrix.Translation(((x1-1)*U,0,0))@Matrix.Scale(-1,4,(1,0,0)))
    # floor: oak boards with real gaps
    rnd=random.Random(4); y=y0; 
    while y<y1-1:
        w=min(17.2,y1-y); x=x0-rnd.random()*120
        while x<x1:
            L=150+rnd.random()*150; a,b=max(x,x0),min(x+L,x1)
            if b-a>2: G.add(box(b-a-.35,w-.35,3,.22,1,((a+b)/2,y+w/2,z0-1.5+rnd.uniform(-.12,.05))),'oakfloor')
            x+=L
        y+=w
    G.add(box(RW,RD,1,0,1,(0,(y0+y1)/2,z0-3.4)),'blackp')
    # skirting
    G.add(box(RW,1.6,8,.4,2,(0,y1-.8,z0+4)),'plaster'); G.add(box(1.6,RD,8,.4,2,(x0+.8,(y0+y1)/2,z0+4)),'plaster')
    return G
def furniture(G,morning=False):
    X,Y=bed_xy(0,0)
    # platform, mattress with a fitted sheet
    G.add(hbox(212,128,9,X/K,Y/K,RZ/K+5,.7,3),'oak'); G.add(hbox(190,106,6,X/K,Y/K,RZ/K,.3,1),'blackp')
    bm=hbox(200,120,20,X/K,Y/K,RZ/K+14,6,6); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>6*U],cuts=14,use_grid_fill=True)
    bm.normal_update()
    for v in bm.verts: v.co+=v.normal*(noise.noise(v.co*9)*.35+noise.noise(v.co*24)*.12)*K*U*.5
    G.add(bm,'sheet')
    nx,ny=rm(19,205)
    # nightstand: oak drum with a drawer line
    G.add(lathe([(0,0),(15.5*K,0),(16*K,.5*K),(16*K,20*K),(16.6*K,20.4*K),(16.6*K,21.6*K),(16.2*K,22*K),(0,22*K)],64,'Z',(nx,ny,RZ),caps=False),'oak')
    G.add(lathe([(16.12*K,9*K),(16.12*K,9.5*K)],64,'Z',(nx,ny,RZ),caps=False),'blackp')
    # lamp: brass foot and stem, opal globe
    lx,ly,lz=nx-3*K,ny+3*K,RZ+22*K
    G.add(lathe([(0,0),(6*K,0),(6.2*K,.3*K),(6.2*K,1.1*K),(5.6*K,1.5*K),(1.0*K,1.7*K),(.62*K,2.4*K),(.62*K,12*K),(3.2*K,12.4*K),(3.6*K,13.2*K),(3.6*K,14*K)],48,'Z',(lx,ly,lz),caps=False),'brass')
    globals()['LAMP']=(lx,ly,lz+20.3*K,7.2*K)
    # books, phone face down, glass of water
    def book(w,d,t,x,y,z,a,m):
        M=tr(x,y,z)@rot(a,'Z'); G.add(box(w*K,d*K,.35*K,.08*K,1,(0,0,.18*K)),m,M); G.add(box(w*K,d*K,.35*K,.08*K,1,(0,0,(t-.18)*K)),m,M); G.add(box((w-.8)*K,(d-.8)*K,(t-.7)*K,.05*K,1,(.2*K,0,t/2*K)),'page',M); G.add(box(.4*K,d*K,t*K,.15*K,2,(-w/2*K,0,t/2*K)),m,M)
    phx,phy=nx+7*K,ny-7*K
    G.add(box(7.4*K,15*K,.85*K,.38*K,3,(0,0,.43*K)),'phoneback',tr(phx,phy,lz)@rot(-28,'Z')); G.add(box(2.6*K,2.6*K,.3*K,.12*K,2,(-1.7*K,5.2*K,.95*K)),'phone',tr(phx,phy,lz)@rot(-28,'Z'))
    # shelf on the left wall with books and a plant
    sx=-RW/2; sz=RZ+92*K
    G.add(box(17*K,74*K,2.2*K,.25*K,2,(sx+8.5*K,RY+128*K,sz)),'oak')
    yy=RY+98*K; rnd=random.Random(7)
    for i,(t,hh,m) in enumerate([(3.2,21,'book1'),(2.4,19,'book3'),(4.0,22.5,'book2'),(2.0,18,'book1'),(3.0,21,'book3'),(2.6,20,'book1')]):
        M=tr(sx+(1+6.8)*K,yy+t/2*K,sz+1.1*K); G.add(box(13.5*K,t*K,hh*K,.25*K,2,(0,0,hh/2*K)),m,M); G.add(box(12.8*K,(t-.7)*K,(hh+.02)*K,.05*K,1,(-.5*K,0,hh/2*K)),'page',M@tr(0,0,.12*K)); yy+=(t+.15)*K
    G.add(lathe([(0,0),(4.2*K,0),(5.4*K,8.6*K),(5.6*K,9.4*K),(5.0*K,9.4*K),(4.6*K,8.2*K),(0,8.2*K)],36,'Z',(sx+8.5*K,RY+152*K,sz+1.1*K),caps=False),'pot')
    for i in range(15):
        a=i*2.4+rnd.random(); L=(11+rnd.random()*9)*K; lean=.35+rnd.random()*.65; bm=bmesh.new(); pr=None; n=9
        for k in range(n):
            s=k/(n-1); w=math.sin(math.pi*min(1,s*.93+.06))**.8*1.55*K; r=(1.0*K+L*math.sin(lean*s*1.25)*.72); z=9*K+L*math.cos(lean*s*1.15)*s
            c=Vector((math.cos(a)*r,math.sin(a)*r,z)); q=Vector((-math.sin(a),math.cos(a),0)); up=Vector((0,0,.22*w))
            row=[bm.verts.new((c-q*w+up)*U),bm.verts.new(c*U),bm.verts.new((c+q*w+up)*U)]
            if pr:
                for j in(0,1): bm.faces.new((pr[j],pr[j+1],row[j+1],row[j]))
            pr=row
        G.add(bm,'leaf',tr(sx+8.5*K,RY+152*K,sz+1.1*K))
    # framed print on the back wall? kept clear for the report. Rug, slippers, closed laptop in front
    ry=RY+44*K; rx=(BX[0]+BX[1])/2+8*K
    bm=lathe([(0,0),(0.1,1.1*K),(46*K,1.1*K),(47.5*K,.8*K),(48*K,0)],96,'Z',(0,0,0),caps=False); bmesh.ops.scale(bm,vec=(1.55,.82,1),verts=bm.verts)
    G.add(bm,'rug',tr(rx,ry,RZ))
    for s,(dx,dy,a) in enumerate([(-20,10,8),(-7,7,-9)]):
        M=tr(rx+dx*K,ry+dy*K,RZ+1.1*K)@rot(a,'Z')
        bm=box(9.6*K,26*K,1.6*K,.75*K,3,(0,0,.8*K)); G.add(bm,'slipper',M)
        bm=bmesh.new(); n=18; m=10; R={}
        for i in range(n+1):
            t=math.pi*i/n
            for j in range(m+1):
                s2=j/m; w=(4.9-1.0*s2**2.4)*K; hh=(6.4-3.6*s2**1.6)*K; yy=(-1+13.6*s2)*K; R[i,j]=bm.verts.new((math.cos(t)*w*U,yy*U,(1.2*K+math.sin(t)**.8*hh)*U))
        for i in range(n):
            for j in range(m): bm.faces.new((R[i,j],R[i,j+1],R[i+1,j+1],R[i+1,j]))
        bm.normal_update(); G.add(bm,'slipper',M)
    M=tr(rx+38*K,ry-3*K,RZ+1.15*K)@rot(17,'Z'); G.add(box(31*K,22*K,1.55*K,.5*K,3,(0,0,.78*K)),'laptop',M); G.add(box(30.4*K,21.4*K,.12*K,0,1,(0,0,.72*K)),'blackp',M)
    return G
def mug(G):
    nx,ny=rm(19,205); lz=RZ+22*K; M=tr(nx+1*K,ny-10*K,lz); G.add(lathe([(0,.3*K),(3.4*K,.3*K),(4.0*K,0),(4.15*K,.5*K),(4.15*K,9*K),(3.95*K,9.2*K),(3.75*K,9*K),(3.75*K,7.6*K)],40,'Z',(0,0,0),caps=False),'mug',M); G.add(lathe([(0,7.6*K),(3.76*K,7.6*K)],40,'Z',(0,0,0),caps=False),'coffee',M)
    G.add(tube([(4.0*K+2.8*K*math.sin(t),0,4.8*K+2.6*K*math.cos(t)) for t in [math.pi*i/14 for i in range(15)]],.55*K,10),'mug',M)
def lamp_globe():
    G=Group('globe'); x,y,z,r=LAMP; G.add(lathe([(r*math.sin(t),-r*math.cos(t)) for t in [math.pi*i/28 for i in range(29)]],48,'Z',(x,y,z),caps=False),'opal'); return G.build()
def sock(G):
    """one foot out of the blanket"""
    X,Y=bed_xy(95,-25); bm=bmesh.new(); u=bm.loops.layers.uv.new('UVMap'); rings=[]; n=28
    # path: shin comes out of the duvet, ankle, foot lying on its side, toes to the viewer
    P=[(-26,6,9.5,5.6,5.6),(-16,4,9,5.2,5.3),(-7,2,8,4.6,4.9),(-1,.5,6.8,4.4,5.2),(4,-2.5,5.6,4.3,5.7),(7,-7.5,4.9,4.1,5.0),(8.4,-13,4.5,3.7,4.7),(9.3,-18.5,4.0,3.1,4.5),(9.8,-22,3.4,2.4,3.9),(10,-24.2,3.0,1.3,2.6),(10,-24.9,2.9,.15,.3)]
    C=[Vector((X/K+a,Y/K+b,TZ+c-.8)) for a,b,c,_,_ in P]
    fine=[]
    for i in range(len(P)-1):
        for k in range(5):
            t=k/5; p0=C[max(i-1,0)];p1=C[i];p2=C[i+1];p3=C[min(i+2,len(C)-1)]
            q=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3); fine.append((q,P[i][3]*(1-t)+P[i+1][3]*t,P[i][4]*(1-t)+P[i+1][4]*t))
    fine.append((C[-1],P[-1][3],P[-1][4])); N=len(fine)
    for i,(c,rv,rh_) in enumerate(fine):
        d=(fine[min(i+1,N-1)][0]-fine[max(i-1,0)][0]).normalized(); s=d.cross(Vector((0,0,1))).normalized(); up=s.cross(d)
        rings.append([bm.verts.new((c+s*math.cos(2*math.pi*k/n)*rh_+up*math.sin(2*math.pi*k/n)*rv+Vector((0,0,.12*noise.noise(Vector((i*.4,k*.35,0))))))*K*U) for k in range(n)])
    fa=[]
    for i in range(N-1):
        for k in range(n):
            f=bm.faces.new((rings[i][k],rings[i][(k+1)%n],rings[i+1][(k+1)%n],rings[i+1][k])); fa.append((i/(N-1),f))
            for l,(a,b) in zip(f.loops,[(k,i),(k+1,i),(k+1,i+1),(k,i+1)]): l[u].uv=(a/n*.2,b/N*.3)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    toe=bmesh.new(); toe=bm.copy(); bm.faces.ensure_lookup_table(); toe.faces.ensure_lookup_table(); idx=[f.index for _,f in fa]
    for i,(t,f) in enumerate(fa): f.tag=t>.80
    kill=[f for f in bm.faces if f.tag]; tk=[toe.faces[f.index] for f in bm.faces if not f.tag]
    bmesh.ops.delete(bm,geom=kill,context='FACES'); bmesh.ops.delete(toe,geom=tk,context='FACES')
    G.add(bm,'sock'); G.add(toe,'sockaccent')
def bedding(G,simdir,morning=False):
    G.add(pillow(-66,6,TZ+6,72,48,17,math.pi/2-.06,1.7,(.1,-.05,3.2,.35) if not morning else (.0,-.05,5.2,.22)),'pillow')
    f=simdir+('dm.bin' if morning else 'dn.bin')
    if os.path.exists(f): G.add(thicken(from_grid(f),4.4,3 if morning else 1),'duvet')
    if not morning: sock(G)
