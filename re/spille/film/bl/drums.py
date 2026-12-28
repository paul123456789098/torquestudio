# six real drums side by side: thirty slots on five of them, live casino on the sixth
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(9,4,6,6,16)); R_=29.03; WD=23.4; PT=24.7; ST=E('SP_ST','art')
def strip(i):
    t=NT(f'st{i}'); P_=t.xyz(t.n('NewGeometry').outputs['Position']); q=t.M('DIVIDE',P_[2],12.); bl=t.M('ADD',.16,t.M('DIVIDE',1.,t.M('POWER',t.M('ADD',1.,t.M('MULTIPLY',q,q)),1.3))); xx=t.M('DIVIDE',t.M('SUBTRACT',P_[0],(i-2)*PT),15.); bl=t.M('MULTIPLY',bl,t.M('SUBTRACT',1.06,t.M('MULTIPLY',xx,xx))); bl=t.M('MULTIPLY',bl,E('SP_BL',.62)*(1.,.93,1.05,.97,1.02)[i]); WC=(1.,.86,.66)
    if ST=='art': x=t.xyz(t.uv()); c=t.img('drums.jpg',t.comb(t.M('DIVIDE',t.M('ADD',x[0],float(i)),5.),x[1])).outputs[0]; n=t.noise(t.uv(),20,3.); return t.p(Base_Color=c,Roughness=.38,Coat_Weight=.35,Coat_Roughness=.22,Emission_Color=t.mix(1.,c,WC,'MULTIPLY'),Emission_Strength=bl).m
    v=.8 if ST=='white' else 0.; return t.p(Base_Color=(v,v,v),Roughness=.5 if ST=='white' else .38,Specular_IOR_Level=0. if ST=='white' else .5,Coat_Weight=0. if ST=='white' else .35,Coat_Roughness=.22,Emission_Color=tuple(.8*q_ for q_ in WC),Emission_Strength=bl if ST=='white' else 0.).m
steel=m_chrome('stl',.07); dk=m_plastic('dk',(.012,.012,.014),.4); br=m_brushed('br',uvm=((1/130.,1/18.5,1),(.5,.2,0)),rough=.25,an=.7); gear=m_chrome('gr',.28,(.50,.49,.46),.003,2.)
for i in range(5):
    cx=(i-2)*PT; bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); n=240; v=[]
    for k in range(n+1): a=2*math.pi*k/n; v.append((bm.verts.new((cx-WD/2,-math.cos(a)*R_,-math.sin(a)*R_)),bm.verts.new((cx+WD/2,-math.cos(a)*R_,-math.sin(a)*R_)),k/n))
    for a,b in zip(v,v[1:]):
        f=bm.faces.new((a[0],b[0],b[1],a[1])); 
        for l,q in zip(f.loops,((0,a[2]),(0,b[2]),(1,b[2]),(1,a[2]))): l[uvl].uv=(q[0],(E('SP_OF',.083)+i*.043-q[1])%1.0 if False else E('SP_OF',.0833)+i*.05-q[1]*2+2)
    me=D.meshes.new('st'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('st',me)); me.materials.append(strip(i)); smooth(o,60)
    for s in (-1,1):   # rims with a printed edge and holes in the flange
        q=lathe('rim',[(R_-1.7,-.12),(R_+.10,-.12),(R_+.20,-.05),(R_+.20,.10),(R_+.10,.17),(R_-1.7,.17)],160,(0,0,0),'X',gear,40,close=True); q.location=(cx+s*(WD/2+.18),0,0)
    if i<4: 
        b=box('sep',(.6,1.2,56),(cx+PT/2,-R_-1.6,0),.22,4,steel)
# face plate above and below, lit gap behind its lip
for s in (-1,1):
    p=[(-R_-.6,s*20.4),(-R_-2.2,s*20.2),(-R_-2.75,s*20.45),(-R_-2.9,s*21.),(-R_-2.9,s*29.),(-R_-2.4,s*29.6),(-R_-.6,s*29.7)]
    bm=bmesh.new(); uvl=bm.loops.layers.uv.new('UVMap'); S=[0]; 
    for a,b in zip(p,p[1:]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    V=[[bm.verts.new((x,y,z)) for y,z in p] for x in (-65.6,65.6)]
    for k in range(len(p)-1):
        f=bm.faces.new((V[0][k],V[1][k],V[1][k+1],V[0][k+1])); 
        for l,q in zip(f.loops,((-65.6,S[k]),(65.6,S[k]),(65.6,S[k+1]),(-65.6,S[k+1]))): l[uvl].uv=q
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('pl'); bm.to_mesh(me); bm.free(); o=link(D.objects.new('pl',me)); md=o.modifiers.new('b','BEVEL'); md.width=.18; md.segments=3; md.limit_method='ANGLE'; apply(o); me.materials.append(br); smooth(o,30)
    for i in range(5):
        q=lathe('sc',[(0,.12),(.34,.13),(.54,.08),(.62,0),(.62,-.1)],28,(0,0,0),'Y',steel,40); c=box('c',(1.0,.24,.09),(0,-.15,0)); boolean(q,c); q.rotation_euler=(0,random.Random(i*3+s).uniform(0,3),0); q.location=((i-2)*PT*1.12,-R_-2.9,s*25.)
    lamp('tb',(0,-R_-1.2,s*21.9),(1.,.84,.64),9000,kind='AREA',size=(126,1.2),tgt=(0,-R_+3.,s*6.),spread=150)
for s in (-1,1): o=box('end',(4.2,9,60.6),(s*67.2,-R_+1.4,0),.7,4,br); boxuv(o)
box('hs',(132,2,64),(0,R_+3,0),mat=dk)
wl=slab('wl',rr(900,560,2,4),4,.1,y=-R_+9.,mat=m_teak('wall',.95,(1/140.,1/36.))); hc=slab('hc',rr(136,61,1,4),20,0,y=-R_+16.); boolean(wl,[hc]); boxuv(wl)
for z in (-52.,52.): o=boxq('lst',(900,3,3.4),(0,-R_+4.,z),m_teak('lst',.6,(1/140.,1/36.)),.9)
gl=NT('gl'); d=gl.sep(gl.img('glass_dirt.png',gl.map(gl.uv(),(1.7,1,1)),'Non-Color').outputs[0]); fr=gl.n('Fresnel',{'IOR':1.5}); tr=gl.n('BsdfTransparent',{0:(.95,.97,.96)}); go=gl.n('BsdfGlossy',{'Color':(1,1,1),'Roughness':gl.M('ADD',.02,gl.M('MULTIPLY',d[0],.3)),'Normal':gl.bump(gl.noise(gl.uv(),3.,2.),.05,.3)}); m1=gl.n('MixShader',{0:gl.M('ADD',fr.outputs[0],gl.M('MULTIPLY',d[0],.05),clamp=True),1:tr.outputs[0],2:go.outputs[0]}); df=gl.n('BsdfDiffuse',{'Color':(.42,.38,.33)}); m2=gl.n('MixShader',{0:gl.M('MULTIPLY',d[1],.5),1:m1.outputs[0],2:df.outputs[0]}); gl.i(gl.o,0,m2.outputs[0])
me=D.meshes.new('gs'); me.from_pydata([(-64,-R_-2.1,-20.6),(64,-R_-2.1,-20.6),(64,-R_-2.1,20.6),(-64,-R_-2.1,20.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
for l,q in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=q
g=link(D.objects.new('gs',me)); me.materials.append(gl.m)
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
for i in range(5): x=(i-2)*34; sphere('pd',5.5,(x,-120,62+7*math.cos((i-2)*.7)),emat(f'p{i}',COLS[i],7.),40,20); lamp('pp',(x,-120,62),COLS[i],6500,r=5)
lamp('top',(0,-110,110),(1.,.80,.60),75000,kind='AREA',size=(170,20),tgt=(0,-12,12)); lamp('lft',(-150,-90,20),(.40,.62,1.),60000,kind='AREA',size=(20,70),tgt=(-20,-12,0))
lamp('frt',(-150,-230,40),(1.,.62,.34),60000,kind='AREA',size=(60,60),tgt=(-10,-30,0)); w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.034,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
camera((-70,-232,-4),(4.,-R_,-14.),64,E('SP_N',2.4),(-6,-R_,0),54.,9,1.,.3) if E('SP_V',0) else camera((-92,-222,-10),(-33.,-R_,.5),62,E('SP_N',2.0),(-18,-R_,0),54.,9,1.,.3); shoot(FO+'/'+E('SP_TAG','drums'),None,E('SP_X',0.))
