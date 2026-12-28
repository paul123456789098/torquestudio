import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
RES=int(os.environ.get('SP_RES','2048')); SPP=int(os.environ.get('SP_S','20'))
reset(); newmats(); gpu(SPP,False)
teak=M('teak'); alu=M('alu'); chrome=M('chrome'); black=M('black'); ply=M('ply'); cap=M('lens'); globe=M('globe'); reel=M('reel'); vfd=M('vfd'); rim=M('rim'); con=M('console')
W,H,R,T,Y0,Y1=78.,58.,5.2,2.0,-1.0,-21.0
P={k:[] for k in ('case','front','b0','b1','b2','b3','b4','g0','g1','g2','g3','g4','reel0','reel1','reel2','vfd','tray')}
# --- teak case: one bent board, grain runs round the loop
def rprof(n0,n1,y0,y1,rf,rb,s=5):
    """rounded section; y1 is the front. returns closed list of (n,y)"""
    o=[]
    for (cn,cy,r,a0) in ((n0+rf[0],y1+rf[0],rf[0],180),(n1-rf[1],y1+rf[1],rf[1],270),(n1-rb,y0-rb,rb,0),(n0+rb,y0-rb,rb,90)):
        for i in range(s+1): a=math.radians(a0+90*i/s); o.append((cn+math.cos(a)*r,cy+math.sin(a)*r))
    return o
P['case'].append(sweep('case',rrpath(W,H,R,20),rprof(0,T,Y0,Y1,(.62,.34),.14),teak,50))
P['case'].append(slab('back',rr(W-2*T+.1,H-2*T+.1,R-T,12),.7,.05,y=-1.4,mat=ply))
# --- window frame round the printed glass
zt,zb=27.0,-12.95; gz=(zt+zb)/2
P['front'].append(sweep('bezel',rrpath(73.94,zt-zb-.04,(3.12,3.12,.5,.5),12),[(0,-18.4),(0,-19.98),(.05,-20.07),(.12,-20.12),(.60,-20.12),(.66,-20.09),(.98,-19.55),(1.0,-19.45),(1.0,-18.4)],alu,30)); 
for o in P['front']: o.location.z=gz
def screw(x,z,y,r=.31,ang=0,mat=chrome):
    s=lathe('scr',[(0,.10),(r*.55,.105),(r*.86,.07),(r,.0),(r,-.12)],24,(0,0,0),'Y',mat,40); c=box('c',(r*1.5,.22,.075),(0,-.12,0)); boolean(s,c); s.rotation_euler=(0,math.radians(ang),0); s.location=(x,y,z); return s
rnd=random.Random(5)
for x,z in ((-33.9,zt-.36),(-11.5,zt-.36),(11.5,zt-.36),(33.9,zt-.36),(-36.6,18),(-36.6,3),(-36.6,-10.6),(36.6,18),(36.6,3),(36.6,-10.6)): P['front'].append(screw(x,z,-20.12,.29,rnd.uniform(0,180)))
# --- reel housing (what you see through the three windows)
rz=4.25; box_=[]
P['case'].append(box('hb',(36,.4,24),(0,-2.4,rz),mat=black))
for z in (rz-8.6,rz+8.6): P['case'].append(box('hz',(36,16.6,.4),(0,-10.7,z),mat=black))
for x in (-17.4,17.4): P['case'].append(box('hx',(.4,16.6,17.2),(x,-10.7,rz),mat=black))
def reelseg(name,cx,wid=9.2,r=10.95,a0=-78,a1=78,n=72):
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); v=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); y=-7.55-math.cos(a)*r; z=rz+math.sin(a)*r; v.append((bm.verts.new((cx-wid/2,y,z)),bm.verts.new((cx+wid/2,y,z)),a*r))
    for a,b in zip(v,v[1:]):
        f=bm.faces.new((a[0],a[1],b[1],b[0])); 
        for l,q in zip(f.loops,((-wid/2,a[2]),(wid/2,a[2]),(wid/2,b[2]),(-wid/2,b[2]))): l[uvl].uv=q
    me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); me.materials.append(reel); o['uvok']=1; return smooth(o,60)
for i in range(3):
    cx=(i-1)*10.4; P[f'reel{i}'].append(reelseg('r',cx))
    for s in (-1,1): q=lathe('rm',[(10.0,-.1),(11.12,-.1),(11.18,-.04),(11.18,.12),(11.12,.18),(10.0,.18)],128,(0,0,0),'X',rim,40,close=True); q.location=(cx+s*4.72,-7.55,rz); P[f'case'].append(q)
# --- sloping console: brushed aluminium, rolled lip
A=(-19.95,-13.05); B=(-25.4,-24.9); L=math.hypot(B[0]-A[0],B[1]-A[1]); d=((B[0]-A[0])/L,(B[1]-A[1])/L); nn=(d[1],-d[0]); r=1.25; PHI=-math.asin(nn[1])
cen=(B[0]-nn[0]*r,B[1]-nn[1]*r); a0=math.atan2(nn[1],nn[0]); a0=a0 if a0>0 else a0+2*math.pi; a1=1.5*math.pi
prof=[(-19.3,-12.98),(-19.88,-12.98),A]+[(A[0]+d[0]*L*i/6,A[1]+d[1]*L*i/6) for i in range(1,6)]+[(cen[0]+math.cos(a0+(a1-a0)*i/14)*r,cen[1]+math.sin(a0+(a1-a0)*i/14)*r) for i in range(15)]+[(-20.4,cen[1]-r),(-19.3,-25.5)]
def extr(name,prof,x0,x1,mat,custom=True,e=.14):
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); S=[0]
    for a,b in zip(prof,prof[1:]+prof[:1]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    s0=S[2]; xs=[x0,x1]; rg=[[bm.verts.new((x,y,z)) for y,z in prof] for x in xs]; k=len(prof)
    for q in range(k):
        t=(q+1)%k; f=bm.faces.new((rg[0][q],rg[1][q],rg[1][t],rg[0][t]))
        for l,uvv in zip(f.loops,((x0,S[q]-s0),(x1,S[q]-s0),(x1,S[q+1]-s0),(x0,S[q+1]-s0))): l[uvl].uv=uvv
    for g in rg:
        f=bm.faces.new(g)
        for l in f.loops: l[uvl].uv=(l.vert.co.y,l.vert.co.z-200)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); me.materials.append(mat); o['uvok']=1; return smooth(o,28)
P['front'].append(extr('console',prof,-36.95,36.95,con))
def on(o,x,s,h=0.):
    """move an object built facing -y at the origin onto the slope"""
    sel(o); o.rotation_euler=(PHI,o.rotation_euler[1],o.rotation_euler[2]) if abs(o.rotation_euler[1])<1e-6 else o.rotation_euler
    if abs(o.rotation_euler[1])>1e-6: bpy.ops.object.transform_apply(rotation=True); o.rotation_euler=(PHI,0,0)
    o.location=(x,A[0]+d[0]*s+nn[0]*h,A[1]+d[1]*s+nn[1]*h); return o
# HOLD x3 + NUDGE: soft square caps in a chrome collar
def sq(i,x,s,w=5.6,h=4.5):
    c=sweep('col',rrpath(w+1.1,h+1.1,1.25,10),[(0,.2),(0,-.18),(.05,-.30),(.14,-.36),(.30,-.36),(.44,-.30),(.50,-.16),(.50,.2)],chrome,40); P['front'].append(on(c,x,s))
    well=slab('well',rr(w+.2,h+.2,.8,10),.3,0,y=.5,mat=black); P['front'].append(on(well,x,s))
    # cap: rounded block with a shallow dish on top
    pts=rrpath(w,h,.78,12); rings=[(0,.45),(0,-.62),(.05,-.80),(.16,-.95),(.34,-1.03),(.60,-1.05),(1.05,-1.01),(1.6,-.975)]
    bm=bmesh.new(); V=[[bm.verts.new((px-nx*n,y,pz-nz*n)) for px,pz,nx,nz in pts] for n,y in rings]
    for a,b in zip(V,V[1:]):
        for q in range(len(pts)): t=(q+1)%len(pts); bm.faces.new((a[q],a[t],b[t],b[q]))
    cv=bm.verts.new((0,-.955,0)); 
    for q in range(len(pts)): bm.faces.new((V[-1][q],V[-1][(q+1)%len(pts)],cv))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('cap'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('cap',me)); me.materials.append(cap); smooth(o,60); P[f'b{i}'].append(on(o,x,s))
SB=7.9
for i,x in enumerate((-10.4,0,10.4)): sq(i,x,SB)
sq(3,20.4,SB)
# START: a big round lens
xs=30.6; P['front'].append(on(lathe('sc',[(2.95,-.2),(2.95,.30),(3.02,.42),(3.16,.48),(3.45,.48),(3.66,.40),(3.80,.22),(3.86,0),(3.86,-.2)],96,(0,0,0),'Y',chrome,40),xs,SB)); P['front'].append(on(lathe('sw',[(0,-.45),(3.0,-.45)],64,(0,0,0),'Y',black),xs,SB))
P['b4'].append(on(lathe('st',[(2.84,-.4),(2.84,.62),(2.78,.86),(2.62,1.06),(2.36,1.20),(1.9,1.33),(1.3,1.42),(.7,1.47),(0,1.49)],96,(0,0,0),'Y',cap,60),xs,SB))
# display and coin entry on the left
xd=-23.2; P['front'].append(on(sweep('df',rrpath(16.2,6.0,.9,8),[(0,.1),(0,-.16),(.07,-.24),(.55,-.24),(.70,-.10),(.72,.35)],black,30),xd,SB)); v_=slab('vf',rr(14.9,4.7,.3,6),.10,0,y=-.03,mat=vfd); P['vfd'].append(on(v_,xd,SB))
pl=slab('cp',rr(4.4,8.6,.9,10),.42,.10,y=0,mat=chrome); boolean(pl,[box('c',(.42,3,3.3),(0,0,1.1),.12,2),cyl('c2',.95,3,(0,0,-2.6),(math.pi/2,0,0),v=48)]); P['front'].append(on(pl,-34.1,SB))
P['front'].append(on(slab('cpb',rr(3.6,7.8,.6,6),.05,0,y=.2,mat=black),-34.1,SB)); P['front'].append(on(lathe('ret',[(.82,-.2),(.82,.42),(.76,.52),(.6,.57),(0,.58)],40,(0,0,-2.6),'Y',chrome,40),-34.1,SB)); 
q=P['front'][-1]; q.location=(-34.1,A[0]+d[0]*(SB+2.6),A[1]+d[1]*(SB+2.6))
for x,s in ((-36.1,1.0),(36.1,1.0),(-36.1,12.3),(36.1,12.3),(-14.8,1.0),(15.4,1.0),(-14.8,12.3),(15.4,12.3)): o=screw(0,0,0,.27,rnd.uniform(0,180)); P['front'].append(on(o,x,s))
# --- payout cup under the lip
def bowl(x,rx=8.2,ry=6.3,rzz=5.4,z0=-28.0,yb=-20.2):
    bm=bmesh.new(); N1,N2=56,18; out=[]
    for (sg,off) in ((1,0),(-1,.16)):
        g=[]
        for j in range(N2+1):
            ph=math.pi/2*j/N2; row=[]
            for i in range(N1+1):
                th=math.pi*i/N1; k=math.cos(ph)**.72; row.append(bm.verts.new((x+math.cos(th)*(rx-off)*k,yb-math.sin(th)*(ry-off)*k,z0-math.sin(ph)*(rzz-off))))
            g.append(row)
        out.append(g)
        for a,b in zip(g,g[1:]):
            for q in range(N1):
                try: bm.faces.new((a[q],a[q+1],b[q+1],b[q]))
                except ValueError: pass
    for q in range(N1): bm.faces.new((out[0][0][q],out[0][0][q+1],out[1][0][q+1],out[1][0][q]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('bowl'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('bowl',me)); me.materials.append(chrome); return smooth(o,50)
P['tray'].append(bowl(22.5)); P['tray'].append(tube('rimt',[(22.5+math.cos(math.pi*i/48)*8.15,-20.2-math.sin(math.pi*i/48)*6.25,-28.0) for i in range(49)],.26,chrome,8)); P['tray'].append(box('tb',(17.4,.5,3.4),(22.5,-20.4,-29.1),.12,2,chrome))
# --- five lamps on the roof, sizes as in the logo
for i,(x,r_) in enumerate(((-19,2.95),(-9.6,3.35),(0,3.75),(9.6,3.35),(19,2.95))):
    P['case'].append(lathe('sk',[(0,0),(2.35,0),(2.42,.05),(2.42,.24),(2.32,.34),(1.55,.42),(1.32,.62),(1.28,1.1),(1.42,1.35),(1.95,1.62),(2.08,1.85),(2.08,2.45),(1.98,2.55),(1.8,2.5)],64,(0,0,0),'Z',chrome,35)); s=P['case'][-1]; s.rotation_euler=(math.radians(-90),0,0); s.location=(x,-11,29.0)
    g=sphere('gl',r_,(0,0,0),globe,64,40); g.location=(x,-11,29.0+1.9+r_*.94); P[f'g{i}'].append(g)
# lathe('Z') turns the profile axis: check the sockets point up
bpy.context.view_layer.update()
finish('machine',P,RES,SPP,30,extra=dict(slope=dict(A=A,d=d,n=nn,L=L,s=SB),btn=[-10.4,0,10.4,20.4,30.6],glass=dict(z=[zb,zt],y=-19.3),reel=dict(z=rz,r=10.95,x=[-10.4,0,10.4]),globes=[[x,29.0+1.9+r_*.94,11,r_] for x,r_ in ((-19,2.95),(-9.6,3.35),(0,3.75),(9.6,3.35),(19,2.95))],vfd=[xd,SB,14.9,4.7]),wall=(34,256))
if os.environ.get('SP_SHOT','1')=='1':
    # quick clay look to check the model
    w=bpy.context.scene.world; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.62,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    for n_,c_,m_,r_ in (('teak',(.33,.15,.06),0,.42),('alu',(.72,.72,.73),1,.32),('console',(.72,.72,.73),1,.32),('chrome',(.86,.86,.87),1,.07),('black',(.02,.02,.022),0,.4),('lens',(.9,.5,.1),0,.2),('globe',(.9,.85,.7),0,.15),('reel',(.9,.88,.8),0,.5),('vfd',(.01,.03,.03),0,.1),('rim',(.05,.05,.05),0,.4)):
        b=_m=sp._mats[n_].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c_,1); b.inputs['Metallic'].default_value=m_; b.inputs['Roughness'].default_value=r_
    slab('wall',[(-200,-200),(200,-200),(200,200),(-200,200)],2,0,y=2,mat=M('wl',(.75,.74,.7),0,.2)); area('k',(-160,-170,90),(0,-10,0),(90,120),260000,(1,.86,.7)); area('f',(150,-200,40),(0,-10,0),(160,160),90000,(.75,.85,1))
    gl=slab('gg',rr(72,38,2.6),.2,0,y=-19.3,mat=M('gl',(.04,.12,.5),0,.08)); gl.location.z=gz
    sc=bpy.context.scene; sc.cycles.samples=64; sc.cycles.use_denoising=True; cam((-62,-175,18),(0,-10,-1),62); render(OUT+'/m_view1.jpg',1400,1000,'JPEG'); cam((34,-90,-6),(14,-20,-18),60); render(OUT+'/m_view2.jpg',1200,900,'JPEG')
