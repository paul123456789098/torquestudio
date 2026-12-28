"""shot 2, after the race: brake, cup, reel and nut on the wet lane. The page pulls the focus from one to the next, so everything is filmed sharp and in layers."""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/still')
W,H,S=int(F('w',640)),int(F('h',350)),int(F('s',48)); what=str(A.get('what','all')).split(',')
sc=reset(GPU,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=128; sc.cycles.max_bounces=8; sc.cycles.adaptive_threshold=.006; sc.cycles.caustics_reflective=False; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.0006,.0006,.0007,1)
RED=(1.,.022,.010); WARM=(1.,.80,.55); COOL=(.80,.90,1.)
# ---------------------------------------------------------------- materials
def carbon():
    """carbon-ceramic: grey felt of short fibres under a ground face, tracks of the pads round it"""
    m=M('cc'); g=m.n('ShaderNodeTexCoord').outputs['Object']; s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,z=s.outputs; r=m.math('SQRT',m.math('ADD',m.math('MULTIPLY',y,y),m.math('MULTIPLY',z,z)))
    def fib(rot,sc,seed): v=m.n('ShaderNodeMapping',i={0:g,1:(seed,seed*1.7,0),2:(rot,0,0),3:(sc,sc*.09,sc)}).outputs[0]; return m.n('ShaderNodeTexVoronoi',i={'Vector':v,'Scale':1.}).outputs[1]
    f1=m.n('ShaderNodeSeparateColor',i={0:fib(.4,520,1.)}).outputs[0]; f2=m.n('ShaderNodeSeparateColor',i={0:fib(1.9,430,3.)}).outputs[0]; f=m.math('MULTIPLY',f1,f2)
    rr=m.n('ShaderNodeCombineXYZ',i={0:m.math('MULTIPLY',r,900.)}).outputs[0]; tr=m.noise(rr,1.,3,.7); tr2=m.noise(m.n('ShaderNodeCombineXYZ',i={0:m.math('MULTIPLY',r,120.)}).outputs[0],1.,2,.5); big=m.noise(g,14,4,.6)
    col=m.mix(m.ss(f,.05,.6),(.016,.016,.018),(.070,.069,.072)); col=m.mix(m.math('MULTIPLY',m.ss(tr2,.45,.7),.5),col,(.045,.043,.042)); col=m.mix(m.math('MULTIPLY',m.ss(big,.5,.75),.35),col,(.028,.022,.018))
    ro=m.math('ADD',.25,m.math('ADD',m.math('MULTIPLY',tr,.20),m.math('MULTIPLY',f,.16))); h=m.math('ADD',m.math('MULTIPLY',tr,.6),m.math('MULTIPLY',f,.5)); b=m.n('ShaderNodeBump',i={'Strength':.35,'Distance':.00006,'Height':h}).outputs[0]
    m.set(Base_Color=col,Roughness=ro,Normal=b,Specular_IOR_Level=.8,Metallic=.25); t=m.n('ShaderNodeTangent',direction_type='RADIAL',axis='X').outputs[0]; m.L.new(t,m.b.inputs['Tangent']); m.b.inputs['Anisotropic'].default_value=.72; return m
def gold():
    m=M('gold'); g=m.n('ShaderNodeTexCoord').outputs['Object']; uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':9.}).outputs[0]
    def bx(n): t=m.tex(img(n,True),uv); t.projection='BOX'; t.projection_blend=.3; return t.outputs[0]
    S1,C=bx('met_s.png'),bx('met_c.png'); s=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,z=s.outputs; a=m.math('ARCTAN2',x,m.math('MULTIPLY',y,-1.))
    # the name engraved round the bowl, matt inside the cut
    u=m.n('ShaderNodeCombineXYZ',i={0:m.math('ADD',m.math('DIVIDE',m.math('MULTIPLY',a,.082),.150),.5),1:m.math('ADD',m.math('DIVIDE',m.math('SUBTRACT',z,.262),.0098),.5)}).outputs[0]; w=m.math('MULTIPLY',m.tex(img('word.png',True),u,'CLIP').outputs[0],m.math('LESS_THAN',y,0.))
    fing=m.ss(m.noise(g,26,4,.62),.50,.66); r=m.math('ADD',.055,m.math('MULTIPLY',m.math('MAXIMUM',m.math('SUBTRACT',S1,.45),0.),.26)); r=m.math('ADD',r,m.math('MULTIPLY',fing,.10)); r=m.mixf(w,r,.42); c=m.mix(w,(1.,.70,.29),(.30,.17,.05))
    b=m.n('ShaderNodeBump',i={'Strength':1.,'Distance':.0006,'Height':m.math('MULTIPLY',w,-1.)}).outputs[0]; b=m.n('ShaderNodeBump',i={'Strength':.35,'Distance':.00002,'Height':m.math('MULTIPLY',C,-1.),'Normal':b}).outputs[0]
    m.set(Base_Color=c,Metallic=1.,Roughness=r,Normal=b); return m
def water():
    m=M('water'); m.set(Base_Color=(1.,1.,1.),Roughness=.0,IOR=1.33,Transmission_Weight=1.); return m
def world(o): bpy.context.view_layer.update(); me=o.data; n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); Mx=np.array(o.matrix_world); return v@Mx[:3,:3].T+Mx[:3,3]
def drops(objs,n,r0,r1,seed,mat,keep=None,name='drops'):
    """beads of rain that sit on a surface: flattened towards it, larger ones hang a little"""
    rg=np.random.default_rng(seed); P=[];N=[];Q=[]
    for o in objs:
        me=o.data; me.calc_loop_triangles(); k=len(me.loop_triangles); ix=np.empty(k*3,np.int32); me.loop_triangles.foreach_get('vertices',ix); v=world(o)[ix.reshape(-1,3)]; e=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); a=np.linalg.norm(e,axis=1)+1e-12; P.append(v); N.append(e/a[:,None]); Q.append(a)
    P=np.concatenate(P);N=np.concatenate(N);Q=np.concatenate(Q); w=Q*np.clip(N[:,2]*.75+.42,0.02,1); 
    if keep is not None: w=w*keep(P.mean(1),N)
    t=rg.choice(len(Q),n,p=w/w.sum()); u=rg.random((n,2)); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); c=P[t,0]+(P[t,1]-P[t,0])*u[:,:1]+(P[t,2]-P[t,0])*u[:,1:]; nn=N[t]; r=np.clip(np.exp(rg.normal(math.log(r0),.62,n)),r0*.35,r1)
    o=np.argsort(-r); kept=[]; 
    for i in o:
        if all(np.dot(c[i]-c[j],c[i]-c[j])>((r[i]+r[j])*.92)**2 for j in kept[-400:]): kept.append(i)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1.); s=bpy.context.object; sv=np.array([q.co for q in s.data.vertices],np.float32); sf=np.array([q.vertices for q in s.data.polygons],np.int32); bpy.data.objects.remove(s); V=[];FF=[];NN=[]
    for q,i in enumerate(kept):
        z=nn[i]; a=np.array([0,0,1.]) if abs(z[2])<.9 else np.array([1.,0,0]); x=np.cross(a,z); x/=np.linalg.norm(x); y=np.cross(z,x); j=1+.16*rg.normal(size=2); h=.50+.12*rg.random(); p=sv*np.array([j[0],j[1],h]); p=p+np.array([0,0,1])*0; vv=(p[:,:1]*x+p[:,1:2]*y+p[:,2:]*z)*r[i]+c[i]+z*r[i]*h*.18; V.append(vv); FF.append(sf+q*len(sv)); nr=sv/np.array([j[0],j[1],h]); nr=nr[:,:1]*x+nr[:,1:2]*y+nr[:,2:]*z; NN.append(nr/np.linalg.norm(nr,axis=1,keepdims=True))
    o=mesh(name,np.concatenate(V),np.concatenate(FF),np.concatenate(NN),mat); print(name,len(kept),flush=True); return o
def lathe(name,pr,mat,loc,seg=256):
    pr=np.array(pr,float); a=np.linspace(0,2*np.pi,seg,endpoint=False); k=len(pr); v=np.stack([np.outer(pr[:,0],np.cos(a)),np.outer(pr[:,0],np.sin(a)),np.repeat(pr[:,1:],seg,1)],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(k-1),np.arange(seg),indexing='ij'); f=np.stack([i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j],-1).reshape(-1,4)
    o=mesh(name,v,f,None,mat,loc); return o
def smooth(pts,n=14):
    """points with weights of roundness: Catmull-Rom through all of them"""
    p=np.array(pts,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(q)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.vstack(o+[p[-1:]])
# ---------------------------------------------------------------- things
LAY={}
def layer(n,objs): LAY.setdefault(n,[]).extend(objs)
P=parts(); red=metal('anod',(.62,.010,.012),.25,(.95,.30,.26),coat=.35); st=metal('steel',(.56,.54,.51),.25); ti=metal('ti',(.34,.31,.28),.32); blk=metal('blk',(.030,.030,.032),.46,(.22,.22,.23)); wm=water()
def place(n,mat,R,loc): a=P[n]; v=a[1]@np.array(R).T; o=mesh(n,v,a[3],a[2]@np.array(R).T,mat,loc,0.,a[4]); return o
cs=lambda q:(math.cos(q),math.sin(q))
def rx(a): c,s=cs(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(a): c,s=cs(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
# brake: stands on its caliper
DX,DY=F('dx',.055),F('dy',1.72); R=rz(math.radians(F('dyaw',-52)))@rx(math.radians(-66)); q=np.concatenate([P['caliper'][1]@R.T]); dz=-q[:,2].min(); cc=carbon()
b=[]
for n,mt in(('disc',cc),('bell',ti),('bobbins',st),('caliper',red)):
    a=P[n]; o=mesh(n,a[1],a[3],a[2],mt,(DX,DY,dz),0.,a[4]); o.rotation_euler=Matrix(R.tolist()).to_euler(); b.append(o)
layer('brake',b); print('brake height',round(dz+.166,3))
# cup
CX,CY=F('cx',.315),F('cy',2.45); gd=gold(); base=M('stone'); g=base.n('ShaderNodeTexCoord').outputs['Object']; n=base.noise(g,40,5,.7); base.set(Base_Color=base.mix(base.ss(n,.55,.75),(.006,.006,.007),(.03,.03,.032)),Roughness=.08,Coat_Weight=1.,Coat_Roughness=.03)
B0=[(0,.052),(.050,.052),(.0535,.0505),(.0550,.0475),(.0560,.006),(.0545,.0015),(.052,0)]; o1=lathe('plinth',B0[::-1],base,(CX,CY,0))
foot=smooth([(.0465,.0522),(.0470,.0560),(.0440,.0600),(.0300,.0660),(.0170,.0800),(.0115,.1010),(.0105,.1160)],12); knob=smooth([(.0105,.1160),(.0190,.1205),(.0225,.1275),(.0190,.1345),(.0110,.1390)],12); bowl=smooth([(.0110,.1390),(.0180,.1450),(.0390,.1600),(.0610,.1880),(.0740,.2260),(.0800,.2620),(.0835,.2960),(.0890,.3280),(.0960,.3490)],16); lip=[(.0972,.3512),(.0975,.3530),(.0962,.3542),(.0945,.3530)]; inn=smooth([(.0930,.3490),(.0862,.3280),(.0808,.2960),(.0772,.2620),(.0712,.2260),(.0580,.1900),(.0370,.1640),(.0,.1530)],14)
# reeding at the foot of the bowl
pr=np.vstack([foot,knob[1:],bowl[1:],lip,inn]); o2=lathe('cup',pr,gd,(CX,CY,0),384); v=np.empty(len(o2.data.vertices)*3,np.float32); o2.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); rr=np.hypot(v[:,0],v[:,1]); aa=np.arctan2(v[:,1],v[:,0]); k=len(pr); outer=np.repeat(np.arange(k)<len(foot)+len(knob)+len(bowl)-2,384); w=np.clip((v[:,2]-.1405)/.012,0,1)*np.clip((.222-v[:,2])/.018,0,1); w=w*w*(3-2*w)*outer; fl=np.abs(np.sin(aa*16))**.8; s=1-w*(1-fl)*.055; v[:,0]*=s; v[:,1]*=s; o2.data.vertices.foreach_set('co',v.ravel()); o2.data.update()
hd=[]
for sg in(-1,1):
    pts=[(.0795,.2580),(.0980,.2680),(.1230,.2900),(.1330,.2620),(.1200,.2180),(.0900,.1880),(.0660,.1850),(.0560,.1810)]; c=smooth(pts,10); h=hose([(CX+sg*a*math.cos(.10),CY+sg*a*math.sin(.10),z) for a,z in c[::4]],.0052,gd); h.name='handle'; hd.append(h)
layer('cup',[o1,o2]+hd)
# reel with covers: a used slick standing on the lane
TX,TY=F('tx',.93),F('ty',4.55); T=np.load(os.path.join(HERE,'tyre.npz')); rb=rubber(9,'cov_0.png'); inn_=plainrub(); ang=math.radians(F('tyaw',24)); th=F('tr',.585)
def tyre(x,y,yaw,rot,mat):
    o=mesh('tyre',T['ov']*.001,T['of'],T['on'],mat,(x,y,.3595)); o.rotation_euler=(rot,0,yaw); i=mesh('inner',T['iv']*.001,T['if_'],T['in_'],inn_,(x,y,.3595)); i.rotation_euler=(rot,0,yaw); return[o,i]
layer('reel',tyre(TX,TY,ang,th*2*math.pi,rb))
# nut, red, wet, a hand away from the lens
NX,NY=F('nx',.228),F('ny',1.04); Rn=rz(math.radians(F('nyaw',-58)))@np.array([[1,0,0],[0,1,0],[0,0,1.]])@rx(math.radians(F('nr',12))); a=P['nut']; c0=np.array([a[1][:,0].mean(),0,0]); v=(a[1]-c0)@Rn.T; tl=math.radians(F('nt',9)); Rt=rz(math.radians(-58)); 
# leans back a little on the stones
ax=Rt@np.array([0,1,0.]); K_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); Rl=np.eye(3)+math.sin(tl)*K_+(1-math.cos(tl))*K_@K_; v=v@Rl.T; nz=-v[:,2].min(); no=mesh('nut',(a[1]-c0),a[3],a[2],red,(NX,NY,nz),0.,a[4]); no.rotation_euler=Matrix((Rl@Rn).tolist()).to_euler()
layer('nut',[no])
# rain on them
lam=lambda c,n:np.ones(len(c))
layer('nut',[drops([no],520,.00085,.0034,4,wm)]); layer('cup',[drops([o2],620,.0008,.0030,5,wm,lambda c,n:(c[:,2]>.055)*1.)]); layer('brake',[drops([b[3]],420,.0008,.0028,6,wm)])
# ---------------------------------------------------------------- lane, wall and air
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,38,0)); f=bpy.context.object; f.scale=(30,86,1); bpy.ops.object.transform_apply(scale=True); f.name='floor'; gm=wetground([(3.35,.11,-13,13)],F('lvl',.55),0.,[]); f.data.materials.append(gm.m); f.location.x=F('gx',2.6); f.location.y=F('gy',.7)
DY0=70.
GROUPS[:]=[]
def lane():
    """the pit lane down to its end: open garages on the right, the wall on the left, a gantry with five lamps"""
    wl=M('wall'); g=wl.n('ShaderNodeTexCoord').outputs['Object']; n=wl.noise(g,3,5,.65); wl.set(Base_Color=wl.mix(n,(.030,.030,.032),(.065,.063,.061)),Roughness=.6); st=M('dark'); st.set(Base_Color=(.02,.02,.022),Roughness=.5)
    X=3.3; rg=np.random.default_rng(12); y=6.0; box('header',(X,y-2,2.85),(X+.5,DY0,4.6),wl); k=0
    TON=[(1.,.93,.84),(.86,.93,1.),(1.,.88,.72),(1.,.05,.03),(.92,.96,1.)]; E=[1.1,.10,.75,.30,1.0,.55,.12,.9,.6,1.0,.4,.8]; C=[0,1,2,3,4,0,1,2,4,0,3,1]
    while y<DY0-5:
        box('pier',(X,y,0),(X+.5,y+.95,2.86),wl); q=emis(f'bay{k}',TON[C[k%12]],E[k%12]*3.4); o=mesh(f'bay{k}',[(X+2.6,y+.6,0),(X+2.6,y+5.6,0),(X+2.6,y+5.6,2.9),(X+2.6,y+.6,2.9)],[(0,1,2,3)],None,q); grp(o,'B'); box('side',(X+.4,y+.90,0),(X+2.7,y+.98,2.9),wl)
        if k%3!=1: stack(X+.95+rg.uniform(-.2,.3),y+1.9+rg.uniform(0,.8),int(rg.integers(2,5)),plainr_,k)
        if k%2==0: person(X-.25+rg.uniform(-.3,.1),y+3.6+rg.uniform(-.5,.6),rg.uniform(0,3),st,k)
        y+=5.6; k+=1
    ln=emis('line',(1.,.96,.90),5.); o=mesh('line',[(X-.02,4.,2.95),(X-.02,DY0,2.95),(X-.02,DY0,3.01),(X-.02,4.,3.01)],[(0,1,2,3)],None,ln); grp(o,'B')
    box('pwall',(-4.0,3.,0),(-3.7,DY0,1.12),wl); box('rail',(-3.86,3.,1.9),(-3.82,DY0,1.95),st)
    for i in range(26): box('post',(-3.86,3.+i*2.6,1.1),(-3.82,3.05+i*2.6,2.6),st)
    box('end',(-14,DY0,0),(14,DY0+.4,5.),wl); box('gantry',(-3.9,30.3,2.72),(3.3,30.5,3.3),st)
plainr_=plainrub(); lane()
def spot(name,at,to,e,col,ang,blend=.55,r=.05):
    l=bpy.data.lights.new(name,'SPOT'); l.energy=e; l.color=col; l.spot_size=math.radians(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
# every thing has its own lamp: a soft strip that shapes it and a hard one from behind that cuts it out of the dark
def pair(g,c,h,k=1.,soft=(.5,.16),d=1.):
    x,y=c; grp(area(g+'a',(x-.62*d,y-.10*d,h+.62*d),soft,3.4*k*d*d,(1.,.95,.88),(x,y,h*.5),95.),g); grp(spot(g+'b',(x+.55*d,y+1.15*d,h+1.15*d),(x,y,h*.5),62*k*d*d,(.93,.965,1.),24.,.6,.04),g)
pair('O0',(DX,DY),.36,8.,(.55,.14),.9); grp(area('O0c',(DX+.98,DY-.30,.52),(.07,.50),2.6,(1.,.96,.90),(DX,DY,.20),100.),'O0'); pair('O1',(TX,TY),.72,2.6,(1.1,.25),1.5); grp(area('O1c',(TX-.15,TY-2.1,1.15),(.9,.5),34,(1.,.95,.88),(TX,TY,.36),70.),'O1'); pair('O2',(CX,CY),.35,11.,(.50,.12),.9); pair('O3',(NX,NY),.116,4.5,(.30,.10),.55)
grp(area('redb',(2.7,3.6,.42),(.16,.70),26,RED,(.35,1.9,.20),110.),'R'); grp(area('reda',(-2.6,5.4,.55),(.14,1.2),22,RED,(.4,2.2,.2),110.),'R')
grp(area('fill',(-.9,-.5,1.9),(1.6,1.0),40.,(.86,.92,1.),(.4,2.2,.1)),'K')
# far lamps of the lane: seen by the ground, drawn by the page
LAMPS=[(-3.05+.52*j,30.2,3.02,RED,2.6) for j in range(5)]                                   # the start, far down the lane
LAMPS+=[(-3.84,6.2+i*5.2,2.02+.02*i,(RED if i%3==1 else WARM),(.5 if i%3==1 else .8)) for i in range(9)]          # along the wall
LAMPS+=[(3.22,9.+i*5.6,3.32,(COOL if i%2 else WARM),1.5) for i in range(9)]                                         # above the garages
LAMPS+=[(-.55,24.,.52,RED,1.),(.42,24.,.52,RED,1.),(1.9,38.,.7,(1.,.55,.12),1.6),(-1.6,46.,.6,COOL,2.2),(-1.05,46.,.6,COOL,2.2)]   # cars and a beacon
for i,(x,y,z,c,k) in enumerate(LAMPS):
    m=emis(f'far{i}',c,900*k*max(1.,(y/9.)**1.2)); bpy.ops.mesh.primitive_uv_sphere_add(radius=.022,location=(x,y,z),segments=16,ring_count=8); o=bpy.context.object; o.name=f'far{i}'; o.data.materials.append(m.m); o.visible_camera=False; grp(o,'P')
hz=vol('haze',F('haze',.014),.62,(-12,-3,-.02),(12,DY0-.02,5)); fg=vol('fog',F('fog',.16),.60,(-7,3.2,-.01),(7,22,1.6),dict(f=.8,a=.42,b=.76,z0=.02,z1=.9,top=.04)); sc.world.lightgroup=''
# ---------------------------------------------------------------- camera: a hand above the ground, no blur here, the page has the lens
DW,DH=1512,827; OV=[int(q) for q in str(A.get('ov','0,0')).split(',')]; c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; HC=F('ch',.200); cam.location=(0,0,HC); cam.rotation_euler=(math.pi/2,0,0); c.lens=F('lens',60.); c.sensor_width=36.*(DW+2*OV[0])/DW; c.shift_y=-(DH/2-F('hor',330.))/(DW+2*OV[0]); c.clip_end=60; c.clip_start=.02
PV=campv(cam,W,H); fpx=c.lens/36*DW
json.dump(dict(pv=[list(r) for r in PV],design=[DW,DH,-OV[0],-OV[1],DW+OV[0],DH+OV[1]],f=fpx,h=HC,at=dict(brake=DY,cup=CY,reel=TY,nut=NY),far=[[x,y,z,*c_,k] for x,y,z,c_,k in LAMPS]),open(O+'_cam.json','w'))
def box2(objs,pad=10):
    xs=[];ys=[]
    for o in objs:
        for q in o.bound_box:
            v=PV@(o.matrix_world@Vector(q)).to_4d(); xs.append((v.x/v.w*.5+.5)*W); ys.append((.5-v.y/v.w*.5)*H)
    return [max(0,int(min(xs))-pad),max(0,int(min(ys))-pad),min(W,int(max(xs))+pad),min(H,int(max(ys))+pad)]
allo=[o for k in LAY for o in LAY[k]]; sc.render.use_persistent_data=True; doall='all' in what; cj={}
for k in LAY: cj[k]=[q/s for q,s in zip(box2(LAY[k]),(W,H,W,H))]
json.dump(cj,open(O+'_crops.json','w')); print(cj)
air=[hz,fg]; solid=[o for o in bpy.data.objects if o.type in('MESH','CURVE') and o not in air]
def show(vis,vols):
    for o in solid: o.visible_camera=(o in vis) and not o.name.startswith('far')
    for o in air: o.hide_render=not vols
if doall or 'base' in what: show([o for o in solid if o not in allo],False); sc.render.film_transparent=False; passes(O+'_base.exr',W,H,S)
for k in LAY:
    if doall or k in what: show(LAY[k],False); sc.render.film_transparent=True; cr=box2(LAY[k]); passes(O+f'_{k}.exr',W,H,S,cr)
sc.render.film_transparent=False
if doall or 'air' in what: show(solid,True); blackall(); passes(O+'_air.exr',W//2,H//2,S)
