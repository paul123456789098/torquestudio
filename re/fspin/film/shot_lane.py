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
CARD=[(-.060,-.425,.10),(.262,-.570,-.075),(.574,-.460,.05)] if not PORT else [(-.172,-1.44,.10),(.172,-1.52,-.07),(-.050,-1.835,.05)]
CARD=[(x,y,r) for x,y,r in CARD]; CW,CH=.300,.415
def wet():
    """asphalt as in the other shots, water kept off the places that are printed"""
    m=M('asphalt'); g=m.n('ShaderNodeTexCoord').outputs['Object']; q=m.n('ShaderNodeSeparateXYZ',i={0:g}); x,y,_=q.outputs
    uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':2.}).outputs[0]; c=m.tex(img('asphalt_c.png'),uv).outputs[0]; o=m.n('ShaderNodeSeparateColor',i={0:m.tex(img('asphalt_orh.png',True),uv).outputs[0]}); ao,ro,h=o.outputs[:3]; nt=m.tex(img('asphalt_n.png',True),uv).outputs[0]
    c=m.n('ShaderNodeHueSaturation',i={'Saturation':.30,'Color':c}).outputs[0]; m.pv=m.n('ShaderNodeValue'); m.pv.outputs[0].default_value=0.; w=m.pv.outputs[0]
    n1=m.noise(g,3.1,5,.62); n2=m.noise(g,26,5,.68); n3=m.noise(g,110,3,.6); m.use=m.math('ADD',m.math('MULTIPLY',h,.60),m.math('ADD',m.math('MULTIPLY',n1,.50),m.math('MULTIPLY',n2,.50)))
    big=m.math('MULTIPLY',m.math('SUBTRACT',m.noise(m.n('ShaderNodeVectorMath',operation='ADD',i={0:g,1:(F('sx',3.7),F('sy',1.9),0)}).outputs[0],F('pf',1.35),3,.5),.5),15.); mid=m.math('MULTIPLY',m.math('SUBTRACT',m.noise(g,4.2,3,.55),.5),4.5); hmm=m.math('ADD',m.math('ADD',big,mid),m.math('ADD',m.math('MULTIPLY',h,1.6),m.math('MULTIPLY',w,.7)))
    L0=F('lvl',2.6); wob=m.math('ADD',m.math('MULTIPLY',m.math('SUBTRACT',m.noise(g,2.3,3,.6),.5),.34),m.math('MULTIPLY',m.math('SUBTRACT',n2,.5),.05))
    for yr in ROWS: d=m.math('ADD',m.math('ABSOLUTE',m.math('SUBTRACT',y,yr)),wob); L0=m.math('SUBTRACT',L0,m.math('MULTIPLY',m.math('SUBTRACT',1.,m.ss(d,BAND-.05,BAND+.07)),F('dry',7.)))
    if PORT: L0=m.math('SUBTRACT',L0,m.math('MULTIPLY',m.math('SUBTRACT',1.,m.ss(m.math('ADD',m.math('ABSOLUTE',m.math('ADD',y,.60)),wob),.44,.56)),5.))
    if not PORT: L0=m.math('SUBTRACT',L0,m.math('MULTIPLY',m.math('MULTIPLY',m.math('SUBTRACT',1.,m.ss(m.math('ADD',x,m.math('ADD',wob,m.math('MULTIPLY',m.math('SUBTRACT',m.noise(g,1.7,4,.65),.5),.8))),-.34,-.20)),m.math('SUBTRACT',1.,m.ss(m.math('ADD',y,wob),-.06,.02))),5.))   # the list stands here
    depth=m.math('SUBTRACT',L0,hmm); water=m.ss(depth,-.15,.45); damp=m.ss(depth,-3.4,.1)
    dirt=m.ss(m.noise(g,.9,5,.62),.46,.66); c=m.mix(m.math('MULTIPLY',dirt,.45),c,(.035,.031,.028)); col=m.mix(w,c,m.mix(m.math('MULTIPLY',n1,.35),(.72,.71,.68),(.50,.49,.47))); col=m.mix(m.math('ADD',m.math('MULTIPLY',damp,.42),m.math('MULTIPLY',water,.35)),col,(.004,.004,.0045))
    r=m.mixf(w,m.math('MULTIPLY',ro,.80),.44); r=m.mixf(damp,r,m.math('MULTIPLY',r,.46)); r=m.mixf(water,r,.025); nm=m.n('ShaderNodeNormalMap',i={'Strength':m.mixf(w,1.15,.80),'Color':nt}).outputs[0]
    rip=m.n('ShaderNodeBump',i={'Strength':F('rip',.045),'Distance':.01,'Height':m.math('ADD',m.noise(g,13,2,.45),m.math('MULTIPLY',m.noise(g,38,2,.5),.25))}).outputs[0]; N=m.n('ShaderNodeMix',data_type='VECTOR',i={0:water,4:nm,5:rip}).outputs[1]; m.water=water
    m.set(Base_Color=col,Roughness=r,Normal=N,Specular_IOR_Level=m.mixf(water,.5,.40)); return m
gm=wet(); g0=mesh('floor',[(X0-.6,Y0-.8,0),(X1+.6,Y0-.8,0),(X1+.6,Y1+.8,0),(X0-.6,Y1+.8,0)],[(0,1,2,3)],None,gm)
# ---------------------------------------------------------------- light: two low suns that rake the stones, a weak sky, lamps that stand in the water
def sun(n,az,el,e,col,ang): l=bpy.data.lights.new(n,'SUN'); l.energy=e; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new(n,l); sc.collection.objects.link(o); d=Vector((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el)))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
grp(sun('W',150.,17.,3.4,(.93,.965,1.),5.),'W'); grp(sun('R',18.,14.,4.2,RED,6.),'R')
KS=sun('KS',-108.,30.,3.2,(.90,.94,1.),8.); grp(KS,'K'); sky=area('K',(0,(Y0+Y1)/2+1.1,3.0),(5.5,5.),42.,(.88,.93,1.),(0,(Y0+Y1)/2,0)); grp(sky,'K')
def mirror(yg,h): return yg+h*math.tan(TH)                       # a lamp hung here is met by the eye in the water at yg
LH=2.2
for k,yg in enumerate([1.470,-.965] if not PORT else [2.14,-2.15]):
    for j in range(5):
        q=emis(f'lp{k}{j}',(1,.010,.004),9.,True); bpy.ops.mesh.primitive_circle_add(vertices=64,radius=.105 if not PORT else .066,fill_type='NGON',location=((j-2)*(.32 if not PORT else .17),mirror(yg,LH),LH)); o=bpy.context.object; o.name=f'lp{k}{j}'; o.data.materials.append(q.m); o.visible_diffuse=False; grp(o,'L')
for yg in([.972,.524,.075,-.47] if not PORT else [1.48,.77,.057,-1.16,-1.56]):
    q=emis('tube',(.93,.965,1.),7. if yg in(-.47,-1.56) else 9.); TW=.045 if yg in(-.47,-1.56) else (.012 if not PORT else .008); o=mesh('tube',[(-2,mirror(yg,LH)-TW,LH),(2,mirror(yg,LH)-TW,LH),(2,mirror(yg,LH)+TW,LH),(-2,mirror(yg,LH)+TW,LH)],[(0,1,2,3)],None,q); o.visible_diffuse=False; grp(o,'L')
sc.world.lightgroup=''
# ---------------------------------------------------------------- cards: heavy board, a little warped, so that one corner stands off the ground
NX,NY=60,84; u=np.linspace(-1,1,NX); v=np.linspace(-1,1,NY)
def card(i,x,y,rot,mat):
    U,V=np.meshgrid(u,v,indexing='ij'); rg=np.random.default_rng(40+i); a=rg.uniform(.5,1.,4)*[.0055,.0035,.0045,.004]; Z=.0016+a[0]*np.clip(U,0,1)**2*np.clip(V,0,1)**2*1.6+a[1]*np.clip(-U,0,1)**3+a[2]*np.clip(-V,0,1)**3*np.clip(U,0,1)
    # rounded corners: pull the grid in
    R=.016; px,py=U*CW/2,V*CH/2; ex=np.maximum(np.abs(px)-(CW/2-R),0); ey=np.maximum(np.abs(py)-(CH/2-R),0); L=np.maximum(np.hypot(ex,ey),1e-9); k=np.minimum(1.,R/L); px=np.sign(px)*(np.minimum(np.abs(px),CW/2-R)+ex*k); py=np.sign(py)*(np.minimum(np.abs(py),CH/2-R)+ey*k)
    P_=np.stack([px,py,Z],-1).reshape(-1,3); ii,jj=np.meshgrid(np.arange(NX-1),np.arange(NY-1),indexing='ij'); f=np.stack([ii*NY+jj,(ii+1)*NY+jj,(ii+1)*NY+jj+1,ii*NY+jj+1],-1).reshape(-1,4); o=mesh(f'card{i}',P_,f,None,mat,(x,y,0)); o.rotation_euler=(0,0,rot); md=o.modifiers.new('t','SOLIDIFY'); md.thickness=.0014; md.offset=-1; return o
nc=M('cardn'); nc.set(Base_Color=(.4,.4,.4),Roughness=.35); cs_=Sw(nc.m)
def foil():
    """silver ink that is rubbed off: fine stripes of the screen, dull, with a few marks"""
    m=M('foil'); g=m.n('ShaderNodeTexCoord').outputs['Object']; q=m.n('ShaderNodeSeparateXYZ',i={0:g}).outputs; uv=m.n('ShaderNodeVectorMath',operation='SCALE',i={0:g,'Scale':5.}).outputs[0]
    def bx(n): t=m.tex(img(n,True),uv); t.projection='BOX'; t.projection_blend=.3; return t.outputs[0]
    S1,C=bx('met_s.png'),bx('met_c.png'); d=m.math('FRACT',m.math('MULTIPLY',m.math('ADD',q[0],m.math('MULTIPLY',q[1],.45)),26.)); st=m.math('GREATER_THAN',d,.5); n=m.noise(g,30,4,.6); sp=m.n('ShaderNodeTexVoronoi',i={'Vector':g,'Scale':900.}).outputs[1]; sp=m.n('ShaderNodeSeparateColor',i={0:sp}).outputs[0]
    c=m.mix(st,(.44,.45,.47),(.30,.31,.33)); c=m.mix(m.math('MULTIPLY',m.ss(n,.5,.75),.25),c,(.30,.30,.31)); r=m.math('ADD',m.math('ADD',.19,m.math('MULTIPLY',st,.09)),m.math('ADD',m.math('MULTIPLY',S1,.16),m.math('MULTIPLY',sp,.12)))
    b=m.n('ShaderNodeBump',i={'Strength':.7,'Distance':.0002,'Height':m.math('ADD',m.math('MULTIPLY',C,-.6),m.math('ADD',m.math('MULTIPLY',sp,.25),m.math('MULTIPLY',m.noise(g,16,3,.6),1.2)))}).outputs[0]; m.set(Base_Color=c,Metallic=.92,Roughness=r,Normal=b); return m
fm=foil(); CD=[card(i,x,y,r,nc) for i,(x,y,r) in enumerate(CARD)]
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
    for o in allm: o.visible_camera=(vis is None or o in vis) and not o.name.startswith(('lp','tube')); o.hide_render=o in hide
hid=WH+CO; W=int(round((X1-X0)*PPM)); H=int(round((Y1-Y0)*CT*PPM)); J=dict(tilt=F('tilt',20.),strip=[X0,X1,Y0,Y1],rows=ROWS,cards=CARD,card=[CW,CH],kr=KR,ppm=PPM); sc.render.use_persistent_data=True
def crop(x0,x1,y0,y1): return[max(0,int((x0-X0)*PPM)),max(0,int((Y1-y1)*CT*PPM)),min(W,int((x1-X0)*PPM)),min(H,int((Y1-y0)*CT*PPM))]
aim(CX,CY,X1-X0,0,W,H); bx=[min(c_[0] for c_ in CARD)-.21,max(c_[0] for c_ in CARD)+.21,min(c_[1] for c_ in CARD)-.255,max(c_[1] for c_ in CARD)+.255]; cc_=crop(*bx); J['ccrop']=[q/s for q,s in zip(cc_,(W,H,W,H))]; J['pcrop']=[q/s for q,s in zip(crop(X0,X1,-.02,Y1),(W,H,W,H))]
if 'real' in what: show(None,CO); cs_.real(); sw.real(); emp.matrix_world=Matrix.Translation((.25,ROWS[1] if ROWS else 1.,0))@Mt; [o.data.materials.__setitem__(0,fm.m) for o in CD]; passes(O+'_real.exr',W,H,S); [o.data.materials.__setitem__(0,nc.m) for o in CD]; emp.matrix_world=Mt; sw.black()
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
        sw.white(); passes(O+'_tw.exr',w,h_,S,cr); sw.gloss(.50); passes(O+'_tg.exr',w,h_,S,cr); sw.gloss(.20); passes(O+'_th.exr',w,h_,S,cr); sw.black()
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
