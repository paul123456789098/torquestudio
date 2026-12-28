import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',96),W,H,E('SP_PC',50)); P=build(rows=(0.,8.6,17.2)); bpy.context.view_layer.update()
for g in ('g0','g1','g2','g3','g4','back','key','hall'): C.view_layer.lightgroups.add(name=g)
# --- the pillar it hangs on: cobalt glazed tiles, hand made, every one tilted a little
PIL,cob,steel=pillar(); q=boxq; wood=m_teak('pan',.6,(1/140.,1/36.))
# --- the hall behind: long room, two rows of machines, five coloured lamps over and over
Z0,Z1=-142.,176.; YB=1180.; XL,XR=-470.,300.
def flo():
    t=NT('flo'); u=t.uv(); ch=t.n('TexChecker',{'Vector':u,'Scale':1/30.,'Color1':(.40,.37,.32),'Color2':(.016,.018,.026)}); n=t.noise(u,.02,5.,.6); n2=t.noise(u,.5,4.); return t.p(Base_Color=ch.outputs[0],Roughness=t.ramp(n,.35,.7,.10,.32),Coat_Weight=.4,Coat_Roughness=.08,Normal=t.bump(n2,.02,.4,t.bump(n,1.2,.12))).m
q('floor',(XR-XL,YB+300,4),((XL+XR)/2,YB/2-100,Z0-2),flo()); q('ceil',(XR-XL,YB+300,4),((XL+XR)/2,YB/2-100,Z1+2),m_plastic('cl',(.018,.022,.04),.6)); q('wl',(6,YB+300,Z1-Z0),(XL-3,YB/2-100,(Z0+Z1)/2),wood); q('wr',(6,YB,Z1-Z0),(XR+3,YB/2,(Z0+Z1)/2),wood); q('wb',(XR-XL,6,Z1-Z0),((XL+XR)/2,YB+3,(Z0+Z1)/2),cob)
q('dado',(3,YB+300,92),(XL+1.5,YB/2-100,Z0+46),cob); q('rail',(5,YB+300,4.5),(XL+3,YB/2-100,Z0+94),wood,1.)
for i in range(9): q('beam',(XR-XL,15,20),((XL+XR)/2,60+i*132,Z1-10),wood,1.)
keep=[o for k in P for o in P[k] if o.type=='MESH' and k!='bg']; cp=[]
for o in keep: n=o.copy(); n.data=o.data.copy(); link(n); cp.append(n)
far=join(cp,'far'); far.location=(0,0,-5000)
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.4 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
gm=[emat(f'e{i}',COLS[i],7.) for i in range(5)]; km=[emat('k0',(.5,.85,1),2.5),emat('k1',(1,.35,.06),2.8),emat('k2',(1,.6,.08),3.)]
pl=[]; 
for i in range(9):
    t=NT(f'pg{i}'); a=t.img(AS+f'/art/g{i}.jpg',t.uv()); pl.append(t.p(Base_Color=(.01,.01,.01),Roughness=.05,Emission_Color=t.mix(1.,a.outputs[0],(1,.84,.62),'MULTIPLY'),Emission_Strength=2.6).m)
def unit(i,x,y,ang,k=1.):
    R=Matrix.Translation((x,y,0))@Matrix.Rotation(ang,4,'Z'); o=dup(far); o.location=(0,0,0); o.matrix_world=R; o.lightgroup='hall'
    gi=0
    for s in o.material_slots:
        n=s.material.name.split('.')[0]
        if n.startswith('f_gl'): s.link='OBJECT'; s.material=gm[int(n[4])]
        elif n.startswith('f_cap'): s.link='OBJECT'; s.material=km[0 if int(n[5])<3 else int(n[5])-2]
    me=D.meshes.new('gl'); me.from_pydata([(-36.4,-19.25,-12.6),(36.4,-19.25,-12.6),(36.4,-19.25,26.6),(-36.4,-19.25,26.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    g=link(D.objects.new('gl',me)); me.materials.append(pl[i%9]); g.matrix_world=R; g.lightgroup='hall'
    lamp('uf',R@Vector((0,-55,6)),((1,.82,.6),(.6,.8,1),(1,.62,.4))[i%3],26000*k,r=16,grp='hall')
for i in range(8): unit(i,XL+1,120+i*132,math.pi/2)
for i in range(5): unit(i+3,-330+i*132,YB-1,0.)
def stool(x,y,m):
    z=Z0; cyl('s',18,7,(x,y,z+74),bev=2.6,v=48,mat=m); cyl('sr',18.6,1.6,(x,y,z+70.6),bev=.4,v=48,mat=steel); cyl('sp',2.4,68,(x,y,z+36),v=24,mat=steel); cyl('sf',20,2,(x,y,z+1),bev=.6,v=48,mat=steel)
red=m_plastic('red',(.42,.016,.010),.32,.4); blu=m_plastic('blu',(.010,.05,.30),.32,.4)
for i in range(8): stool(XL+88,120+i*132,red if i%2 else blu)
# pendants: rows of the five lamps
rr_=random.Random(4)
for r in range(4):
    for i in range(5):
        x=-395+i*86; y=250+r*235; z=Z1-62-rr_.uniform(0,5); s=sphere('pd',11.5,(x,y,z),emat(f'pd{r}{i}',COLS[i],5.5),40,20); s.lightgroup='hall'; cyl('pc',.35,Z1-z-11,(x,y,(Z1+z+11)/2),v=8,mat=steel); cyl('ph',3.4,5,(x,y,z+12.6),v=32,bev=.6,mat=steel); lamp('pp',(x,y,z),COLS[i],52000,r=12,grp='hall')
# the light on set: a cool edge from the hall side, a wide warm lift from above, a dark flag in front
lamp('rim',(-235,-40,52),(.42,.62,1.),70000,grp='hall',kind='AREA',size=(50,150),tgt=(-20,-10,4)); lamp('top',(10,-150,165),(1.,.80,.60),95000,grp='hall',kind='AREA',size=(170,26),tgt=(0,-18,-4)); lamp('hair',(-6,-34,112),(1.,.78,.55),9000,grp='hall',kind='AREA',size=(84,7),tgt=(0,-9,29),spread=95); lamp('sid',(210,-120,10),(1.,.42,.16),30000,grp='hall',kind='AREA',size=(40,150),tgt=(30,-10,0))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.035,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35; w.lightgroup='hall'
camera((-46,-190,12),(-2.5,-12,-20.),57,2.4,(4,-22,2),54.,9,1.,.3) if E('SP_V',0) else camera((-66,-160,8),(-22.5,-12,1.),57,2.2,(4,-22,2),54.,9,1.,.3)
LAY=E('SP_L','all'); near=[o for k in P for o in P[k]]+[o for o in D.objects if o.name.startswith(('pil','edge'))]; ns=set(near)
def cv(o,v):
    if o.type in('MESH','CURVE'): o.visible_camera=v
if LAY=='m':
    for o in D.objects:
        if o not in ns: cv(o,False)
    C.scene.render.film_transparent=True
if LAY=='h':
    for o in near: cv(o,False)
    C.scene.camera.data.dof.use_dof=False
tag=E('SP_TAG','hero'); shoot(FO+'/'+tag,['g0','g1','g2','g3','g4','back','key','hall'] if E('SP_G',0) else None,E('SP_X',0.))
if E('SP_CROP',0): sc=C.scene; sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.resolution_percentage=100; b=[float(v) for v in E('SP_B','.45,.1,.95,.55').split(',')]; sc.render.border_min_x,sc.render.border_min_y,sc.render.border_max_x,sc.render.border_max_y=b; shoot(FO+'/'+tag+'_c',None,E('SP_X',0.))
