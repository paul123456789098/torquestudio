# the week comes out of a printer: paper climbs over the platen, the head writes as you scroll
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(9,5,4,6,12)); ST=E('SP_ST','white'); LAY=E('SP_L','all'); PW=19.; X0=8.
def enam(name,col,rough=.12):
    t=NT(name); o=t.n('NewGeometry').outputs['Position']; n=t.noise(o,.10,3.); f=t.noise(o,2.6,5.,.7); g=t.noise(o,.8,4.,.6); return t.p(Base_Color=t.mix(t.ramp(n,.3,.7,0,.35),col,tuple(c*.78 for c in col)),Roughness=t.ramp(g,.4,.75,rough,rough+.16),Coat_Weight=1.,Coat_Roughness=t.ramp(g,.45,.8,.03,.15),Normal=t.bump(f,.006,.7,t.bump(n,.25,.25))).m
yel=enam('yl',(.90,.42,.006)); chr_=m_chrome('chr',.06,(.88,.885,.90),.006); rub=m_plastic('rub',(.012,.012,.013),.55); dk=m_plastic('dk',(.010,.010,.012),.5); alu=m_brushed('al',uvm=((1/60.,1/18.5,1),(.5,.2,0)),rough=.24,an=.5)
# paper: from the roll below, round the platen, up and gently back
RP=2.35; prof=[]
for i in range(22): a=math.radians(200-i*(200-8)/21.); prof.append((-math.sin(a)*(RP+.03) if False else -(RP+.03)*math.cos(math.radians(-100+i*(100+6)/21.)),(RP+.03)*math.sin(math.radians(-100+i*(100+6)/21.))))
y,z=prof[-1]; ang=math.radians(96.)
for i in range(150): 
    k=.0004+.0016*(i/150.)**1.6*(1 if i>36 else .2); ang-=k*.42*(-1); y+=-math.cos(ang)*.42*(-1); z+=math.sin(ang)*.42; prof.append((y,z))
S=[0]; 
for a,b in zip(prof,prof[1:]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
if LAY=='all' and E('SP_PF',1): json.dump(dict(prof=[(round(a,4),round(b,4),round(s,4)) for (a,b),s in zip(prof,S)],x0=X0,w=PW),open(FO+'/paper_prof.json','w'))
pm=NT('pap'); pos=pm.n('NewGeometry').outputs['Position']; fb=pm.noise(pos,9.,4.,.7); big=pm.noise(pm.map(pos,(.25,.25,.06)),1.,2.); v=.8 if ST!='black' else 0.
if ST=='black': pm.p(Base_Color=(0,0,0),Roughness=.55,Specular_IOR_Level=.35)
else: pm.p(Base_Color=(v,v,v),Roughness=.6,Specular_IOR_Level=.0)
nrm=pm.bump(fb,.004,.6,pm.bump(big,.35,.35)); pm.i(pm.b,'Normal',nrm)
if ST!='black': tl=pm.n('BsdfTranslucent',{'Color':(.8,.8,.8)}); ms=pm.n('MixShader',{0:.16,1:pm.b.outputs[0],2:tl.outputs[0]}); pm.i(pm.o,0,ms.outputs[0])
bm=bmesh.new(); V=[]; NX=10
for y,z in prof: V.append([bm.verts.new((X0-PW/2+PW*i/NX,y,z)) for i in range(NX+1)])
for a,b in zip(V,V[1:]):
    for i in range(NX): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
me=D.meshes.new('pap'); bm.to_mesh(me); bm.free(); pap=link(D.objects.new('pap',me)); me.materials.append(pm.m); smooth(pap,60)
near=[]
near.append(cyl('plat',RP,30,(X0,0,0),(0,math.pi/2,0),v=128,mat=rub)); 
for s in (-1,1): near.append(lathe('kn',[(0,-3.2),(2.7,-3.2),(2.95,-3.),(2.95,-.4),(2.7,-.2),(0,-.2)],96,(0,0,0),'X',m_chrome('knb',.2,(.6,.6,.6)),40)); near[-1].location=(X0+s*17.4+(3.4 if s>0 else 0),0,0)
# paper bail: a chrome rod with rubber rollers
bz,by=7.4,-RP-.95; near.append(cyl('bail',.28,27,(X0,by,bz),(0,math.pi/2,0),v=32,mat=chr_)); 
for x in (-6.2,0,6.2): near.append(cyl('ro',.62,2.6,(X0+x,by,bz),(0,math.pi/2,0),bev=.14,v=48,mat=rub))
for s in (-1,1): near.append(box('arm',(.5,1.2,8.8),(X0+s*13.7,by+.9,bz-3.7),.2,3,chr_))
# body in their yellow, with the slot the paper rises from
def ybox(n,size,loc,b=1.6,m=None): o=box(n,size,loc,b,8,m or yel); return o
near.append(ybox('fr',(64,9,16),(X0,-9.6,-9.2),2.2)); near.append(ybox('bk',(64,16,22),(X0,16.5,-5.5),2.6)); 
for s in (-1,1): near.append(ybox('sd',(9.,34,24),(X0+s*25.6,2.5,-6.5),2.4))
near.append(box('in',(44,20,1),(X0,2,-7.5),0,1,dk)); rail=cyl('rail',.42,42,(X0,-RP-2.9,-1.9),(0,math.pi/2,0),v=32,mat=chr_); near.append(rail)
nb=boxq('np',(15,.5,3.4),(X0-19.5,-14.25,-7.4),alu,.18); near.append(nb); tx=text('t1','Kampagner',2.0,.04,'albert-800.ttf',mat=m_plastic('ink',(.01,.02,.10),.3)); tx.location=(X0-19.5,-14.54,-7.5); near.append(tx)
near.append(cyl('led',.42,.6,(X0+22,-14.2,-7.4),(math.pi/2,0,0),bev=.12,v=32,mat=NT('ld').p(Base_Color=(.0,.3,.1),Emission_Color=(.1,1.,.45),Emission_Strength=9.,Roughness=.15).m))
# the head: rides the rail, its own layer
head=[box('hb',(4.2,3.4,3.6),(X0,-RP-2.6,-.9),.3,3,dk),box('hn',(1.5,1.1,2.0),(X0,-RP-.62,-.2),.15,3,m_chrome('hs',.25,(.55,.55,.56))),box('hr',(6.6,.10,1.5),(X0,-RP-.34,.0),0,1,m_plastic('rb',(.012,.013,.02),.7)),box('hc',(2.6,.2,2.2),(X0,-RP-4.32,-.9),.08,2,yel)]
for i in range(9): head.append(box('fin',(4.3,.16,3.0),(X0,-RP-1.35-i*.33,-.9),.04,1,m_chrome('hf',.3,(.25,.25,.26))))
floor=boxq('tb',(400,220,4),(0,0,-22),m_teak('tk',.9)); box('wl',(500,4,300),(0,95,60),mat=m_plastic('wl',(.012,.030,.12),.5))
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
for r in range(2):
    for i in range(5): x=-74+i*34+r*18; y=78-r*4; z=40+8*math.cos((i-2)*.7)-r*17; sphere('pd',3.4,(x,y,z),emat(f'pd{r}{i}',COLS[i],5.),40,20); lamp('pp',(x,y-4,z),COLS[i],2600,r=4)
lamp('key',(-62,-78,66),(1.,.86,.68),52000,kind='AREA',size=(26,26),tgt=(X0,0,16)); lamp('rim',(74,40,46),(.42,.64,1.),26000,kind='AREA',size=(20,60),tgt=(X0,0,10)); lamp('fil',(30,-110,10),(1.,.62,.32),9000,kind='AREA',size=(60,60),tgt=(X0,0,6))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.036,1); w.node_tree.nodes['Background'].inputs[1].default_value=.3
if LAY=='bg':
    for o in head: o.hide_render=True
if LAY=='head':
    for o in D.objects:
        if o.type in('MESH','CURVE') and o not in head: o.visible_camera=False
    C.scene.render.film_transparent=True
camera((-24,-74,19),(-6.4,0,11.2),66,E('SP_N',2.2),(X0,-RP,16),54.,9,1.,.3); shoot(FO+'/'+E('SP_TAG','paper'),None,E('SP_X',0.))
