# the bonus counter: enamelled box, three rows of number wheels, a knob
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(9,4,6,6,16)); ST=E('SP_ST','art')
R_,DW,DP_=4.6,4.3,4.62; ROW=[(15.5,4,'Indbetal','kr.'),(0.,5,'Omsæt','kr.'),(-15.5,4,'Modtag','kr. i bonus')]; X1=17.   # right end of the wheels
def enam(name,col,rough=.10):
    t=NT(name); o=t.n('NewGeometry').outputs['Position']; d=t.sep(t.img('glass_dirt.png',t.map(o,(1/58.,1,1/58.),(.21,0,.37),(-math.pi/2,0,0)),'Non-Color').outputs[0]); n=t.noise(o,.10,3.); f=t.noise(o,2.6,5.,.7); g=t.noise(o,.8,4.,.6); q=t.noise(o,.45,2.); ch=t.ramp(t.noise(o,.62,6.,.72),.735,.745); return t.p(Base_Color=t.mix(ch,t.mix(t.M('MULTIPLY',d[1],.10),t.mix(t.ramp(n,.3,.7,0,.35),col,tuple(c*.72 for c in col)),(.30,.29,.28)),(.05,.045,.04)),Roughness=t.ramp(g,.4,.75,rough,rough+.16),Coat_Weight=t.M('SUBTRACT',1.,ch),Coat_Roughness=t.M('ADD',.018,t.M('MULTIPLY',d[0],.30)),Normal=t.bump(ch,.02,1.,t.bump(f,.004,.6,t.bump(q,.05,.35,t.bump(n,.25,.25))))).m
blue=enam('en',(.010,.075,.52)); chr_=m_chrome('chr',.05,(.88,.885,.90),.008); alu=m_brushed('al',uvm=((1/60.,1/18.5,1),(.5,.2,0)),rough=.22,an=.5); dk=m_plastic('dk',(.010,.010,.012),.45); wh=m_plastic('wh',(.80,.77,.69),.3,.4); wood=m_teak('tk',1.)
def wheel(yel):
    t=NT('wh'+str(yel)); 
    if ST=='art': x=t.xyz(t.uv()); c=t.img('digits.png',t.comb(x[0],x[1])).outputs[0]; c=t.mix(1.,c,(1.,.60,.03),'MULTIPLY') if yel else c; return t.p(Base_Color=c,Roughness=.38,Coat_Weight=.3,Coat_Roughness=.2).m
    v=.8 if ST=='white' else 0.; return t.p(Base_Color=(v,v,v),Roughness=.5 if ST=='white' else .38,Specular_IOR_Level=0. if ST=='white' else .5,Coat_Weight=0. if ST=='white' else .3,Coat_Roughness=.2).m
WM=[wheel(0),wheel(1)]; VAL=['1000','10000','1000']; cut=[]
PX=7.; panel=slab('pn',rr(92,54,5.,20),2.2,.9,y=0,mat=blue,seg=6); 
for ri,(z,n,a,b) in enumerate(ROW):
    w_=n*DP_+1.6; cx=X1-n*DP_/2; cut.append(slab('cw',rr(w_,7.6,1.1,10),12,0,y=6,mat=blue).__class__ and C.object); cut[-1].location=(cx,cut[-1].location.y,z)
    c=sweep('fr',rrpath(w_+2.6,10.2,2.2,14),[(0,.3),(0,-.55),(.08,-.75),(.24,-.86),(.55,-.86),(1.15,-.35),(1.28,-.1),(1.30,1.6)],chr_,40); c.location=(cx,-2.2,z)
    for i in range(n):
        x=X1-(n-1-i+.5)*DP_; bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); N=120; v=[]; dg=int(VAL[ri][i])
        for k in range(N+1): t_=2*math.pi*k/N; v.append((bm.verts.new((x-DW/2,-math.cos(t_)*R_,math.sin(t_)*R_)),bm.verts.new((x+DW/2,-math.cos(t_)*R_,math.sin(t_)*R_)),k/N))
        for p,q in zip(v,v[1:]):
            f=bm.faces.new((p[0],p[1],q[1],q[0]))
            for l,u in zip(f.loops,((0,p[2]),(1,p[2]),(1,q[2]),(0,q[2]))): l[uvl].uv=(u[0],u[1]+(dg+.5)/10.)
        me=D.meshes.new('wl'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('wl',me)); o.location=(0,R_+.15,z); me.materials.append(WM[1 if ri==2 else 0]); smooth(o,60)
        for s in (-1,1): r=lathe('wr',[(R_-.8,-.05),(R_+.03,-.05),(R_+.05,.02),(R_+.03,.09),(R_-.8,.09)],96,(0,0,0),'X',dk,40,close=True); r.location=(x+s*(DW/2+.06),R_+.15,z)
    for tx,xx,al in ((a,-34.,'LEFT'),): t=text('tx',tx,4.6,.10,'albert-800.ttf',al,wh,.03); t.location=(xx,-2.25,z)
    t=text('kr',b.replace(' i ','\ni ') if ri==2 else b,3.2,.10,'albert-800.ttf','LEFT',wh,.03); t.location=(X1+3.4,-2.25,z+(1.6 if ri==2 else 0))
panel.location.x+=PX; boolean(panel,cut); ln=sweep('ln',rrpath(87.4,49.4,3.4,20),[(0,.02),(0,-.05),(.30,-.05),(.30,.02)],wh,40); ln.location=(PX,-2.2,0); lamp('in',(6,-.6,30),(1,.9,.75),0)
for z,n,_,_ in ROW:
    cx=X1-n*DP_/2; lamp('il',(cx,.35,z+3.4),(1.,.86,.66),190,kind='AREA',size=(n*DP_,.5),tgt=(cx,3.,z-1.5),spread=160)
for sx in (-1,1):
    for sz in (-1,1): q=lathe('sc',[(0,.16),(.5,.17),(.85,.1),(.95,0),(.95,-.1)],32,(0,0,0),'Y',chr_,40); c=box('c',(1.6,.3,.12),(0,-.18,0)); boolean(q,c); q.rotation_euler=(0,sx*.7+sz,0); q.location=(PX+sx*42.4,-2.2,sz*23.4)
# the knob: fluted, spun top; its turn is the one thing that repeats every fifteen degrees
KA=E('SP_KA',0.); FL=24; pts=[]
for i in range(FL*8): a=2*math.pi*i/(FL*8); f=.5+.5*math.cos(a*FL); pts.append(((6.1-.34*(1-f)**2.2)*math.cos(a+math.radians(KA)),(6.1-.34*(1-f)**2.2)*math.sin(a+math.radians(KA))))
kn=slab('kn',pts,4.4,.22,y=-2.9,mat=m_chrome('kn',.16,(.80,.56,.24),.004,2.),seg=3,ang=22); kt=lathe('kt',[(0,.30),(4.6,.30),(4.9,.22),(5.05,0),(5.05,-.2)],96,(0,0,0),'Y',None,30); top_=NT('kt'); o_=top_.xyz(top_.obj()); an_=top_.n('Tangent',direction_type='RADIAL',axis='Y'); rn=top_.M('SQRT',top_.M('ADD',top_.M('MULTIPLY',o_[0],o_[0]),top_.M('MULTIPLY',o_[2],o_[2]))); nn_=top_.noise(top_.comb(rn,0,0),22.,2.); kt.data.materials.append(top_.p(Base_Color=(.84,.62,.30),Metallic=1.,Roughness=top_.ramp(nn_,.3,.7,.20,.32),Anisotropic=.8,Tangent=an_.outputs[0],Normal=top_.bump(nn_,.002)).m); KP=(38.5,-2.2,1.5); kn.location=(kn.location.x+KP[0],kn.location.y,kn.location.z+KP[2]); kt.location=(KP[0],-7.25,KP[2]); sk=lathe('ks',[(5.6,-.1),(6.6,-.1),(7.0,.05),(7.1,.35),(6.9,.62),(6.4,.72),(5.6,.72)],96,(0,0,0),'Y',chr_,40); sk.location=(KP[0],-2.2,KP[2])
for i in range(10):   # the dial: a hundred at seven o'clock, a thousand at five
    a=math.radians(240-i*300/9.); b=box('tk',(.26,.10,1.05 if i in(0,9) else .8),(KP[0]+math.cos(a)*8.35,-2.24,KP[2]+math.sin(a)*8.35),0,1,wh); b.rotation_euler=(0,math.pi/2-a,0)
    t=text('dn',str((i+1)*100) if i<9 else '1.000',1.55,.10,'albert-800.ttf','CENTER',wh,.02); t.location=(KP[0]+math.cos(a)*(10.75 if i in(2,3,6,7) else 10.5),-2.25,KP[2]+math.sin(a)*10.35-.55)
# the frame of the machine around it
box_=slab('bg',rr(300,460 if E('SP_V',0) else 200,2,4),3,.2,y=3.2,mat=wood); hc=slab('hc',rr(80,46,3,8),12,0,y=8,mat=wood); hc.location.x+=6; boolean(box_,[hc]); boxuv(box_); box('in',(100,1,60),(4,16,0),mat=dk)
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
for i in range(5): x=118+(i-2)*25; z=37+3*math.cos((i-2)*.7); sphere('pd',4.6,(x,-150,z),emat(f'p{i}',COLS[i],7.),40,20); lamp('pp',(x,-150,z),COLS[i],15000,r=5)
lamp('key',(-34,-58,62),(1.,.80,.58),E('SP_KEY',21000),kind='AREA',size=(26,12),tgt=(2,0,-2),spread=130); lamp('rim',(110,-40,36),(.40,.62,1.),26000,kind='AREA',size=(20,70),tgt=(10,0,0)); lamp('low',(0,-80,-90),(1.,.45,.16),9000,kind='AREA',size=(120,20),tgt=(0,0,-10))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.034,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
cam=camera((-34,-146,10),(6.5,0,-15.),43,E('SP_N',3.0),(4,-1.,0),54.,9,1.,.3) if E('SP_V',0) else camera((-62,-136,9),(-15.5,0,0.),62,E('SP_N',3.4),(4,-1.,0),54.,9,1.,.3)
if E('SP_KNOB',0):   # only the knob, six positions of one flute
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=C.scene; C.view_layer.update(); v=[wc(sc,cam,o.matrix_world@Vector(c)) for o in (kn,kt,sk) for c in o.bound_box]; x0,x1,y0,y1=min(p.x for p in v),max(p.x for p in v),min(p.y for p in v),max(p.y for p in v); mx,my=(x1-x0)*.10,(y1-y0)*.10; r=[max(0,x0-mx),max(0,y0-my),min(1,x1+mx),min(1,y1+my)]; W_,H_2=sc.render.resolution_x*sc.render.resolution_percentage/100,sc.render.resolution_y*sc.render.resolution_percentage/100; r=[round(r[0]*W_)/W_,round(r[1]*H_2)/H_2,round(r[2]*W_)/W_,round(r[3]*H_2)/H_2]
    sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x,sc.render.border_min_y,sc.render.border_max_x,sc.render.border_max_y=r; os.makedirs(FO+'/'+E('SP_TAG','knob'),exist_ok=True); json.dump(dict(r=r),open(FO+'/'+E('SP_TAG','knob')+'/knob.json','w'))
    for i in range(6): kn.rotation_euler=(0,math.radians(-i*2.5),0); shoot(FO+'/'+E('SP_TAG','knob')+f'/{i}',None,E('SP_X',0.))
else: shoot(FO+'/'+E('SP_TAG','count'),None,E('SP_X',0.))
