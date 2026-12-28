# a phone on the counter by the window while two days go by: only the sun moves
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',96),W,H,E('SP_PC',50),bounces=(7,4,4,6,12)); C.scene.cycles.sample_clamp_indirect=4.
src=open(AS+'/phone.py').read(); src=src[src.index("ti=M('ti')"):]; src=src[:src.index("finish(")] if "finish(" in src else src; g={k:v for k,v in globals().items()}; exec(compile(src,'phone','exec'),g); body=[o for k in g['P'] for o in g['P'][k]]
gl=NT('scr'); d=gl.sep(gl.img('glass_dirt.png',gl.map(gl.obj(),(1/60.,1,1/60.)),'Non-Color').outputs[0]); scr=gl.p(Base_Color=(.0035,.0035,.004),Roughness=gl.M('ADD',.03,gl.M('MULTIPLY',d[0],.22)),Coat_Weight=1.,Coat_Roughness=.02,Emission_Color=(1,1,1),Emission_Strength=E('SP_SE',0.)).m
def m_titan():
    t=NT('ti'); o=t.obj(); n=t.noise(o,.35,4.,.6); f=t.noise(o,26.,3.); return t.p(Base_Color=t.mix(t.ramp(n,.3,.75,0,.4),(.43,.41,.385),(.33,.315,.30)),Metallic=1.,Roughness=t.M('ADD',.27,t.M('ADD',t.M('MULTIPLY',f,.06),t.M('MULTIPLY',n,.07))),Normal=t.bump(f,.004,.5)).m
mm={'ti':m_titan(),'gb':m_plastic('gb',(.05,.05,.06),.35,.3),'front':m_plastic('fr',(.004,.004,.005),.06,1.),'screen':scr,'black':m_plastic('bl',(.003,.003,.003),.10,1.),'lensg':m_plastic('ln',(.01,.01,.02),.05,1.),'chrome':m_chrome('c1'),'line':m_plastic('li',(.17,.165,.16),.5)}
for o in body:
    for s in o.material_slots: n=s.material.name.split('.')[0]; s.link='OBJECT'; s.material=mm.get(n,mm['black'])
k=.279; e=link(D.objects.new('phone',None)); 
for o in body: o.parent=e
e.scale=(k,k,k); TILT=-15.; YAW=9.; e.rotation_euler=(math.radians(TILT),0,math.radians(YAW)); e.location=(0,0,9.05)
C.view_layer.update()
wood=m_teak('ctop',1.05,(1/64.,1/16.)); top=box('top',(260,72,4),(0,12,-2),.5,4,wood); boxuv(top)
st=box('st',(10.4,6.4,2.2),(0,1.5,1.1),.35,4,m_teak('blk',.75,(1/40.,1/10.))); bl=box('sl',(9.,1.25,3.),(0,.15,2.2),0,1); bl.rotation_euler=(math.radians(TILT),0,0); boolean(st,[bl]); boxuv(st); st.rotation_euler=(0,0,math.radians(YAW))
def plaster():
    t=NT('pls'); o=t.n('NewGeometry').outputs['Position']; n=t.noise(o,.03,5.,.6); f=t.noise(o,.9,6.,.65); return t.p(Base_Color=t.mix(t.ramp(n,.3,.7),(.50,.53,.57),(.40,.44,.50)),Roughness=.7,Normal=t.bump(f,.16,.6,t.bump(n,1.4,.3))).m
pw=plaster(); box('wall',(483,4,400),(88.5,50,60),mat=pw); box('ceil',(483,700,4),(88.5,-150,232),mat=pw); box('wr',(4,700,400),(330,-150,60),mat=pw); box('wf',(483,4,400),(88.5,-420,60),mat=m_plastic('wf',(.05,.05,.07),.7)); box('flr',(483,700,4),(88.5,-150,-92),mat=m_plastic('fl',(.09,.06,.04),.5))
# the window wall on the left with six panes
X=-150.; y0,y1,z0,z1=-104.,66.,12.,196.; 
for (sy,sz,cy,cz) in ((500,104,-150,-40),(500,60,-150,226),(320,z1-z0,y0-160,(z0+z1)/2),(60,z1-z0,y1+30,(z0+z1)/2)): box('ww',(6,sy,sz),(X-3,cy,cz),mat=pw)
wh=m_plastic('wh',(.66,.65,.62),.35,.3)
for i in range(1,3): box('mv',(5,4.4,z1-z0),(X,y0+(y1-y0)*i/3,(z0+z1)/2),.6,3,wh)
for i in range(1,3): box('mh',(5,y1-y0,4.4),(X,(y0+y1)/2,z0+(z1-z0)*i/3),.6,3,wh)
# leaves in a pot on the sill, out of frame: their shade crosses the wall
rl=random.Random(7); leaf=m_plastic('lf',(.03,.10,.02),.4)
for i in range(26):
    bm=bmesh.new(); L_=rl.uniform(12,24); n=9; A=[]; B=[]
    for j in range(n+1): t=j/n; w_=math.sin(math.pi*t**.8)*L_*.17; zz=-(t**2)*L_*.35; A.append(bm.verts.new((L_*t,-w_,zz))); B.append(bm.verts.new((L_*t,w_,zz)))
    for j in range(n): 
        try: bm.faces.new((A[j],A[j+1],B[j+1],B[j]))
        except ValueError: pass
    me=D.meshes.new('lf'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('lf',me)); me.materials.append(leaf); o.location=(X+16+rl.uniform(-4,8),rl.uniform(-8,26),z0+rl.uniform(20,86)); o.rotation_euler=(rl.uniform(-.6,.6),rl.uniform(-1.2,.5),rl.uniform(0,6.28))
# coffee
por=m_plastic('por',(.80,.79,.76),.12,.8); cx,cy_=-15.5,9.
cu=lathe('cup',[(0,.4),(2.0,.4),(2.3,.0),(2.7,.0),(2.9,.5),(3.7,2.4),(4.15,5.0),(4.25,6.9),(4.18,7.05),(4.02,6.95),(3.9,5.0),(3.45,2.6),(2.6,.9),(0,.75)],96,(0,0,0),'Z',por,60); cu.location=(cx,cy_,1.0); cf=NT('cof'); cof=cf.p(Base_Color=(.018,.007,.003),Roughness=.03,Coat_Weight=1.,Normal=cf.bump(cf.noise(cf.n('NewGeometry').outputs['Position'],.8,2.),.02,.3)).m; c_=lathe('cf',[(0,0),(3.7,0),(3.98,.10)],72,(0,0,0),'Z',cof,60); c_.location=(cx,cy_,6.7)
sa=lathe('sau',[(0,.3),(2.6,.3),(3.0,.0),(3.6,.0),(4.4,.45),(7.0,1.45),(7.3,1.6),(7.15,1.75),(4.4,.85),(2.9,.62),(0,.62)],96,(0,0,0),'Z',por,60); sa.location=(cx,cy_,.0)
h_=[(cx-4.0,cy_-.4,6.4),(cx-5.6,cy_-.9,6.7),(cx-6.9,cy_-1.3,5.5),(cx-6.5,cy_-1.2,3.8),(cx-4.9,cy_-.7,2.9),(cx-3.6,cy_-.3,3.0)]; tube('hd',h_,.42,por,8,True)
# a real teaspoon: one pressed sheet, deep bowl, narrow neck, flared handle, lying on the saucer with the handle over the rim
def spoon(name,P0,P1,z0,z1,mat,L=13.4,thk=.13):
    nS,nT=150,26; ax=Vector((P1[0]-P0[0],P1[1]-P0[1],0)).normalized(); sd=Vector((-ax.y,ax.x,0)); bm=bmesh.new(); V=[]
    def ss_(a,b,x): x=max(0,min(1,(x-a)/(b-a))); return x*x*(3-2*x)
    def wid(s):
        bw=1.52*math.sqrt(max(0.,1-((s-.152)/.152)**2))**.86 if s<.304 else 0.; nk=.235+.50*ss_(.42,.90,s)+.0*s; b=ss_(.20,.36,s); q=bw*(1-b)+nk*b if s<.36 else nk
        if s>.945: q*=math.sqrt(max(0.,1-((s-.945)/.055)**2))
        return max(q,.004)
    for i in range(nS+1):
        s=(i/nS); s=s if s>.02 else s; w=wid(s); d=.80*math.sin(math.pi*min(1.,s/.33))**.85*(1-ss_(.24,.36,s)); arch=.62*ss_(.20,.40,s)-.30*ss_(.45,.95,s)**1.4*1.0+.10*ss_(.9,1.,s); zc=z0+(z1-z0)*s+arch; row=[]
        for j in range(nT+1):
            t=-1+2*j/nT; t=math.copysign(abs(t)**.9,t); z=zc-d*(1-t*t)**1.05+(.055*(1-t*t) if s>.36 else 0.); p=Vector((P0[0],P0[1],0))+ax*(s*L)+sd*(w*t); row.append(bm.verts.new((p.x,p.y,z)))
        V.append(row)
    for a,b in zip(V,V[1:]):
        for j in range(nT): bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new(name); bm.to_mesh(me); bm.free(); o=link(D.objects.new(name,me)); me.materials.append(mat); m=o.modifiers.new('so','SOLIDIFY'); m.thickness=thk; m.offset=0.; b=o.modifiers.new('bv','BEVEL'); b.width=.05; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=.6; return smooth(o,60)
spoon('spoon',(cx-4.4,cy_-3.9),(cx+7.5,cy_-10.05),2.02,1.70,m_chrome('sp',.10,(.80,.79,.77),.006,.3))
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(0,0,0,1); bg.inputs[1].default_value=0.
M_=E('SP_M','sky'); T_=E('SP_TAG','table'); lampG=[]
def sun(t):
    az=math.radians(-46+82*t); el=math.radians(5+34*math.sin(math.pi*t)**.9); d=Vector((-math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el))); return d
camera((-21.5,-64,17.5),(-8.6,0,8.2),78,E('SP_N',2.4),(0,-2,9),54.,9,1.,.3)
def sky(p): lamp('sky',(X-6,(y0+y1)/2,(z0+z1)/2),(.62,.80,1.),p,kind='AREA',size=(y1-y0,z1-z0),tgt=(100,(y0+y1)/2,(z0+z1)/2-20))
if M_=='sky': sky(420000); shoot(FO+f'/{T_}_sky',None,E('SP_X',0.))
elif M_=='lamp':
    for i in range(5): x=-86+i*30; sphere('pd',5.2,(x,36-i*2,54+5*math.cos((i-2)*.7)),emat(f'p{i}',COLS[i],5.),40,20); lamp('pp',(x,36-i*2,54),COLS[i],2600,r=5)
    lamp('w',(60,-60,120),(1.,.70,.42),9000,kind='AREA',size=(60,60),tgt=(0,0,0)); shoot(FO+f'/{T_}_lamp',None,E('SP_X',0.))
elif M_=='scr': gl.b.inputs['Emission Strength'].default_value=1.; shoot(FO+f'/{T_}_scr',None,E('SP_X',0.))
else:
    l=D.lights.new('sun','SUN'); l.energy=E('SP_SUN',9.); l.angle=math.radians(.9); l.color=(1.,.95,.88); so=link(D.objects.new('sun',l)); N=E('SP_NS',60); import time; t0=time.time()
    for n in [int(v) for v in E('SP_I','').split(',')] if E('SP_I','') else range(N):
        p=FO+f'/{T_}/{n:02d}'; 
        if os.path.exists(p+'.jpg') or os.path.exists(p+'.exr'): continue
        if time.time()-t0>E('SP_LIM',1e9)-12.: raise Exception('more')
        os.makedirs(os.path.dirname(p),exist_ok=True); so.rotation_euler=(-sun((n+.5)/N)).to_track_quat('-Z','Y').to_euler(); shoot(p,None,E('SP_X',0.))
