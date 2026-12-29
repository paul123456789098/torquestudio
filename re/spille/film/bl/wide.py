# the hall seen from the door: other people's machines are playing
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); V_=E('SP_V',0); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(9,4,6,6,16)); GR=['m0','m1','m2','r0','r1','r2','r3','r4','r5','s0','s1','s2','amb']
for g in GR: C.view_layer.lightgroups.add(name=g)
P=build(); bpy.context.view_layer.update()
for o in list(D.objects):
    if o.type=='LIGHT': D.objects.remove(o)
cp=[o for k in P for o in P[k] if o.type=='MESH' and k!='bg']; D.objects.remove(P['bg'][0]); far=join(cp,'far'); far.location=(0,0,-5000)
XL,XR,YB,Z0,Z1=-330.,330.,1250.,-150.,170.; steel=m_chrome('stl',.12); wood=m_teak('pan',.85,(1/140.,1/36.)); wood2=m_teak('bm',.6,(1/140.,1/36.))
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.4 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
def globe(n,c,s):   # opal glass: the bulb burns through the middle, the rim keeps the colour
    t=NT(n); lw=t.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; k=t.M('SUBTRACT',1.,lw.outputs['Facing']); a=t.M('POWER',k,1.5); b=t.M('POWER',k,5.); e=t.M('ADD',.17,t.M('ADD',t.M('MULTIPLY',a,.95),t.M('MULTIPLY',b,1.1))); col=t.mix(t.M('MULTIPLY',b,.72),c,(1.,.93,.80))
    return t.p(Base_Color=tuple(x*.45+.04 for x in c),Roughness=.07,Coat_Weight=1.,Coat_Roughness=.03,Emission_Color=col,Emission_Strength=t.M('MULTIPLY',e,s)).m
def paper():   # wallpaper of 1974 after fifty years of smoke
    t=NT('wlp'); u=t.uv(); a=t.img('wallp.png',t.map(u,(1/43.,1/43.,1),(.12,.31,0))).outputs[0]; o=t.n('NewGeometry').outputs['Position']; z=t.xyz(o)[2]; n=t.noise(o,.012,5.,.62); m=t.noise(o,.09,4.,.6); st=t.M('ADD',t.ramp(z,150.,172.,0,.62),t.ramp(n,.45,.75,0,.40)); c=t.mix(1.,a,(E('SP_WPC',.8),E('SP_WPC',.8)*.90,E('SP_WPC',.8)*.74),'MULTIPLY'); c=t.mix(st,c,(.055,.035,.02)); sm=t.M('ABSOLUTE',t.M('SUBTRACT',t.M('FRACT',t.M('MULTIPLY',t.xyz(o)[1],1/53.)),.5)); c=t.mix(t.ramp(sm,.490,.497,0,.55),c,(.03,.02,.012))
    return t.p(Base_Color=c,Roughness=t.ramp(m,.3,.7,.52,.72),Normal=t.bump(m,.05,.4,t.bump(t.noise(o,1.6,3.),.02,.3))).m
def flo():
    t=NT('flo'); u=t.uv(); ch=t.n('TexChecker',{'Vector':u,'Scale':1/30.,'Color1':(.46,.43,.37),'Color2':(.014,.018,.030)}); n=t.noise(u,.02,5.,.6); n2=t.noise(u,.5,4.); sc=t.noise(t.map(u,(1,.06,1),rot=(0,0,.7)),.8,3.); j=t.n('TexBrick',{'Vector':u,'Color1':(1,1,1),'Color2':(1,1,1),'Mortar':(0,0,0),'Scale':1.,'Mortar Size':.10,'Brick Width':30.,'Row Height':30.},offset=0.); return t.p(Base_Color=t.mix(t.ramp(n,.45,.75,0,.35),ch.outputs[0],(.10,.095,.09)),Roughness=t.M('ADD',t.ramp(n,.35,.7,.07,.26),t.M('MULTIPLY',sc,.06)),Coat_Weight=.5,Coat_Roughness=.06,Normal=t.bump(j.outputs[0],.05,.6,t.bump(n2,.02,.4,t.bump(n,1.1,.10)))).m
def tile(col):
    t=NT('til'); u=t.uv(); b=t.n('TexBrick',{'Vector':u,'Color1':col,'Color2':tuple(x*.72 for x in col),'Mortar':(.15,.15,.14),'Scale':1.,'Mortar Size':.2,'Mortar Smooth':.2,'Brick Width':10.,'Row Height':20.},offset=0.); n=t.noise(u,.12,3.); return t.p(Base_Color=b.outputs[0],Roughness=.08,Normal=t.bump(t.M('ADD',t.M('MULTIPLY',n,.35),t.M('MULTIPLY',b.outputs['Fac'],-1.)),.16,.6)).m
def q(n,size,loc,m,bev=0): o=box(n,size,loc,bev,4,m); boxuv(o); return o
cob=tile((.010,.048,.32)); wlp=paper()
q('floor',(XR-XL,YB+500,4),(0,YB/2-150,Z0-2),flo()); q('ceil',(XR-XL,YB+500,4),(0,YB/2-150,Z1+2),m_plastic('cl',(.05,.05,.06),.6))
for s in (-1,1):
    x=s*XR; q('dado',(6,YB+500,92),(x+s*3,YB/2-150,Z0+46),cob); q('rail',(5,YB+500,4.5),(x-s*1,YB/2-150,Z0+94),wood,1.2); q('pan',(6,YB+500,128),(x+s*3,YB/2-150,Z0+160),wood); q('rail2',(4,YB+500,3.5),(x-s*1,YB/2-150,Z0+225),wood2,1.); q('up',(6,YB+500,Z1-Z0-226),(x+s*3,YB/2-150,(Z1+Z0+226)/2),wlp)
q('wb',(XR-XL,6,Z1-Z0),(0,YB+3,(Z0+Z1)/2),cob)
for i in range(10): q('beam',(XR-XL,16,22),(0,20+i*138,Z1-11),wood2,1.2)
gm=[emat(f'e{i}',COLS[i],7.) for i in range(5)]; km=[emat('k0',(.5,.85,1),2.6),emat('k1',(1,.35,.06),3.),emat('k2',(1,.6,.08),3.2)]; pl=[]
for i in range(9): t=NT(f'pg{i}'); a=t.img(AS+f'/art/g{i}.jpg',t.uv()); pl.append(t.p(Base_Color=(.01,.01,.01),Roughness=.05,Emission_Color=t.mix(1.,a.outputs[0],(1,.84,.62),'MULTIPLY'),Emission_Strength=2.4).m)
def unit(i,x,y,ang,grp):
    R=Matrix.Translation((x,y,0))@Matrix.Rotation(ang,4,'Z'); o=dup(far); o.location=(0,0,0); o.matrix_world=R; o.lightgroup=grp
    for s in o.material_slots:
        n=s.material.name.split('.')[0]
        if n.startswith('f_gl'): s.link='OBJECT'; s.material=gm[int(n[4])]
        elif n.startswith('f_cap'): s.link='OBJECT'; s.material=km[0 if int(n[5])<3 else int(n[5])-2]
    me=D.meshes.new('gl'); me.from_pydata([(-36.4,-19.25,-12.6),(36.4,-19.25,-12.6),(36.4,-19.25,26.6),(-36.4,-19.25,26.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    g=link(D.objects.new('gl',me)); me.materials.append(pl[i%9]); g.matrix_world=R; g.lightgroup=grp; lamp('uf',R@Vector((0,-55,6)),((1,.82,.6),(.6,.8,1),(1,.62,.4))[i%3],30000,r=16,grp=grp)
red=m_plastic('red',(.42,.016,.010),.30,.5); blu=m_plastic('blu',(.010,.05,.30),.30,.5); rr_=random.Random(6)
def stool(x,y,m,h=74):
    z=Z0; o=lathe('s',[(0,0),(16,0),(18.4,1.2),(19,3.4),(18.6,5.8),(16.4,7.6),(10,8.3),(0,8.5)],64,(0,0,0),'Z',m,60); o.location=(x,y,z+h-4); cyl('sr',19.2,1.7,(x,y,z+h-3.8),bev=.5,v=64,mat=steel); cyl('sp',2.4,h-6,(x,y,z+h/2-2),v=32,mat=steel); bpy.ops.mesh.primitive_torus_add(major_radius=15,minor_radius=1.0,major_segments=64,minor_segments=16,location=(x,y,z+26)); t=C.object; t.data.materials.append(steel); smooth(t,60); f=lathe('sf',[(0,3.4),(3.4,3.2),(8,2.4),(18,1.1),(21,.7),(21,0),(0,0)],64,(0,0,0),'Z',steel); f.location=(x,y,z)
k=0
for i in range(9):
    y=150+i*122
    for s in (-1,1): unit([0,3,1,6,2,5,8,4,7][(i*2+(s>0)*4)%9],s*(XR-1),y,-s*math.pi/2,GR[(i+(s>0))%3]); stool(s*(XR-86)+rr_.uniform(-7,7),y+rr_.uniform(-8,8),red if (i+(s>0))%2 else blu)
for i in range(3): unit(i+4,(i-1)*150.,YB-1,0.,GR[i])
# five lamps, over and over, down the middle
for r in range(6):
    for i in range(5):
        x=(i-2)*62.+rr_.uniform(-2,2); y=230+r*190+rr_.uniform(-6,6); z=Z1-58-9*math.cos((i-2)*.75)+rr_.uniform(-2,2); s=sphere('pd',11.5,(x,y,z),globe(f'pd{r}{i}',COLS[i],E('SP_GE',6.)),48,24); s.lightgroup=f'r{r}'; cyl('pc',.35,Z1-z-11,(x,y,(Z1+z+11)/2),v=12,mat=steel); cyl('ph',3.6,5.4,(x,y,z+12.8),v=40,bev=.7,mat=steel); lamp('pp',(x,y,z),COLS[i],60000,r=12,grp=f'r{r}')
# their name in light on the far wall
J=json.load(open(FT+'/logo.json')); X0=min(p[0] for l in J['loops'] for p in l); X1=max(p[0] for l in J['loops'] for p in l); K=330./(X1-X0); LX=lambda x:(x-(X0+X1)/2)*K; LZ=lambda y:104-(y-78)*K
def loops(name,Ls,dep,mt,y):
    cu=D.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=dep/2; cu.bevel_depth=.35; cu.bevel_resolution=2
    for L_ in Ls:
        sp_=cu.splines.new('POLY'); sp_.points.add(len(L_)-1); sp_.use_cyclic_u=True
        for a,b in zip(sp_.points,L_): a.co=(LX(b[0]),LZ(b[1]),0,1)
    o=link(D.objects.new(name,cu)); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); cu.materials.append(mt); o.lightgroup='sign'; return o
if E('SP_LG',0):
    loops('lg',J['loops'],3.,emat('sgw',(1.,.90,.74),4.),YB-8)
    for i,(cx,cy,r) in enumerate(J['dots']): o=cyl('ld',r*K,3.6,(LX(cx),YB-8,LZ(cy)),(math.pi/2,0,0),bev=.5,v=64,mat=emat(f'sd{i}',COLS[i],7.)); o.lightgroup='sign'
    if E('SP_LG',0): lamp('sl',(0,YB-60,104),(1.,.90,.74),190000,grp='sign',kind='AREA',size=(300,60),tgt=(0,YB-400,-40))
# the headline hangs in the room: open channel letters full of bulbs on a steel frame
BEF=set(D.objects)
if E('SP_TXT',1):
    SY=E('SP_SY',330.); DP=13.; ret=m_plastic('ret',(.012,.040,.24),.26,.7); inn=NT('inn'); ob=inn.n('NewGeometry').outputs['Position']; inn.p(Base_Color=inn.mix(inn.ramp(inn.noise(ob,.09,5.,.65),.42,.75,0,.45),(.95,.60,.10),(.50,.27,.05)),Roughness=.36,Coat_Weight=.35,Coat_Roughness=.12,Normal=inn.bump(inn.noise(ob,.5,3.),.04,.3)); B_=json.load(open(FT+('/bulbs_v.json' if V_ else '/bulbs.json'))); ft=D.fonts.load(AS+'/albert-900.ttf',check_existing=True); bm_=[emat(f'mb{i}',(1.,.72,.40),E('SP_BE',34.)) for i in range(3)]; skt=m_chrome('skt',.2,(.75,.60,.36),.004,2.)
    sph=[]; 
    for g in range(3): o=sphere('mbs',1.75,(0,0,-6000),bm_[g],20,12); sph.append(o.data)
    ring=lathe('rg',[(1.0,0),(2.1,0),(2.2,.3),(1.7,.9),(1.2,1.0),(1.0,1.0)],20,(0,0,0),'Y',skt,60); ring.location=(0,0,-6000); rnb=random.Random(12); nb=0
    for li,(tx,wd,z) in enumerate((('100%',186.,68.),('dansk',222.,3.),('online',240.,-61.),('casino',240.,-125.)) if V_ else (('100% dansk',470.,32.),('online casino',470.,-46.))):
        def cur(name,fill,ex,off,bev=0.):
            cu=D.curves.new(name,'FONT'); cu.body=tx; cu.font=ft; cu.size=60; cu.align_x='CENTER'; cu.fill_mode=fill; o=link(D.objects.new(name,cu)); C.view_layer.update(); k0=wd/(cu_w if li in W0 else o.dimensions.x); return o,cu,k0
        cu=D.curves.new('t0','FONT'); cu.body=tx; cu.font=ft; cu.size=60; cu.align_x='CENTER'; o=link(D.objects.new('t0',cu)); C.view_layer.update(); k0=wd/o.dimensions.x; x_l=o.bound_box[0][0]*k0; D.objects.remove(o)
        # back panel
        cu=D.curves.new('bp','FONT'); cu.body=tx; cu.font=ft; cu.size=60*k0; cu.align_x='CENTER'; cu.extrude=.4; b=link(D.objects.new('bp',cu)); sel(b); bpy.ops.object.convert(target='MESH'); b=C.object; b.data.materials.clear(); b.data.materials.append(inn.m); b.rotation_euler=(math.pi/2,0,0); b.location=(0,SY+DP/2,z)
        # walls: the outline pulled forward, given thickness; blue outside, yellow inside
        cu=D.curves.new('wl','FONT'); cu.body=tx; cu.font=ft; cu.size=60*k0; cu.align_x='CENTER'; cu.fill_mode='NONE'; cu.extrude=DP/2; w_=link(D.objects.new('wl',cu)); sel(w_); bpy.ops.object.convert(target='MESH'); w_=C.object; bm=bmesh.new(); bm.from_mesh(w_.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-3); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(w_.data); bm.free(); w_.data.materials.clear(); w_.data.materials.append(ret); w_.data.materials.append(inn.m); md=w_.modifiers.new('s','SOLIDIFY'); md.thickness=.9; md.offset=0; md.use_even_offset=True; md.material_offset=1; md.material_offset_rim=0; md2=w_.modifiers.new('b','BEVEL'); md2.width=.16; md2.segments=2; md2.limit_method='ANGLE'; md2.angle_limit=math.radians(60); w_.rotation_euler=(math.pi/2,0,0); w_.location=(0,SY,z)
        for px,pz in B_[li]:
            g=nb%3; nb+=1; X=x_l+px*wd; Z=z+pz*wd; o=link(D.objects.new('mb',sph[g])); o.location=(X,SY-1.2+rnb.uniform(-.3,.3),Z); o.scale=(1,1.15,1); o.lightgroup=f's{g}'; q_=dup(ring); q_.location=(X,SY+DP/2-.4,Z); q_.scale=(1,3.2,1)
        for zz in (z+8,z+36): cyl('bar',1.6,290 if V_ else 520,(0,SY+DP/2+2.4,zz),(0,math.pi/2,0),v=24,mat=steel)
    for x in ((-128,128) if V_ else (-242,-80,80,242)): cyl('vp',1.4,Z1+(128 if V_ else 66),(x,SY+DP/2+5.2,(Z1-(128 if V_ else 66))/2),v=24,mat=steel)
SGN=[o for o in D.objects if o not in BEF]
if E('SP_PLATE',0):   # the room without the sign: the sign still lights it, only the lens does not see it
    for o in SGN: o.visible_camera=False
# way out, as in any public room
lamp('ex',(XR-40,YB-20,70),(.05,1.,.35),2200,grp='amb',r=6); q('exb',(34,3,15),(XR-46,YB-3,72),emat('exm',(.03,.85,.28),2.2)).lightgroup='amb'
lamp('am',(0,-120,150),(.42,.58,1.),60000,grp='amb',kind='AREA',size=(400,120),tgt=(0,400,-60)); lamp('am2',(0,YB/2,165),(1.,.74,.48),160000,grp='amb',kind='AREA',size=(420,1100),tgt=(0,YB/2,0))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.035,1); w.node_tree.nodes['Background'].inputs[1].default_value=.3; w.lightgroup='amb'
HZ=E('SP_HZ',.0001)   # air: thin smoke, so that every lamp has a room around it
if HZ:
    m=D.materials.new('air'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); v=nt.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(.92,.95,1.,1); v.inputs['Density'].default_value=HZ; v.inputs['Anisotropy'].default_value=E('SP_HA',.45); ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(v.outputs[0],ou.inputs['Volume']); hz=box('air',(XR-XL-4,YB+480,Z1-Z0-4),(0,YB/2-142,(Z0+Z1)/2)); hz.data.materials.clear(); hz.data.materials.append(m); C.scene.cycles.volume_bounces=int(E('SP_VB',0)); hz.visible_shadow=False
camera((-26,-150,-40),(-3,700,24),47,E('SP_N',4.),(0,E('SP_FD',330.),0),54.,9,1.,.3) if V_ else camera((-58,-150,-46),(-6,700,10),38,E('SP_N',4.),(0,E('SP_FD',330.),0),54.,9,1.,.3)
if E('SP_PANO',0):   # what the round mirror over the door sees
    c=C.scene.camera; c.data.dof.use_dof=False; c.data.type='PANO'
    try: c.data.panorama_type='EQUIRECTANGULAR'
    except Exception: c.data.cycles.panorama_type='EQUIRECTANGULAR'
    c.location=(-236,-30,112); c.rotation_euler=(math.pi/2,0,0)
if E('SP_ALPHA',0):   # the outline of the sign alone, cut by whatever stands in front of it
    for o in D.objects:
        if o.type=='MESH' and o not in SGN: o.is_holdout=True
    C.scene.render.film_transparent=True; C.scene.cycles.use_denoising=False; C.scene.cycles.use_adaptive_sampling=False; mo=D.materials.new('mo'); C.view_layer.material_override=mo; C.scene.cycles.max_bounces=0
shoot(FO+'/'+E('SP_TAG','wide'),GR if E('SP_G',0) else None,E('SP_X',0.))
