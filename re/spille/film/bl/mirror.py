# the round mirror over the door: everything the hall does is in it
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(8,4,6,4,8)); ST=E('SP_ST','black'); RM,BU=30.,7.; RS=(RM*RM+BU*BU)/(2*BU)
cap_=[]; 
for i in range(49): a=math.asin(RM/RS)*(1-i/48.); cap_.append((RS*math.sin(a),RS*math.cos(a)-RS+BU))
cap_[-1]=(0,cap_[-1][1])
gm=NT('mir'); d=gm.sep(gm.img('glass_dirt.png',gm.map(gm.obj(),(1/70.,1,1/70.),(.5,0,.5)),'Non-Color').outputs[0]) 
if ST=='env':
    pn=D.images.load(E('SP_PN','x')); w_=D.worlds.new('e')
mm=gm.p(Base_Color=(.86,.87,.88) if ST!='black' else gm.mix(d[1],(0,0,0),(.20,.18,.16)),Metallic=1. if ST!='black' else 0.,Specular_IOR_Level=0. if ST=='black' else .5,Roughness=gm.M('ADD',.012,gm.M('MULTIPLY',d[0],.12)) if ST!='black' else .5).m
mir=lathe('mir',cap_,192,(0,0,0),'Y',mm,70); L=[mir]
L.append(lathe('rim',[(RM-.6,-1.2),(RM-.6,.5),(RM-.3,1.05),(RM+.5,1.45),(RM+1.5,1.35),(RM+2.1,.7),(RM+2.25,-.4),(RM+2.0,-1.6),(RM+.8,-2.3),(0,-2.3)],192,(0,0,0),'Y',m_plastic('rb',(.62,.045,.004),.34,.35,.006),40))
for i in range(6): a=math.radians(30+i*60); q=lathe('sc',[(0,.10),(.42,.11),(.66,.05),(.72,0),(.72,-.1)],28,(0,0,0),'Y',m_chrome('s1',.1),40); q.location=(math.cos(a)*(RM+1.0),-1.42,math.sin(a)*(RM+1.0)); L.append(q)
e=link(D.objects.new('M',None)); 
for o in L: o.parent=e
e.rotation_euler=(math.radians(9),0,math.radians(-13)); steel=m_chrome('stl',.16,(.62,.62,.62))
tube('ar',[(0,3,0),(0,12,2),(0,20,8),(0,27,10)],1.15,steel,10,True); q=lathe('pl',[(0,0),(6,0),(6.3,.25),(6.3,1.0),(0,1.0)],64,(0,28.6,10),'Y',steel,40)
wood=m_teak('pan',.8,(1/140.,1/36.)); cream=NT('crm'); o_=cream.n('NewGeometry').outputs['Position']; n_=cream.noise(o_,.012,5.,.62); m_=cream.noise(o_,.09,4.,.6); k_=E('SP_WPC',.8); a_=cream.img('wallp.png',cream.map(o_,(1/43.,1,1/43.),(.40,0,.47),(-math.pi/2,0,0))).outputs[0]; a_=cream.mix(1.,a_,(k_,k_*.90,k_*.74),'MULTIPLY'); a_=cream.mix(E('SP_WPF',.30),a_,(.10,.062,.034)); a_=cream.mix(cream.ramp(n_,.42,.72,0,.40),a_,(.055,.035,.02)); cream.p(Base_Color=a_,Roughness=cream.ramp(m_,.3,.7,.52,.72),Normal=cream.bump(m_,.05,.4,cream.bump(cream.noise(o_,1.6,3.),.02,.3)))
boxq('w1',(500,6,240),(0,33,-118.),wood); boxq('rl',(500,5,3.6),(0,29.4,2.),m_teak('rl',.6,(1/140.,1/36.)),1.); box('w2',(500,6,300),(0,33,152),mat=cream.m); boxq('bm',(500,40,20),(0,14,78),m_teak('bm',.55,(1/140.,1/36.)),1.2)
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
for i in range(5): x=-95+i*42; z=66+6*math.cos((i-2)*.7); sphere('pd',9.,(x,-150,z),emat(f'pd{i}',COLS[i],5.),40,20); lamp('pp',(x,-150,z),COLS[i],42000,r=9)
s_=sphere('nr',10.,(-74,-38,52),emat('nr',COLS[1],4.6),48,24); lamp('np',(-74,-38,52),COLS[1],30000,r=10); cyl('nc',.35,60,(-74,-38,92),v=12,mat=steel); cyl('nh',3.4,5.2,(-74,-38,63.6),v=40,bev=.7,mat=steel)
lamp('key',(-150,-230,-30),(1.,.72,.44),420000,r=24); lamp('rim',(120,-20,10),(.42,.64,1.),90000,kind='AREA',size=(20,90),tgt=(0,0,0))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.036,1); w.node_tree.nodes['Background'].inputs[1].default_value=.3
if ST=='env': N_=w.node_tree; en=N_.nodes.new('ShaderNodeTexEnvironment'); en.image=pn; N_.links.new(en.outputs[0],N_.nodes['Background'].inputs[0]); N_.nodes['Background'].inputs[1].default_value=1.
(camera((-30,-138,-34),(-.5,0,-30.),52,E('SP_N',2.2),(0,-4,0),54.,9,1.,.3) if E('SP_V',0) else camera((-42,-136,-8),(-27,0,-1.),54,E('SP_N',2.2),(0,-4,0),54.,9,1.,.3)); shoot(FO+'/'+E('SP_TAG','mirror'),None,E('SP_X',0.))
