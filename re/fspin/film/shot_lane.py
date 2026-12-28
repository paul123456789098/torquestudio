"""shot 4, straight down from a crane with a very long lens: the reel prints on the lane, further down three cards lie on it. One metre of ground is the same length everywhere, so the page can roll it."""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); exec(compile(open(os.path.join(HERE,'set2.py')).read(),'set2.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/ln')
S=int(F('s',48)); what=str(A.get('what','base')).split(','); PPM=F('ppm',400.); PORT=int(F('port',0))
sc=reset(GPU,S); sc.cycles.max_bounces=6; sc.cycles.adaptive_threshold=.006; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.0004,.0004,.0005,1)
TH=math.radians(F('tilt',20.)); CT,ST=math.cos(TH),math.sin(TH)
# the strip: x across, y up the page, 0 where the cards begin
X0,X1,Y0,Y1=(-.80,.80,-1.22,1.66) if not PORT else (-.42,.42,-2.32,2.23)
ROWS=[1.196,.748,.300] if not PORT else [2.2-.356*(.52+k) for k in range(6)]; BAND=.166 if not PORT else .125
CARD=[(-.108,-.425,.10),(.210,-.572,-.075),(.524,-.462,.05)] if not PORT else [(-.172,-1.44,.10),(.172,-1.52,-.07),(-.050,-1.835,.05)]
CARD=[(x,y,r) for x,y,r in CARD]; CW,CH=.300,.415
exec(compile(open(os.path.join(HERE,'ground.py')).read(),'ground.py','exec'))
RG=F('gr',1250.); PIT=.448 if not PORT else .356
def lift(x,y,n1,n2):
    """millimetres: rows stand on dry backs, water collects between them; the cards and the list lie on dry ground too"""
    r=np.zeros_like(x); top=(ROWS[0]+PIT/2+.04) if not PORT else 99.; low=ROWS[-1]-PIT*.62
    k=nss(y,low-.10,low+.06); r+=k*(3.1*np.cos((y-ROWS[0]+.012*n1)*2*math.pi/PIT)+.9)
    p=1-k; u=np.full_like(x,-1.35)
    if PORT: u=u+5.*nss(-np.abs(y+.60)+.05*n1,-.60,-.42)
    else: u=u+4.6*nss(-(x+.10*n1),.20,.38)*nss(-y,-.02,.08)
    for(cx,cy,_)in CARD: q=np.maximum(np.abs(x-cx)/(CW*.5+.05),np.abs(y-cy)/(CH*.5+.05)); u=u+1.9*nss(-(q+.10*n1),-1.25,-.80)
    r+=p*u; w=1.-.45*k*nss(np.cos((y-ROWS[0])*2*math.pi/PIT),.2,.7); return r+n1*2.05*w+n2*.42
MX=.14; EXT=[X0-MX,X1+MX,Y0-MX,Y1+MX]
if A.get('patch'): EXT=[float(q) for q in str(A['patch']).split(',')]
NEEDG=any(k in what for k in('base','paint','wear','cards','real'))
if NEEDG:
    G=lay(*EXT,RG,lift,[(1.03,.16,.05,.24,.95,71),(-.80,-.10,.04,.26,.9,72)] if not PORT else [(1.3,.30,.1,.20,.9,71),(-1.9,-.2,.05,.2,.9,72)],None,seed=int(F('gs',3)),LV=F('lvl',0.),st=int(F('st',2)))
    gm=lanemat(G,F('rip',.012)); gnormals(G,int(F('st',2))); g0,gw=lanemesh(G,gm); under=mesh('under',[(X0-3,Y0-3,-.012),(X1+3,Y0-3,-.012),(X1+3,Y1+3,-.012),(X0-3,Y1+3,-.012)],[(0,1,2,3)],None,plainrub())
    ZT=float(np.percentile(G['z'],99))
def dens(x,y): k=min(abs(y-r) for r in ROWS); a=.30 if k<BAND*.75 else 1.; return a*(.30+.70*math.exp(-((y-(1.03+.16*x)-.15)/.10)**2)+.5*math.exp(-((y-(-.80-.10*x)+.16)/.09)**2))
if NEEDG: cr=crumbs(G,int(F('crumbs',520)*(EXT[1]-EXT[0])*(EXT[3]-EXT[2])/5.3),5,dens,plainrub())
else: gm=M('asphalt'); gm.set(Base_Color=(.022,.022,.023),Roughness=.45); g0=mesh('floor',[(-5,-5,.003),(5,-5,.003),(5,5,.003),(-5,5,.003)],[(0,1,2,3)],None,gm)
# ---------------------------------------------------------------- light: two low suns that rake the stones, a weak sky, lamps that stand in the water
def sun(n,az,el,e,col,ang): l=bpy.data.lights.new(n,'SUN'); l.energy=e; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new(n,l); sc.collection.objects.link(o); d=Vector((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el)))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
W1=grp(sun('W',176.,F('wel',15.),F('w1',2.5),(.93,.965,1.),1.1),'W'); W2=grp(sun('W2',170.,F('wel',15.)+3.,F('w2',1.15),(.93,.965,1.),5.),'W'); 
if NEEDG: grp(area('R',(1.95,(Y0+Y1)/2+.2,.44),(.10,(Y1-Y0)+1.2),F('re',52.),RED,(-.25,(Y0+Y1)/2+.2,0)),'R')
else: grp(sun('R',14.,13.,4.2,RED,3.),'R')
KS=sun('KS',-108.,30.,3.2,(.90,.94,1.),8.); grp(KS,'K'); sky=area('K',(0,(Y0+Y1)/2+1.1,3.0),(5.5,5.),42.,(.88,.93,1.),(0,(Y0+Y1)/2,0)); grp(sky,'K')
GO=[]
if NEEDG: exec('''
# the light comes in through the doors on the left: bright where the rows are, a person stands in the way further down
blk0=M('gobo'); blk0.set(Base_Color=(0,0,0),Roughness=1.,Specular_IOR_Level=0.); GO=[]; XG=-2.3; TW4=math.tan(math.radians(4.)); up=lambda y:y+TW4*(-XG)
hb=(.155 if not PORT else .118); ed=sorted([up(r)+q for r in ROWS for q in(-hb,hb)]); ed=[ed[0]-9.]+ed+[ed[-1]+9.]
low_=up(-.02)
for a_,b_ in zip(ed[0::2],ed[1::2]):
    if a_<low_<b_: a_=low_                                            # below the rows the door is wide open
    GO.append(box('gobo',(XG-.05,a_,-.1),(XG,b_,3.),blk0))
if PORT: GO.append(box('gobo',(XG-.05,up(-1.03),-.1),(XG,up(-.14),3.),blk0))   # the list stands here
n0=set(bpy.data.objects); [person(-1.75-.35*k,up(yy)-.05,1.4+k*.5,blk0,k,.09) for k,yy in enumerate([-.30,-1.02] if not PORT else [-1.98])]; GO+=[o for o in bpy.data.objects if o not in n0]
GO=[o if o is not None else None for o in GO]; GO=[o for o in bpy.data.objects if o.name.startswith(('gobo','leg'))]
for o in GO: o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
gc=bpy.data.collections.new('nogobo'); [gc.objects.link(o) for o in GO]
for q in gc.collection_objects: q.light_linking.link_state='EXCLUDE'
for l_ in(W2,KS,sky): l_.light_linking.blocker_collection=gc
''')
def mirror(yg,h): return yg+h*math.tan(TH)                       # a lamp hung here is met by the eye in the water at yg
wc=bpy.data.collections.new('wetonly'); [wc.objects.link(o) for o in bpy.data.objects if o.name.startswith('floorwet')]
def onlywet(o): o.light_linking.receiver_collection=wc; o.visible_diffuse=False; return o
LH=2.2; led=toimg('led',ledimg())
def lampface(n,col,e,im):
    q=emis(n,col,1.,True); m=NT.__new__(NT); m.m=q.m; m.t=q.m.node_tree; m.N=m.t.nodes; m.L=m.t.links; m.b=None; em=[x for x in m.N if x.type=='EMISSION'][0]; k=m.tex(im,m.n('ShaderNodeTexCoord').outputs['UV'],'EXTEND').outputs[0]; m.L.new(m.math('MULTIPLY',k,e),em.inputs['Strength']); return q
def lampq(n,P4,q): o=mesh(n,P4,[(0,1,2,3)],None,q); u_=o.data.uv_layers.new(name='uv'); [setattr(u_.data[i_],'uv',c_) for i_,c_ in enumerate([(0,0),(1,0),(1,1),(0,1)])]; onlywet(o); grp(o,'L'); return o
for k,yg in enumerate([1.470,-.965] if not PORT else [2.14,-2.15]):
    for j in range(5):
        r_=.105 if not PORT else .066; x_=(j-2)*(.32 if not PORT else .17); y_=mirror(yg,LH); lampq(f'lp{k}{j}',[(x_-r_,y_-r_,LH),(x_+r_,y_-r_,LH),(x_+r_,y_+r_,LH),(x_-r_,y_+r_,LH)],lampface(f'lp{k}{j}',(1,.012,.005),F('le',26.),led))
FX=[(-.34,.972,.16),(.66,.955,.10),(.10,.524,-.13),(-.88,.545,-.20),(-.42,.075,.09),(.62,.090,.17),(.30,-.47,-.12)] if not PORT else [(-.1,1.84,.16),(.12,1.48,-.12),(-.15,1.13,.12),(.1,.77,-.15),(-.05,.40,.1),(0.,.057,.14),(-.2,-1.16,.1),(.15,-1.62,-.1)]
tim=toimg('tubes',tubeimg())
for k,(xg,yg,an) in enumerate(FX):
    c_,s__=math.cos(an),math.sin(an); L_,w_=(.60,.078) if not PORT else (.36,.052); yb=mirror(yg,LH); lampq(f'tube{k}',[(xg+a_*c_-b_*s__,yb+a_*s__+b_*c_,LH) for a_,b_ in((-L_,-w_),(L_,-w_),(L_,w_),(-L_,w_))],lampface(f'tube{k}',(.93,.965,1.),F('te',38.),tim))
sc.world.lightgroup=''
# ---------------------------------------------------------------- cards: heavy board, a little warped, so that one corner stands off the ground
NX,NY=60,84; u=np.linspace(-1,1,NX); v=np.linspace(-1,1,NY)
def card(i,x,y,rot,mat):
    U,V=np.meshgrid(u,v,indexing='ij'); rg=np.random.default_rng(40+i); a=rg.uniform(.5,1.,4)*[.0055,.0035,.0045,.004]; Z=.0016+a[0]*np.clip(U,0,1)**2*np.clip(V,0,1)**2*1.6+a[1]*np.clip(-U,0,1)**3+a[2]*np.clip(-V,0,1)**3*np.clip(U,0,1)
    # rounded corners: pull the grid in
    R=.016; px,py=U*CW/2,V*CH/2; ex=np.maximum(np.abs(px)-(CW/2-R),0); ey=np.maximum(np.abs(py)-(CH/2-R),0); L=np.maximum(np.hypot(ex,ey),1e-9); k=np.minimum(1.,R/L); px=np.sign(px)*(np.minimum(np.abs(px),CW/2-R)+ex*k); py=np.sign(py)*(np.minimum(np.abs(py),CH/2-R)+ey*k)
    P_=np.stack([px,py,Z],-1).reshape(-1,3); ii,jj=np.meshgrid(np.arange(NX-1),np.arange(NY-1),indexing='ij'); f=np.stack([ii*NY+jj,(ii+1)*NY+jj,(ii+1)*NY+jj+1,ii*NY+jj+1],-1).reshape(-1,4); xi=np.clip(((x+np.array([-.13,.13])-EXT[0])*RG).astype(int),0,G['z'].shape[1]-1); yi=np.clip(((y+np.array([-.18,.18])-EXT[2])*RG).astype(int),0,G['z'].shape[0]-1); q_=G['z'][yi[0]:yi[1]+1:3,xi[0]:xi[1]+1:3]; zc=float(np.percentile(q_,96)) if q_.size>4 else ZT; o=mesh(f'card{i}',P_,f,None,mat,(x,y,zc)); o.rotation_euler=(0,0,rot); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.0014; md.offset=-1; return o
nc=M('cardn'); nc.set(Base_Color=(.4,.4,.4),Roughness=.35); cs_=Sw(nc.m)
def foil():
    """silver ink that is rubbed off: fine stripes of the screen, dull, with a few marks"""
    m=M('foil'); g=m.n('ShaderNodeTexCoord').outputs['Object']; q=m.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':5.}).outputs[0]
    def bx(n): t=m.tex(img(n,True),uv); t.projection='BOX'; t.projection_blend=.3; return t.outputs[0]
    S1,C=bx('met_s.png'),bx('met_c.png'); d=m.math('FRACT',m.math('MULTIPLY',m.math('ADD',q[0],m.math('MULTIPLY',q[1],.45)),26.)); st=m.math('GREATER_THAN',d,.5); n=m.noise(g,30,4,.6); sp=m.n('ShaderNodeTexVoronoi',i={'Vector':g,'Scale':900.}).outputs[1]; sp=m.n('ShaderNodeSeparateColor',i={0:sp}).outputs[0]
    c=m.mix(st,(.43,.44,.46),(.41,.42,.44)); c=m.mix(m.math('MULTIPLY',m.ss(n,.5,.75),.25),c,(.30,.30,.31)); r=m.math('ADD',m.math('ADD',.27,m.math('MULTIPLY',st,.012)),m.math('ADD',m.math('MULTIPLY',S1,.16),m.math('MULTIPLY',sp,.12)))
    b=m.n('ShaderNodeBump',i={'Strength':.7,'Distance':.0002,'Height':m.math('ADD',m.math('MULTIPLY',C,-.6),m.math('ADD',m.math('MULTIPLY',sp,.25),m.math('MULTIPLY',m.noise(g,16,3,.6),1.2)))}).outputs[0]; m.set(Base_Color=c,Metallic=.92,Roughness=r,Normal=b); return m
fm=foil(); CD=[card(i,x,y,r,nc) for i,(x,y,r) in enumerate(CARD)] if NEEDG else []
# ---------------------------------------------------------------- the reel seen from above, axle up the page; the near side shows the wheel
KR=F('kr',1.) if not PORT else .52; P=parts(); T=np.load(os.path.join(HERE,'tyre.npz')); al=metal('rim',(.16,.16,.17),.30,(.70,.70,.72)); red=metal('anod',(.62,.010,.012),.25,(.95,.30,.26),coat=.35); st=metal('steel',(.56,.54,.51),.25); blk=metal('blk',(.030,.030,.032),.46,(.22,.22,.23))
Mt=Matrix.Translation((0,0,.3595*KR))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Scale(KR,4); emp=bpy.data.objects.new('wheel',None); sc.collection.objects.link(emp); emp.matrix_world=Mt
def on(o): o.parent=emp; o.location=(0,0,0); return o
nr=M('neutral'); nr.set(Base_Color=(.018,.0175,.017),Roughness=.5); sw=Sw(nr.m); D={}
D['tyre']=on(mesh('tyre',T['ov']*.001,T['of'],T['on'],nr)); D['inner']=on(mesh('inner',T['iv']*.001,T['if_'],T['in_'],plainrub()))
for n,mt in(('rim',al),('nut',red),('axle',st)): a=P[n]; D[n]=on(mesh(n,a[1],a[3],a[2],mt,(0,0,0),0.,a[4]))
cap=on(mesh('cap',*(lambda a:(np.concatenate([[(-.13,0,0)],np.stack([np.full(64,-.13),.236*np.sin(a),.236*np.cos(a)],1)]),np.stack([np.zeros(64,int),np.arange(64)+1,(np.arange(64)+1)%64+1],1)))(np.linspace(0,2*np.pi,64,endpoint=False)),None,blk)); D['cap']=cap
WH=[D[k] for k in D]
KC=bpy.data.collections.new('ks'); [KC.objects.link(o) for o in WH]; KS.light_linking.receiver_collection=KC
# ---------------------------------------------------------------- coin
def coin():
    from_=bpy.data.images.load(os.path.join(HERE,'coin.png')); n=from_.size[0]; px=np.empty(n*n*4,np.float32); from_.pixels.foreach_get(px); a=px.reshape(n,n,4)[:,:,0]; k=360; idx=(np.linspace(0,n-1,k)).astype(int)
    f=np.fft.fft2(a); fy=np.fft.fftfreq(n)[:,None]; fx=np.fft.fftfreq(n)[None]; a=np.real(np.fft.ifft2(f*np.exp(-2*(math.pi*2.6)**2*(fx*fx+fy*fy)))); h=a[np.ix_(idx,idx)]; r0=.0475; X,Y=np.meshgrid(np.linspace(-1,1,k),np.linspace(-1,1,k)); rr=np.maximum(np.hypot(X,Y),1e-9); s_=np.maximum(np.abs(X),np.abs(Y))/rr; X2,Y2=X*s_,Y*s_    # square grid to a disc
    ix=((X2*.5+.5)*(n-1)).clip(0,n-1).astype(int); iy=((Y2*.5+.5)*(n-1)).clip(0,n-1).astype(int); h=a[iy,ix]; rd=np.hypot(X2,Y2); z=.0062+h*.00095-np.clip((rd-.985)/.015,0,1)**2*.0012; V=np.stack([X2*r0,Y2*r0,z],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(k-1),np.arange(k-1),indexing='ij'); f_=np.stack([i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j],-1).reshape(-1,4)
    t=np.linspace(0,2*np.pi,1440,endpoint=False); re=r0*(1-.006*(np.sin(t*180)>.0)); side=np.concatenate([np.stack([re*np.cos(t),re*np.sin(t),np.full(1440,.0051)],1),np.stack([re*np.cos(t),re*np.sin(t),np.full(1440,.0004)],1)]); q=np.arange(1440); fs=np.stack([q,q+1440,(q+1)%1440+1440,(q+1)%1440],1)
    gd=metal('coin',(.95,.58,.20),.20,(1.,.80,.44),tile=.05,scr=.6,dirt=.0); o=mesh('coin',V,f_,None,gd); e=mesh('coinedge',side,fs,None,gd); return[o,e]
CO=coin() if 'coin' in what else []
# ---------------------------------------------------------------- camera
CX,CY=(X0+X1)/2,(Y0+Y1)/2
def aim(cx,cy,w,h_,W,H,z0=0.): c=cam.data; c.ortho_scale=w; d=Vector((0,ST,-CT)); cam.location=Vector((cx,cy,z0))-d*9.; cam.rotation_euler=(TH,0,0); sc.render.resolution_x=W; sc.render.resolution_y=H
c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.clip_end=40
allm=[o for o in bpy.data.objects if o.type=='MESH']
def show(vis,hide=()):
    for o in allm: o.visible_camera=(vis is None or o in vis) and not o.name.startswith(('lp','tube','gobo','leg')); o.hide_render=o in hide
hid=WH+CO; W=int(round((X1-X0)*PPM)); H=int(round((Y1-Y0)*CT*PPM)); J=dict(tilt=F('tilt',20.),strip=[X0,X1,Y0,Y1],rows=ROWS,cards=CARD,card=[CW,CH],kr=KR,ppm=PPM); sc.render.use_persistent_data=True
def crop(x0,x1,y0,y1): return[max(0,int((x0-X0)*PPM)),max(0,int((Y1-y1)*CT*PPM)),min(W,int((x1-X0)*PPM)),min(H,int((Y1-y0)*CT*PPM))]
aim(CX,CY,X1-X0,0,W,H); bx=[min(c_[0] for c_ in CARD)-.21,max(c_[0] for c_ in CARD)+.21,min(c_[1] for c_ in CARD)-.255,max(c_[1] for c_ in CARD)+.255]; cc_=crop(*bx); J['ccrop']=[q/s for q,s in zip(cc_,(W,H,W,H))]; J['pcrop']=[q/s for q,s in zip(crop(X0,X1,-.02,Y1),(W,H,W,H))]
if 'real' in what: show(None,(hid if A.get('noreel') else CO)); cs_.real(); sw.real(); emp.matrix_world=Matrix.Translation((.25,ROWS[1] if ROWS else 1.,0))@Mt; [o.data.materials.__setitem__(0,fm.m) for o in CD]; passes(O+'_real.exr',W,H,S,crop(*[float(q) for q in A['crop'].split(',')]) if A.get('crop') else None); [o.data.materials.__setitem__(0,nc.m) for o in CD]; emp.matrix_world=Mt; sw.black()
if 'base' in what: cs_.black(); show(None,hid); passes(O+'_base.exr',W,H,S,crop(*[float(q) for q in A['crop'].split(',')]) if A.get('crop') else None)
if 'paint' in what: cs_.black(); show(None,hid); gm.pv.outputs[0].default_value=1.; passes(O+'_paint.exr',W,H,S,crop(X0,X1,-.02,Y1)); gm.pv.outputs[0].default_value=0.
if 'wear' in what:
    show(None,hid); t=gm.t; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; old=out.inputs[0].links[0].from_socket; e=t.nodes.new('ShaderNodeEmission'); t.links.new(gm.use,e.inputs[0]); t.links.new(e.outputs[0],out.inputs[0]); passes(O+'_wear.exr',W,H,16,crop(X0,X1,-.02,Y1),False); t.links.new(old,out.inputs[0])
if 'cards' in what:
    show(None,hid); [o.data.materials.__setitem__(0,fm.m) for o in CD]; passes(O+'_foil.exr',W,H,S,cc_); [o.data.materials.__setitem__(0,nc.m) for o in CD]
    cs_.white(); passes(O+'_cw.exr',W,H,S,cc_); cs_.gloss(.18); passes(O+'_cg.exr',W,H,S,cc_); cs_.black(); show(None,hid+CD); passes(O+'_cnone.exr',W,H,S,cc_); show(None,hid); maskpass(O+'_cmask.exr',W,H,CD,cc_)
# the reel by itself, on a plain white ground that keeps only its shadow
if 'tyre' in what or 'rim' in what:
    wd,hh=1.30*KR,1.42*KR; PT=F('tppm',PPM); w,h_=int(wd*PT),int(hh*PT); aim(0,.16*KR,wd,0,w,h_); PV=campv(cam,w,h_); J['reel']=dict(pv=[list(r) for r in PV@Mt],win=[-wd/2,wd/2],h=hh,cy=.16*KR); show([o for o in WH],CD+CO); cr=boxof(PV,w,h_,[D['tyre']]); J['reel']['crop']=[q/s for q,s in zip(cr,(w,h_,w,h_))]; rc=boxof(PV,w,h_,[D['rim'],D['nut']]); J['reel']['rim']=[q/s for q,s in zip(rc,(w,h_,w,h_))]
    pl=M('plain'); pl.set(Base_Color=(1.,1.,1.),Roughness=1.,Specular_IOR_Level=0.); fl=bpy.data.objects['floor']
    if 'tyre' in what:
        show([o for o in WH],CD+CO); sw.white(); passes(O+'_tw.exr',w,h_,S,cr); sw.gloss(.50); passes(O+'_tg.exr',w,h_,S,cr); sw.gloss(.20); passes(O+'_th.exr',w,h_,S,cr); sw.black()
        fl.data.materials[0]=pl.m; show([fl],CD+CO); passes(O+'_tsh.exr',w,h_,S); show([fl],CD+CO+WH); passes(O+'_tno.exr',w,h_,S); fl.data.materials[0]=gm.m; show(None,CD+CO); maskpass(O+'_tm.exr',w,h_,[D['rim'],D['nut'],D['axle'],D['cap'],D['inner']],rc)
    if 'rim' in what:
        show([o for o in WH],CD+CO); N=int(F('rn',12))
        for k in range(N):
            for n in('rim','nut','axle'): D[n].rotation_euler=(2*math.pi*k/N/5,0,0)
            passes(O+f'_rim{k:02d}.exr',w,h_,max(32,int(S*.4)),rc)
if 'coin' in what:
    cd=F('cppm',1600.); w=h_=int(.118*cd); aim(0,.0+.0035*ST,.118,0,w,h_); fl=bpy.data.objects['floor']; J['coin']=dict(size=.118); N=int(F('cn',18))
    for k in range(N):
        for o in CO: o.rotation_euler=(0,0,2*math.pi*k/N)
        show(CO,CD+WH); sc.render.film_transparent=True; passes(O+f'_coin{k:02d}.exr',w,h_,S); sc.render.film_transparent=False
    pl=M('plain'); pl.set(Base_Color=(1.,1.,1.),Roughness=1.,Specular_IOR_Level=0.); fl.data.materials[0]=pl.m; w2=int(.24*cd/3); aim(0,0,.24,0,w2,w2); show([fl],CD+WH); passes(O+'_csh.exr',w2,w2,S); show([fl],CD+WH+CO); passes(O+'_cno.exr',w2,w2,S); fl.data.materials[0]=gm.m
json.dump(J,open(O+f'_{A.get("j","j")}.json','w'))
