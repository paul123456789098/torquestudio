import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
import fx;fx.PUD[:]=[(.05,-4.25,1.55,2.15,.10),(-2.7,-1.1,1.1,.4,.06),(2.5,-.9,1.,.45,.06),(-1.2,2.2,2.4,.8,.07),(2.6,2.9,2.2,.7,.07)]
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/phero.exr');BURN=F('burn',.30);DROPS=int(a.get('drops',60000));STEP=F('step',.011);ENV=a.get('env','env8b.hdr')
reset();red=paint();ins=paint('inside',((.28,.0038,.0165,1),(.48,.010,.040,1)),.7,1.6);side=paint('side',((.020,.013,.050,1),(.040,.024,.090,1)),1.25,1.5);st=steel();gd=gold();wh=whitep();wa=water();pu=puddle();asp=asphalt();rm=rope_mat();sm=spark_mat()
rg=np.random.default_rng(12);ground(step=STEP,mat=asp,wat=pu,rings=[(rg.uniform(-1.6,1.6),rg.uniform(-3.4,-1.3),.03+.40*rg.random()**1.5,.0016*(.5+rg.random())) for _ in range(34)])
GZ=.030;LAMP=F('lamp',.30);wire=filament('wire',2500,F('wire',150));solid=[]
SL=1.14;ZT=1.33
for i,(k,x,y,z,ry,sc_) in enumerate((('B',-1.12,.30,ZT,.02,SL),('O',-.17,.32,ZT+.012,-.02,SL),('M',.05,.10,GZ-.004,-.05,1.14))):
    R,_=sign_letter(k,(side,ins,wire),(x,y,z),ry,s=sc_,seed=i+3,group='b'+k,lamp=LAMP,dead={'B':(20,),'O':(),'M':(9,)}[k]);solid+=R
bm={0:st,1:red,2:gd,3:gd,4:wh};e,ps=bomb(bm,(-.62,-.30,.615+GZ-.006),rot=(.06,-.10,-.10),R=.615);bpy.context.view_layer.update()
from machine import tube
ds=steel('dark',.55)
for n_,pts_,r_ in(('p1',[(-.86,.44,.0),(-.86,.44,2.44)],.026),('p2',[(.66,.44,.0),(.66,.44,2.44)],.026),('h1',[(-1.24,.38,1.265),(1.12,.38,1.265)],.030),('h2',[(-1.24,.52,1.265),(1.12,.52,1.265)],.022),('h3',[(-.86,.44,2.42),(.66,.44,2.42)],.020),('d1',[(-.86,.44,.10),(.66,.44,1.22)],.014),('d2',[(.66,.44,.10),(-.86,.44,1.22)],.014),('b1',[(-.86,.44,1.70),(-.86,1.35,.02)],.020),('b2',[(.66,.44,1.70),(.66,1.35,.02)],.020)): tube(n_,pts_,r_,ds,False)
CAM=Vector((F('cx',.06),F('cy',-8.2),F('cz',.52)))
if DROPS: drops(solid+ps,DROPS,wa,view=tuple(CAM),rmin=.0013,rmax=.0095)
# the fuse
Mb=e.matrix_world;nk=Mb@Vector((0,0,1.06));up=(Mb.to_3x3()@Vector((0,0,1))).normalized()
pts=[Mb@Vector((0,0,.98)),nk,nk+up*.14,nk+up*.24+Vector((.05,-.05,0)),(-.28,-.62,1.50),(.06,-.92,1.26),(.36,-1.12,.74),(.50,-1.20,.30),(.55,-1.22,.09),(.50,-1.44,0),(.16,-1.66,0),(-.30,-1.72,0),(-.66,-1.92,0),(-.62,-2.26,0),(-.16,-2.44,0),(.34,-2.46,0),(.74,-2.66,0),(.86,-3.02,0),(.62,-3.40,0),(.30,-3.90,0)]
q=[list(p) for p in pts]
for i in range(9,len(q)): q[i][2]=max(.0,float(ground_z(np.array([q[i][0]]),np.array([q[i][1]]))[0]))+.044
q=q[::-1];C,Tn,U,Wn,S=path(q);LEN=S[-1];burn=BURN if BURN>1 else BURN*LEN;S0=burn;NF=int(F('nf',12));FL=int(a['fls'].split(':')[0]) if 'fls' in a else int(F('fl',-1));END=LEN-.10
if FL>=0: burn=S0+(END-S0)*FL/(NF-1)
ob,_=rope(q,mat=rm,burn=burn);i=int(np.searchsorted(S,burn));P=C[i];print('fire at',P.round(3),'len',round(LEN,2))
BK=F('spk',1.)
if BK>0: sparks(P,(-Tn[i]*.55+np.array([0,-.05,.85])),int(620*BK),sm,seed=4,shut=1/50,speed=(1.2,8.),R=.00050,life=.15,g=9.81*2);sparks(P,(-Tn[i]*.4+np.array([0,0,1.])),int(120*BK),sm,seed=9,shut=1/50,speed=(4.,12.),R=.00062,life=.34,g=9.81*2)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.010,location=tuple(P));o=bpy.context.object;o.hide_render=BK<=0;o.data.materials.append(emit('core',(1.,.62,.32),1400.));o.data.materials[0].cycles.emission_sampling='NONE';o.visible_glossy=False;o.visible_diffuse=False
point(tuple(P+np.array([0,0,.05])),(1.,.46,.17),F('fuse',5.2),.03,'fuse','fuse')
# a few coins somebody lost
cr=.112/float(np.abs(np.load(TEX+'coin.npz')['P'][:,0]).max());cg=gold('coins',.16)
for x,y,rx,ry_,rz in((-.98,-1.32,.03,-.05,.7),(-1.12,-1.18,.10,.16,2.1),(.18,-2.06,-.04,.03,4.),(1.06,-.96,.05,.02,1.2),(.92,-1.72,.04,-.05,5.),(-.95,-2.62,-.06,.05,3.3)):
    z0=float(ground_z(np.array([x]),np.array([y]))[0]);o=link(mesh('coin',{2:cg,3:cg}));o.matrix_world=Matrix.Translation((x,y,max(z0,.004)+.022+(.03 if rx==.10 else 0)))@Euler((rx,ry_,rz)).to_matrix().to_4x4()@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Scale(cr,4)
# a black rubber cable from the letters
rub=M('rubber');n0=rub.noise(rub.coord('Object'),40,4);rubm=rub.done(rub.principled(Base_Color=(.012,.011,.014,1),Roughness=n0*.25+.28,Coat_Weight=.5,Coat_Roughness=.15))
def cable(pts,r=.013):
    q=[[x,y,float(ground_z(np.array([x]),np.array([y]))[0])+r*.8+z] for x,y,z in pts];C,_,_,_,_=path(q,.02);C[:,2]=np.maximum(C[:,2],ground_z(C[:,0],C[:,1])+r*.75);return curves('cable',[C],[np.full(len(C),r)],rubm)
cable([(-1.75,.20,.10),(-1.72,.42,0),(-1.2,.75,0),(-.5,.62,0),(.1,.85,0),(.9,.75,0),(1.6,.55,0),(1.75,.38,.08)]);cable([(1.9,.36,.08),(2.1,.6,0),(2.9,.8,0),(3.7,.3,0),(4.6,.6,0),(6.5,.2,0)]);cable([(-.8,.24,.10),(-.85,.5,0),(-1.6,1.1,0),(-3.0,.9,0),(-4.4,1.3,0),(-6.5,.9,0)])
# light: the city, a high soft source behind, neon either side
if FL>=0:
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' and o.name!='fuse' and not o.name.startswith('fuse'): bpy.data.objects.remove(o)
    wire.node_tree.nodes['Emission'].inputs[1].default_value=0. if not wire.node_tree.nodes['Emission'].inputs[1].is_linked else 0.
    for l in list(wire.node_tree.links):
        if l.to_socket==wire.node_tree.nodes['Emission'].inputs[1]: wire.node_tree.links.remove(l)
world(TEX+ENV,F('env_k',.66),rot=F('rot',-2.545),seen=F('seen',.56))
KL=0. if FL>=0 else 1.
if KL: area((-2.4,4.2,4.8),(0,0,.5),4.2,1.4,(.62,.50,1.),F('top',3.6),'top','top');area((-5.6,-1.6,1.4),(-.6,0,.6),.5,3.0,(1.,.13,.18),F('nl',7.),'neonL','left');area((5.8,-.8,1.8),(.8,0,.6),.5,3.2,(.36,.20,1.),F('nr',9.),'neonR','right')
else: bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0.;[bpy.context.scene.world.node_tree.links.remove(l) for l in list(bpy.context.scene.world.node_tree.links) if l.to_socket==bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]]
if KL: area((-3.4,-4.6,3.6),(.4,-.4,.7),2.6,1.5,(.86,.80,1.),F('key',1.5),'key','top')
ZM=F('zoom',1.189);OV=F('over',1.);FOV=2*math.atan(max(.195,.3886*H/W)*ZM*OV)/D
FOV=2*math.atan(F('hh',3.02)/8.2*OV)/D
camera(CAM,(.06,0,F('aim',1.55)),FOV,W,H,focus=F('focus',-CAM.y-.70),ap=F('ap',.066),ratio=1.3)
print('built',round(time.time()-T0,1),'s',flush=True);b=[float(v) for v in a['border'].split(',')] if 'border' in a else None
GR=['env','lamps','fuse'] if a.get('lg','')=='1' else None
if GR:
    bpy.context.scene.world.lightgroup='env'
    for o in bpy.data.objects:
        if o.lightgroup in('bB','bO','bM'): o.lightgroup='lamps' if a.get('one','1')=='1' else o.lightgroup
        elif o.lightgroup in('top','left','right'): o.lightgroup='env' if o.lightgroup=='top' else o.lightgroup
        if o.name.startswith('rope') : o.lightgroup='fuse'
    GR=sorted({o.lightgroup for o in bpy.data.objects if o.lightgroup}|{'env'});print('lights',GR)
if a.get('nr')=='1':
    for o in list(bpy.data.objects):
        if o.name.startswith(('rope','fuse','Sphere')) or (o.type=='LIGHT' and o.lightgroup=='fuse'): bpy.data.objects.remove(o)
if a.get('bg')=='1':
    for o in list(bpy.data.objects):
        if o.name.startswith(('rope','fuse','Sphere','wall_','face_','back_','socket','globe','wire','lamp','p_','neck','plug','badge','drops','bomb')): bpy.data.objects.remove(o)
if a.get('mask')=='1':
    k=M('blk');blk=k.done(k.n('ShaderNodeEmission'));k.m.node_tree.nodes['Emission'].inputs[1].default_value=0.
    k=M('rm');at=k.n('ShaderNodeAttribute',attribute_name='s');cc=k.n('ShaderNodeCombineColor');k.set(cc.inputs[0],E(k.t,at.outputs['Fac'])/LEN);cc.inputs[1].default_value=1.;em=k.n('ShaderNodeEmission');k.t.links.new(cc.outputs[0],em.inputs[0]);rmk=k.done(em)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT' or o.name.startswith(('drops','wire','globe','Sphere')): bpy.data.objects.remove(o)
        elif getattr(o.data,'materials',None) is not None:
            n=max(1,len(o.data.materials));o.data.materials.clear();[o.data.materials.append(rmk if o.name.startswith('rope') else blk) for _ in range(n)]
    w=bpy.context.scene.world;[w.node_tree.links.remove(l) for l in list(w.node_tree.links) if l.to_socket==w.node_tree.nodes['Background'].inputs[1]];w.node_tree.nodes['Background'].inputs[1].default_value=0.
PT=[[float(np.interp(s,S,C[:,j])) for j in range(3)] for s in np.linspace(S0,END,160)]
import json;json.dump({'path':{'p':PT,'s0':float(S0/LEN),'s1':float(END/LEN)},'nf':NF,'over':OV,'at':list(CAM),'to':[.06,0,F('aim',1.55)],'fov':FOV,'focus':-CAM.y-.70,'ap':F('ap',.066),'fire':[float(v) for v in P],'dir':[float(v) for v in (-Tn[i]*.5+np.array([0,-.03,.9]))]},open(OUT[:-4]+'.json','w'))
if a.get('only')=='json': sys.exit()
if 'fls' in a:   # the fire at many places, one scene
    k0,k1=[int(v) for v in a['fls'].split(':')]
    for k in range(k0,k1):
        if os.path.exists(OUT%k): continue
        bk=S0+(END-S0)*k/(NF-1)
        for o in list(bpy.data.objects):
            if o.name.startswith('rope'): bpy.data.objects.remove(o)
        rope(q,mat=rm,burn=bk);i=int(np.searchsorted(S,bk));P=C[i]
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.name.startswith('fuse'): o.location=tuple(P+np.array([0,0,.05]))
        render(OUT%k,SPP,DEV,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02),bounces=int(F('bn',8)));print('place',k,round(time.time()-T0,1),'s',flush=True)
    sys.exit()
render(OUT,SPP,DEV,border=b,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02),bounces=int(F('bn',8)));print('done',round(time.time()-T0,1),'s')
