"""shot 5, the closed shutter with boards on chains. Very long lens again: what hangs further down is lit the same, so one board serves for all."""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); exec(compile(open(os.path.join(HERE,'set2.py')).read(),'set2.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/bd')
S=int(F('s',48)); what=str(A.get('what','real')).split(','); PPM=F('ppm',300.)
sc=reset(GPU,S); sc.cycles.max_bounces=7; sc.cycles.adaptive_threshold=.006; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.0004,.0004,.0005,1)
TL=math.radians(F('tilt',9.)); BW,BH=.57,.62; ZB=-1.36; X0,X1,Z0,Z1=-1.42,1.42,ZB-.02,.50; YB=-.19
# ---------------------------------------------------------------- shutter: painted slats, the name across them
sh=M('slat'); g=sh.n('ShaderNodeTexCoord').outputs['Object']; q=sh.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; n=sh.noise(g,4,6,.66); n2=sh.noise(g,70,4,.62); sx=sh.n('ShaderNodeCombineXYZ',i={0:sh.math('MULTIPLY',q[0],2.2),2:sh.math('MULTIPLY',q[2],90.)}).outputs[0]; scr=sh.noise(sx,1.,5,.7); run=sh.noise(sh.n('ShaderNodeCombineXYZ',i={0:sh.math('MULTIPLY',q[0],38.),2:sh.math('MULTIPLY',q[2],1.3)}).outputs[0],1.,4,.62)
WZ=-.985; wu=sh.n('ShaderNodeCombineXYZ',i={0:sh.math('ADD',sh.math('DIVIDE',q[0],2.30),.5),1:sh.math('ADD',sh.math('DIVIDE',sh.math('SUBTRACT',q[2],WZ),.150),.5)}).outputs[0]; wd=sh.tex(img('word.png',True),wu,'CLIP').outputs[0]
worn=sh.ss(sh.math('ADD',sh.math('MULTIPLY',n,.55),sh.math('ADD',sh.math('MULTIPLY',scr,.45),sh.math('MULTIPLY',n2,.2))),.66,.80); wp=sh.math('MULTIPLY',wd,sh.math('SUBTRACT',1.,worn))
c=sh.mix(n,(.030,.030,.032),(.062,.061,.060)); c=sh.mix(sh.math('MULTIPLY',sh.ss(run,.52,.74),.5),c,(.018,.016,.014)); c=sh.mix(sh.math('MULTIPLY',sh.ss(scr,.66,.76),.55),c,(.16,.16,.165)); c=sh.mix(sh.math('MULTIPLY',wp,.95),c,(.70,.69,.66))
sh.set(Base_Color=c,Metallic=.0,Roughness=sh.math('ADD',.30,sh.math('ADD',sh.math('MULTIPLY',n,.25),sh.math('MULTIPLY',sh.ss(scr,.6,.8),.15))),Specular_IOR_Level=.6,Normal=sh.n('ShaderNodeBump',i={'Strength':.35,'Distance':.0012,'Height':sh.math('ADD',n2,sh.math('MULTIPLY',n,1.6))}).outputs[0],Coat_Weight=.15,Coat_Roughness=.2)
shut=corr('shutter',ZB+.115,Z1+.35,X0-.8,X1+.8,0.,sh)
al=metal('alub',(.42,.42,.43),.34,(.8,.8,.8)); rb=M('rub'); rb.set(Base_Color=(.010,.010,.010),Roughness=.55); blk=metal('blk',(.030,.030,.032),.42,(.30,.30,.31)); stl=metal('steel',(.50,.49,.47),.28)
def rbox(name,lo,hi,mat,bv=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(a+b)/2 for a,b in zip(lo,hi)]); o=bpy.context.object; o.name=name; o.scale=[b-a for a,b in zip(lo,hi)]; bpy.ops.object.transform_apply(location=False,scale=True); m=o.modifiers.new('b','BEVEL'); m.width=bv; m.segments=4; o.data.materials.append(mat.m); return o
rbox('bar',(X0-.8,-.045,ZB+.030),(X1+.8,.02,ZB+.118),al,.008); rbox('seal',(X0-.8,-.030,ZB-.004),(X1+.8,.01,ZB+.034),rb,.012)
for i in range(9): cyl(f'bolt{i}',.007,0,.006,0,0,stl,24); b=bpy.data.objects[f'bolt{i}']; b.rotation_euler=(0,0,-math.pi/2); b.location=(X0+.05+i*.36,-.045,ZB+.074)
WALL=[o for o in bpy.data.objects if o.type=='MESH']
# ---------------------------------------------------------------- beam: a light truss
for y,z,r in((YB+.06,0.,.0215),(YB-.09,0.,.0215),(YB-.015,.125,.0185)): cyl('tr',r,X0-1.,X1+1.,y,z,blk,40)
nb=int((X1-X0+1.6)/.17)
for i in range(nb):
    x=X0-.8+i*.17
    for p,q_ in(((YB+.06,0.),(YB-.015,.125)),((YB-.09,0.),(YB-.015,.125)),((YB+.06,0.),(YB-.09,0.))): a,b=(x,*p),(x+.17,*q_); a,b=(a,b) if i%2 else ((x+.17,*p),(x,*q_)); hose([a,tuple((np.array(a)*.6+np.array(b)*.4)),tuple((np.array(a)*.4+np.array(b)*.6)),b],.0075,blk)
BEAM=[o for o in bpy.data.objects if o not in WALL and o.type in('MESH','CURVE')]
# ---------------------------------------------------------------- one board: folded steel, black paint with wear at the edge, two shackles, two chains
bp=M('board'); g=bp.n('ShaderNodeTexCoord').outputs['Object']; q=bp.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; n=bp.noise(g,9,6,.68); n2=bp.noise(g,60,5,.7); ex=bp.math('SUBTRACT',BW/2,bp.math('ABSOLUTE',q[0])); ez=bp.math('SUBTRACT',BH/2,bp.math('ABSOLUTE',q[2])); e=bp.math('MINIMUM',ex,ez); chip=bp.math('MULTIPLY',bp.math('SUBTRACT',1.,bp.ss(e,.0,.012)),bp.ss(bp.math('ADD',bp.math('MULTIPLY',n,.6),bp.math('MULTIPLY',n2,.55)),.56,.64)); S1=bp.tex(img('met_s.png',True),bp.n('ShaderNodeVectorMath',operation='SCALE',i={0:bp.n('ShaderNodeCombineXYZ',i={0:q[0],1:q[2]}).outputs[0],'Scale':2.6}).outputs[0]).outputs[0]
cc_=bp.mix(bp.math('MULTIPLY',bp.ss(n,.5,.75),.4),(.0075,.0075,.0080),(.017,.0165,.016)); cc_=bp.mix(chip,cc_,(.34,.33,.32)); bp.set(Base_Color=cc_,Metallic=chip,Roughness=bp.math('ADD',.26,bp.math('ADD',bp.math('MULTIPLY',S1,.22),bp.math('MULTIPLY',n,.12))),Coat_Weight=.3,Coat_Roughness=.12,Normal=bp.n('ShaderNodeBump',i={'Strength':.18,'Distance':.0006,'Height':n2}).outputs[0])
def plate(name,w,h,r,t,mat):
    a=np.linspace(0,np.pi/2,14); P_=[]
    for sx_,sz,a0 in((1,1,0),(-1,1,np.pi/2),(-1,-1,np.pi),(1,-1,1.5*np.pi)): P_+= [((w/2-r)*sx_+r*math.cos(a0+k),(h/2-r)*sz+r*math.sin(a0+k)) for k in a]
    P_=np.array(P_); m_=len(P_); inset=lambda d:P_*np.array([(w-2*d)/w,(h-2*d)/h]); rings=[(inset(0),t/2),(inset(0),-t/2+.003),(inset(.0012),-t/2+.0008),(inset(.0034),-t/2)]; V=np.concatenate([np.stack([R[:,0],np.full(m_,y),R[:,1]],1) for R,y in rings]); i=np.arange(m_); f=np.concatenate([np.stack([k*m_+i,k*m_+(i+1)%m_,(k+1)*m_+(i+1)%m_,(k+1)*m_+i],1) for k in range(len(rings)-1)]); me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],f.tolist()+[list(range(3*m_,4*m_))]); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); me.materials.append(mat.m); [setattr(p,'use_smooth',False) for p in me.polygons]; return o
bpts=[plate('plate',BW,BH,.022,.016,bp)]
def link(r=.0029,L=.0135,w=.0060,n=20,k=10):
    pts=[]
    for a in np.linspace(-np.pi/2,np.pi/2,n): pts.append((w*math.cos(a),0,L-w+w*math.sin(a)) if False else (w*math.sin(a),0,(L-w)+w*math.cos(a)))
    for a in np.linspace(np.pi/2,3*np.pi/2,n): pts.append((w*math.sin(a),0,-(L-w)+w*math.cos(a)))
    P_=np.array(pts); m_=len(P_); T_=np.roll(P_,-1,0)-np.roll(P_,1,0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); B=np.array([0,1.,0]); N_=np.cross(T_,B); b=np.linspace(0,2*np.pi,k,endpoint=False); V=np.concatenate([P_+r*(N_*math.cos(q)+B*math.sin(q)) for q in b]); i,j=np.meshgrid(np.arange(k),np.arange(m_),indexing='ij'); f=np.stack([i*m_+j,i*m_+(j+1)%m_,((i+1)%k)*m_+(j+1)%m_,((i+1)%k)*m_+j],-1).reshape(-1,4); return V,f
V,f=link(); LP=.0212; CL=.36; nl=int(CL/LP)
for sx_ in(-1,1):
    VV=[];FF=[]
    for i in range(nl):
        q_=V.copy()
        if i%2: q_=np.stack([-q_[:,1],q_[:,0],q_[:,2]],1)
        VV.append(q_+np.array([sx_*.215,0,BH/2+.030+i*LP])); FF.append(f+i*len(V))
    bpts.append(mesh('chain',np.concatenate(VV),np.concatenate(FF),None,stl))
    sv,sf=link(.0042,.022,.0125,24,12); bpts.append(mesh('shackle',sv+np.array([sx_*.215,0,BH/2+.004]),sf,None,stl)); cyl('eye',.0125,-.0095,.0095,0,0,stl,40); o=bpy.data.objects[[q.name for q in bpy.data.objects if q.name.startswith('eye')][-1]]; o.rotation_euler=(0,0,math.pi/2); o.location=(sx_*.215,0,BH/2-.020); bpts.append(o)
eb=bpy.data.objects.new('bd',None); sc.collection.objects.link(eb); [setattr(o,'parent',eb) for o in bpts]; eb.location=(0,YB,-.20-BH/2)
# ---------------------------------------------------------------- light
def sun(n,d,e,col,ang): l=bpy.data.lights.new(n,'SUN'); l.energy=e; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new(n,l); sc.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler(); return o
grp(sun('W',(-.62,-.50,.52),3.0,(1.,.95,.88),3.5),'W'); grp(sun('R',(.95,-.30,.10),3.2,RED,5.),'R')
grp(area('T',(0,YB+.085,-.040),(3.2,.035),15,(.93,.965,1.),(0,-.015,-1.5),130.),'T'); grp(area('K',(-1.2,-4.5,2.6),(3.,1.2),60,(.90,.94,1.),(0,0,-.4)),'K'); sc.world.lightgroup=''
c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.clip_end=40
CT=math.cos(TL)
def aim(cx,cz,w,W,H): c.ortho_scale=w; d=Vector((0,CT,math.sin(TL))); cam.location=Vector((cx,0,cz))-d*9.; cam.rotation_euler=(math.pi/2+TL,0,0); sc.render.resolution_x=W; sc.render.resolution_y=H
allm=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
def show(vis,hide=()):
    for o in allm: o.visible_camera=(vis is None or o in vis); o.hide_render=o in hide
W,H=int((X1-X0)*PPM),int((Z1-Z0)*CT*PPM); sc.render.use_persistent_data=True; J=dict(tilt=F('tilt',9.),wall=[X0,X1,Z0,Z1],zb=ZB,board=[BW,BH],chain=CL,yb=YB,word=[WZ,.15]); aim(0,(Z0+Z1)/2,X1-X0,W,H)
if 'real' in what:
    ex_=[]
    for x,L in((-.99,.18),(-.33,.09),(.33,.25),(.99,.13)):
        for o in bpts: q_=o.copy(); sc.collection.objects.link(q_); q_.parent=None; q_.matrix_world=Matrix.Translation((x,YB,-L-BH/2))@o.matrix_basis; ex_.append(q_)
    show(None,bpts); [setattr(o,'hide_render',True) for o in bpts]; passes(O+'_real.exr',W,H,S); [bpy.data.objects.remove(o) for o in ex_]
if 'wall' in what: show(WALL,bpts); passes(O+'_wall.exr',W,H,S)
if 'beam' in what:
    zc=.05; h_=.30; aim(0,zc,X1-X0,W,int(h_*PPM)); show(BEAM,bpts); sc.render.film_transparent=True; passes(O+'_beam.exr',W,int(h_*PPM),S); sc.render.film_transparent=False; J['beam']=[zc-h_/2/CT,zc+h_/2/CT]
if 'board' in what:
    bw,z0,z1=.66,-BH/2-.05,BH/2+.38; cz=(z0+z1)/2; P2=PPM*F('bk',1.25); w,h_=int(bw*P2),int((z1-z0)*CT*P2); zq=-.18-BH/2; eb.location=(0,YB,zq); aim(0,cz+zq,bw,w,h_); J['bd']=dict(w=bw,z=[z0,z1]); PV=campv(cam,w,h_); v=PV@Vector((0,YB-.008,zq,1)); J['bd']['c']=[v.x*.5+.5,.5-v.y*.5]; J['bd']['px']=[w,h_]
    sc.render.film_transparent=True; show(bpts,BEAM); passes(O+'_bd.exr',w,h_,S); t=Sw(bp.m); t.white(); passes(O+'_bw.exr',w,h_,S); t.black(); sc.render.film_transparent=False; t.real()
    # its shadow on a plain wall
    pl=M('plain'); pl.set(Base_Color=(1.,1.,1.),Roughness=1.,Specular_IOR_Level=0.); bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0,0),rotation=(math.pi/2,0,0)); pp=bpy.context.object; pp.data.materials.append(pl.m); allm.append(pp); sw_=1.5; P3=PPM*.4; aim(0,cz+zq,sw_,int(sw_*P3),int(sw_*P3)); J['sh']=dict(w=sw_,cz=cz); show([pp],WALL+BEAM); passes(O+'_bsh.exr',int(sw_*P3),int(sw_*P3),S); show([pp],WALL+BEAM+bpts); passes(O+'_bno.exr',int(sw_*P3),int(sw_*P3),S)
json.dump(J,open(O+'_j.json','w'))
