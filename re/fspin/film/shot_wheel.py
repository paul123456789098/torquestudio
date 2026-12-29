"""shot 3, the pit stop: a wheel on the car, seen from outside; then without it, the brake alone. Layers for the page."""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); exec(compile(open(os.path.join(HERE,'set2.py')).read(),'set2.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/wh')
W,H,S=int(F('w',640)),int(F('h',350)),int(F('s',48)); what=str(A.get('what','base')).split(',')
sc=reset(GPU,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=128; sc.cycles.max_bounces=7; sc.cycles.adaptive_threshold=.006; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.0006,.0006,.0007,1)
P=parts(); al=metal('rim',(.16,.16,.17),.30,(.70,.70,.72)); red=metal('anod',(.62,.010,.012),.25,(.95,.30,.26),coat=.35); st=metal('steel',(.56,.54,.51),.25); ti=metal('ti',(.34,.31,.28),.32); blk=metal('blk',(.030,.030,.032),.46,(.22,.22,.23)); cc=carbon()
WX,WY,WZ=F('wx',.268),F('wy',3.84),F('wz',.392); YAW=math.radians(-90+F('yaw',17)); Mw=Matrix.Translation((WX,WY,WZ))@Matrix.Rotation(YAW,4,'Z'); T=np.load(os.path.join(HERE,'tyre.npz'))
emp=bpy.data.objects.new('wheel',None); sc.collection.objects.link(emp); emp.matrix_world=Mw
def on(o,rot=0.): o.parent=emp; o.location=(0,0,0) if not o.name.startswith('tub') else o.location; o.rotation_euler=(rot,0,0); return o
D={}
for n,mt in(('rim',al),('nut',red),('axle',st),('disc',cc),('bell',ti),('bobbins',st),('caliper',red)): a=P[n]; D[n]=on(mesh(n,a[1],a[3],a[2],mt,(0,0,0),0.,a[4]))
nr=M('neutral'); nr.set(Base_Color=(.018,.0175,.017),Roughness=.5); sw=Sw(nr.m); D['tyre']=on(mesh('tyre',T['ov']*.001,T['of'],T['on'],nr)); D['inner']=on(mesh('inner',T['iv']*.001,T['if_'],T['in_'],plainrub()))
WHEEL=[D[k] for k in('rim','nut','tyre','inner')]; SPIN=[D[k] for k in('rim','nut','axle','disc','bell','bobbins')]
# ---------------------------------------------------------------- what holds it: upright, arms, and the car behind, only as much as the light finds
gb=M('paint'); g=gb.n('ShaderNodeTexCoord').outputs['Object']; s_=gb.n('ShaderNodeSeparateXYZ',i={0:g}); fl=gb.noise(g,900,2,.5); z_=gb.math('ADD',s_.outputs[2],gb.math('MULTIPLY',s_.outputs[0],-.055)); stripe=gb.math('MULTIPLY',gb.math('GREATER_THAN',z_,.232),gb.math('LESS_THAN',z_,.262)); gb.set(Base_Color=gb.mix(stripe,(.006,.006,.007),(.70,.010,.010)),Roughness=.22,Coat_Weight=1.,Coat_Roughness=.03,Metallic=0.)
cf=M('arm'); cf.set(Base_Color=(.012,.012,.013),Roughness=.30,Coat_Weight=.6,Coat_Roughness=.08)
def loft(sec,mat,n=72):
    """sections along x: (x, y0, half width, z low, z high, squareness)"""
    X=np.array([q[0] for q in sec]); xs=np.linspace(X[0],X[-1],140); Q=np.array([[np.interp(x,X,[q[k] for q in sec]) for k in range(1,6)] for x in xs]); k_=np.ones(9)/9
    for k in range(5): Q[:,k]=np.convolve(np.pad(Q[:,k],4,'edge'),k_,'valid')
    a=np.linspace(0,2*np.pi,n,endpoint=False); V=[]
    for x,(yc,hw,z0,z1,e) in zip(xs,Q): c,s=np.cos(a),np.sin(a); V.append(np.stack([np.full(n,x),yc+hw*np.sign(c)*np.abs(c)**e,(z0+z1)/2+(z1-z0)/2*np.sign(s)*np.abs(s)**e],1))
    V=np.concatenate(V); i,j=np.meshgrid(np.arange(len(xs)-1),np.arange(n),indexing='ij'); f=np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1).reshape(-1,4); return mesh('body',V,f,None,mat)
CARY=WY+F('cy',1.02)
if F('car',1):
    loft([(-2.25,CARY,.035,.185,.225,.8),(-2.10,CARY,.085,.150,.262,.72),(-1.4,CARY,.125,.150,.330,.62),(-.5,CARY,.185,.145,.440,.55),(.4,CARY,.270,.120,.560,.50),(1.2,CARY,.330,.095,.640,.48),(2.2,CARY,.36,.085,.66,.46),(3.6,CARY,.40,.08,.70,.46)],gb)
    up=Mw@Vector((-.075,0,.115)); lo=Mw@Vector((-.075,0,-.120)); st_=Mw@Vector((-.06,-.11,-.02))
    for p,q,r in((up,(-.35,CARY-.17,.395),.0115),(up,(.62,CARY-.24,.43),.0115),(lo,(-.45,CARY-.17,.205),.0125),(lo,(.70,CARY-.27,.215),.0125),(st_,(-.22,CARY-.18,.33),.009),(lo,(.10,CARY-.22,.47),.0135)): hose([tuple(p),tuple(Vector(p).lerp(Vector(q),.4)),tuple(Vector(p).lerp(Vector(q),.7)),q],r,cf)
    ub=bpy.ops.mesh.primitive_cube_add(size=1); u=bpy.context.object; u.name='upright'; u.scale=(.07,.13,.27); u.matrix_world=Mw@Matrix.Translation((-.085,0,0))@Matrix.Diagonal((.06,.12,.26,1)); u.data.materials.append(blk.m if isinstance(blk,NT) else blk); bv=u.modifiers.new('b','BEVEL'); bv.width=.12; bv.segments=5
# ---------------------------------------------------------------- lane
lane(); flr,gm=lanefloor(F('lvl',.55),F('gx',5.2),F('gy',1.3)); farlamps()
c0=Mw.translation; n_=Vector((math.cos(YAW),math.sin(YAW),0)); r_=Vector((-n_.y,n_.x,0))        # out of the wheel, and to the right of it as we look
at=lambda o_,s,z: tuple(c0+n_*o_+r_*s+Vector((0,0,z)))
W_=(.93,.965,1.)
grp(area('W1',at(1.25,-1.05,1.15),(1.7,.20),30,W_,c0,110.),'W'); grp(area('W2',at(.55,-1.55,.15),(.14,1.3),14,W_,c0,110.),'W'); grp(area('W3',at(-.25,-.1,1.35),(1.9,.16),22,W_,c0,120.),'W')
grp(area('R1',at(.60,1.30,.30),(.16,1.3),34,RED,c0,110.),'R'); grp(area('R2',at(-.75,.9,.95),(1.2,.16),40,RED,c0,120.),'R'); grp(area('R3',at(-1.1,-1.3,.25),(.16,1.0),22,RED,(WX-.3,CARY,.35),110.),'R')
CR=bpy.data.collections.new('nocar')
for o in bpy.data.objects:
    if o.name!='body' and o.type in('MESH','CURVE'): CR.objects.link(o)
for n in('W1','W2'): bpy.data.objects[n].light_linking.receiver_collection=CR
# lamps for the three numbers of the last screen: through the 365 holes, on the 24 bobbins, on the 7 arms
BL=bpy.data.collections.new('brk'); [BL.objects.link(D[k]) for k in('disc','bell','bobbins','caliper')]
t1=spot('T1',tuple(c0-n_*2.3),tuple(c0),F('t1',900.),(1.,.86,.66),9.6,.08,.004); t1.light_linking.blocker_collection=BL; t1.light_linking.receiver_collection=BL; grp(t1,'T1')
bpy.ops.mesh.primitive_torus_add(major_radius=.105,minor_radius=.0035,major_segments=96,minor_segments=10); t2=bpy.context.object; t2.name='far_t2'; t2.matrix_world=Mw@Matrix.Translation((.115,0,0))@Matrix.Rotation(math.pi/2,4,'Y'); t2.data.materials.append(emis('t2e',(1.,.95,.86),70.).m); t2.visible_shadow=False; grp(t2,'T2')
t3=spot('T3',tuple(c0+n_*.62+r_*.18+Vector((0,0,.26))),tuple(c0+n_*.02),F('t3',42.),(1.,.94,.84),17.5,.25,.02); grp(t3,'T3')
# the disc as a lamp: hottest in the middle of the track
ht=M('heat'); ht.N.remove(ht.b); em=ht.n('ShaderNodeEmission',i={'Color':(1.,.20,.035,1),'Strength':0.}); g=ht.n('ShaderNodeTexCoord').outputs['Object']; q=ht.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; rr=ht.math('SQRT',ht.math('ADD',ht.math('MULTIPLY',q[1],q[1]),ht.math('MULTIPLY',q[2],q[2]))); prof=ht.math('MULTIPLY',ht.ss(rr,.100,.118),ht.math('SUBTRACT',1.,ht.ss(rr,.150,.1662))); ed=ht.math('GREATER_THAN',rr,.1655); ht.L.new(ht.math('MULTIPLY',ht.math('ADD',ht.math('ADD',prof,.12),ht.math('MULTIPLY',ed,.5)),4.),em.inputs['Strength'])
inn=M('core'); inn.N.remove(inn.b); e2=inn.n('ShaderNodeEmission',i={'Color':(1.,.20,.035,1),'Strength':14.}); inn.L.new(e2.outputs[0],inn.N['Material Output'].inputs[0])
# faces of the disc glow through an added layer: the surface itself stays carbon
o_=cc.N['Material Output'].inputs[0].links[0].from_socket; ad=cc.n('ShaderNodeAddShader',i={0:o_}); q=cc.n('ShaderNodeSeparateXYZ',i={0:cc.n('ShaderNodeTexCoord').outputs['Object']}).outputs; rr=cc.math('SQRT',cc.math('ADD',cc.math('MULTIPLY',q[1],q[1]),cc.math('MULTIPLY',q[2],q[2]))); nz=cc.noise(cc.n('ShaderNodeTexCoord').outputs['Object'],22,4,.6)
face=cc.math('GREATER_THAN',cc.math('ABSOLUTE',cc.math('SUBTRACT',q[0],.022)),.0148); prof=cc.math('MULTIPLY',cc.ss(rr,.097,.122),cc.math('SUBTRACT',1.,cc.math('MULTIPLY',cc.ss(rr,.146,.1665),.55))); hs=cc.math('MULTIPLY',cc.mixf(face,2.2,cc.math('MULTIPLY',prof,cc.math('ADD',.62,cc.math('MULTIPLY',nz,.76)))),2.4); ee=cc.n('ShaderNodeEmission',i={'Color':(1.,.17,.022,1),'Strength':hs}); cc.L.new(ee.outputs[0],ad.inputs[1]); cc.L.new(ad.outputs[0],cc.N['Material Output'].inputs[0]); grp(D['disc'],'H')
air=[vol('haze',F('haze',.016),.60,(-12,-3,-.02),(12,DY0-.02,5)),vol('fog',F('fog',.16),.60,(-7,WY+.5,-.01),(7,22,1.6),dict(f=.8,a=.42,b=.76,z0=.02,z1=.9,top=.04))]; sc.world.lightgroup=''
OV=[int(q) for q in str(A.get('ov','0,0')).split(',')]; cam=place_cam(F('ch',.22),F('lens',85.),F('hor',598.),OV,fst=F('fst',2.4),fd=WY-.13)
PV=campv(cam,W,H); PVw=PV@Mw; DW,DH=1512,827
json.dump(dict(pv=[list(r) for r in PV],pvw=[list(r) for r in PVw],design=[DW,DH,-OV[0],-OV[1],DW+OV[0],DH+OV[1]],zf=WY-.13,K=(cam.data.lens/1000)**2/F('fst',2.4)/.036*DW,far=[[x,y,z,*c_,k*max(1.,(y/9.)**1.2)] for x,y,z,c_,k in LAMPS]),open(O+'_cam.json','w'))
allm=[o for o in bpy.data.objects if o.type in('MESH','CURVE') and o not in air]
def show(vis=None,vols=False,hide=()):
    for o in allm: o.visible_camera=(vis is None or o in vis) and not o.name.startswith('far'); o.hide_render=o in hide
    for o in air: o.hide_render=not vols
sc.render.use_persistent_data=True; C={k:boxof(PV,W,H,v) for k,v in dict(tyre=[D['tyre']],rim=[D['rim'],D['nut']],disc=[D['disc'],D['bell'],D['bobbins']]).items()}
zc=[F('z0x',.0),0,0,0]; json.dump({k:[q/s for q,s in zip(v,(W,H,W,H))] for k,v in C.items()},open(O+'_crops.json','w')); print(C)
RS=Sw(bpy.data.materials['rim']); NS=Sw(bpy.data.materials['anod']); [q.real() for q in(RS,NS)]
def turn(a,L=SPIN):
    for o in L: o.rotation_euler=(a,0,0)
if 'real' in what: show(); sw.real(); passes(O+'_real.exr',W,H,S); sw.black()
if 'base' in what: show(); sw.black(); passes(O+'_base.exr',W,H,S)
if 'white' in what: show(); sw.white(); passes(O+'_white.exr',W,H,S,C['tyre'])
if 'g1' in what: show(); sw.gloss(.50); passes(O+'_g1.exr',W,H,S,C['tyre'])
if 'g2' in what: show(); sw.gloss(.20); passes(O+'_g2.exr',W,H,S,C['tyre'])
if 'rim' in what:
    show(); sw.black(); N=int(F('rn',18))
    for k in range(N): turn(2*math.pi*k/N/5); passes(O+f'_rim{k:02d}.exr',W,H,max(32,int(S*.4)),C['rim'])
    turn(0)
if 'hole' in what: show(); maskpass(O+'_hole.exr',W,H,[D['rim'],D['nut']],C['rim'])
# without the wheel: the lens goes in, so a small window of the same camera at more pixels
BZ=[566,183,1454,685]; bc=[int(BZ[0]*W/DW),int(BZ[1]*H/DH),int(BZ[2]*W/DW),int(BZ[3]*H/DH)]
if any(k.startswith('b') and k!='base' for k in what):
    # the pegs that carry the wheel repeat five times a turn, the arms seven: without the wheel they are left out
    a=P['axle']; v=np.asarray(a[1]); pin=(np.hypot(v[:,1],v[:,2])>.066)&(v[:,0]>.05); f=np.asarray(a[3]).reshape(-1,3); keep=np.where(~pin)[0]; mp=np.full(len(v),-1); mp[keep]=np.arange(len(keep)); f=mp[f]; f=f[(f>=0).all(1)]; D['axle'].hide_render=True; old=D['axle']; D['axle']=on(mesh('axle2',v[keep],f,np.asarray(a[2])[keep] if a[2] is not None else None,st,(0,0,0),0.,np.asarray(a[4])[keep] if a[4] is not None else None)); allm=[q for q in allm if q is not old]+[D['axle']]; bpy.context.view_layer.update()
    cam.data.dof.focus_distance=WY-.02; cam.data.dof.aperture_fstop=F('bfst',3.2); GO=tuple(WHEEL); show(hide=GO); dc=boxof(PV,W,H,[D[q] for q in('disc','bell','bobbins','axle')],16); json.dump(dict(win=BZ,disc=[q/s for q,s in zip(dc,(W,H,W,H))]),open(O+'_bcam.json','w'))
    if 'bbase' in what: passes(O+'_bbase.exr',W,H,S,bc)
    if 'bwide' in what: passes(O+'_bwide.exr',int(W*.46),int(H*.46),S)      # the whole frame without the wheel
    if 'bfr' in what:
        N=int(F('bn',12))
        for k in range(N): turn(2*math.pi*k/N/7,[D[q] for q in('disc','bell','bobbins','axle')]); passes(O+f'_bfr{k:02d}.exr',W,H,max(32,int(S*.4)),dc)
        turn(0)
    if 'bmask' in what: maskpass(O+'_bmask.exr',W,H,[D[q] for q in('disc','bell','bobbins','axle')],dc)
    if 'bair' in what:
        show(vols=True,hide=GO); blackall(); passes(O+'_bair.exr',W//2,H//2,S,[q//2 for q in bc])
        if 'bwide' in what: passes(O+'_bairw.exr',int(W*.23),int(H*.23),S)
if 'air' in what:
    show(vols=True); BA=blackall(); passes(O+'_air.exr',W//2,H//2,S)
