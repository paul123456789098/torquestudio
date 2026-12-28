# eight game glasses hang in the dark at eight depths; nothing moves but the focus ring
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50)); LENS=85.; KW=27/LENS; KH=KW*9/16
#        depth   sx    sy    w    yaw pitch roll
PL=[(150, -.10, -.60, .285, 7,-2, .6),(208, 1.16,-.57, .262,-7, 1,-.8),(268, .60, .05, .240, 3, 2, .5),(335,-.34, .22, .205, 8,-1,-.7),(405, 1.33, .24, .205,-9, 2, .9),(485, .22, .68, .178, 4, 0,-.4),(580, .90, .74, .168,-4, 1, .6),(700, 1.50, .80, .140,-9,-1, .3)]
steel=m_chrome('fr',.16,(.62,.63,.65),.004); blk=m_plastic('bk',(.010,.010,.012),.45)
def glass(i):
    t=NT(f'gp{i}'); u=t.uv(); a=t.img(f'pl{i}.jpg',u); f=t.img('pl_lf.png',u,'Non-Color'); d=t.sep(t.img('glass_dirt.png',t.map(u,(.8,.95,1),(.03*i,.11*i,0)),'Non-Color').outputs[0]); st=t.M('MULTIPLY',t.M('POWER',t.M('MULTIPLY',f.outputs[0],1.6),1.3),E('SP_PE',1.55))
    return t.p(Base_Color=t.mix(t.M('MULTIPLY',d[1],.8),(.004,.004,.005),(.42,.38,.33)),Roughness=t.M('ADD',.02,t.M('MULTIPLY',d[0],.28)),Emission_Color=t.mix(1.,a.outputs[0],(1.,.83,.62),'MULTIPLY'),Emission_Strength=st,Normal=t.bump(t.noise(u,2.4,2.),.12,.35)).m
GRP=[]
for i,(d,sx,sy,w,yaw,pit,rol) in enumerate(PL):
    x,z=sx*KH*d,sy*KH*d; k=w*2*KW*d/60.; parts=[]
    me=D.meshes.new('g'); me.from_pydata([(-29.6,0,-21.6),(29.6,0,-21.6),(29.6,0,21.6),(-29.6,0,21.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for l,q in zip(uv.data,((.007,.009),(.993,.009),(.993,.991),(.007,.991))): l.uv=q
    g=link(D.objects.new('g',me)); me.materials.append(glass(i)); parts.append(g)
    parts.append(sweep('fr',rrpath(60.6,44.6,1.6,12),[(0,5.2),(0,-.55),(.06,-.72),(.20,-.80),(.86,-.80),(.98,-.72),(1.02,-.5),(1.02,5.2)],steel,40)); parts.append(slab('bb',rr(60.,44.,1.4,8),.5,0,y=5.2,mat=blk))
    for s in (-1,1):
        parts.append(tube('cb',[(s*22,2.2,22.2),(s*22,2.2,400)],.16,steel,4)); parts.append(cyl('nip',.55,2.2,(s*22,2.2,23.2),bev=.12,v=24,mat=steel)); parts.append(box('lug',(2.4,1.5,1.4),(s*22,2.2,22.3),.2,3,steel))
        for zz in (-15,0,15): q=lathe('sc',[(0,.10),(.24,.10),(.36,.05),(.40,0),(.40,-.1)],20,(0,0,0),'Y',steel,40); q.location=(s*29.9,-.8,zz); parts.append(q)
    e=link(D.objects.new(f'P{i}',None)); GRP.append(parts)
    for o in parts: o.parent=e
    e.location=(x,d,z); e.scale=(k,k,k); e.rotation_euler=(math.radians(pit),math.radians(rol),math.radians(yaw))
    lamp('sp',(0,-1,0),(.9,.75,.6),0,r=1)
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
rr_=random.Random(9)
for r in range(3):
    for i in range(5):
        d=1150+r*420; x=(-1.45+i*.62+r*.22)*KH*d; z=(.52+.10*math.cos((i-2)*.8)-r*.17)*KH*d; sphere('pd',12.5,(x,d,z),emat(f'pd{r}{i}',COLS[i],6.),40,20); lamp('pp',(x,d,z),COLS[i],90000,r=12)
fl=NT('flo'); u=fl.n('NewGeometry').outputs['Position']; n=fl.noise(u,.02,5.,.6); fm=fl.p(Base_Color=(.02,.022,.03),Roughness=fl.ramp(n,.35,.7,.08,.3),Coat_Weight=.4,Coat_Roughness=.06,Normal=fl.bump(fl.noise(u,.012,2.),2.,.2)).m; box('floor',(6000,6000,4),(0,2400,-172),mat=fm); box('wb',(6000,4,1200),(0,2700,300),mat=m_plastic('wb',(.008,.016,.05),.4))
# work light from the left so the frames and cables have an edge
lamp('k',(-260,60,150),(.45,.65,1.),110000,kind='AREA',size=(60,200),tgt=(60,330,0)); lamp('k2',(330,40,120),(1.,.55,.28),70000,kind='AREA',size=(60,200),tgt=(60,330,0)); lamp('tp',(60,330,330),(1.,.86,.7),160000,kind='AREA',size=(260,500),tgt=(60,330,0))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.034,1); w.node_tree.nodes['Background'].inputs[1].default_value=.3
camera((0,0,0),(0,100,0),LENS,E('SP_N',1.3),(0,268,0),54.,9,1.,.3); cam=C.scene.camera
dep=[p[0]-2 for p in PL]
def setf(t):
    i=min(6,int(t)); f=t-i; f=f*f*(3-2*f); d=1/((1-f)/dep[i]+f/dep[i+1]); cam.data.dof.focus_distance=d; cam.data.lens=LENS*(1+.020*(t/7.-.5))
tag=E('SP_TAG','plates')
if E('SP_LAY',0):   # every glass on its own, sharp, with alpha: the lens is put on in the page
    from bpy_extras.object_utils import world_to_camera_view as wc
    KX_=1.3; cam.data.dof.use_dof=False; sc=C.scene; cam.data.sensor_width*=KX_; sc.render.resolution_x=round(sc.render.resolution_x*KX_/8)*8; sc.render.resolution_y=round(sc.render.resolution_x*9/16); ex=lambda u: (u-.5)*KX_+.5; C.view_layer.update(); J_=[]; al=[o for o in D.objects if o.type in('MESH','CURVE')]
    for o in al: o.visible_camera=False
    sc.render.film_transparent=True; sc.render.use_border=True; sc.render.use_crop_to_border=True; os.environ['SP_EXR']='1'
    for i,parts in enumerate(GRP):
        v=[wc(sc,cam,o.matrix_world@Vector(c)) for o in parts if not o.name.startswith('cb') for c in o.bound_box]; m=.004; x0,x1=max(0,min(p.x for p in v)-m),min(1,max(p.x for p in v)+m); y0=max(0,min(p.y for p in v)-m); y1=min(1,max(p.y for p in v)+m)
        for o in parts: o.visible_camera=True
        sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=x0,x1,y0,y1; shoot(FO+f'/{tag}/l{i}',None,0.); J_.append(dict(d=PL[i][0],b=[ex(x0),ex(y0),ex(x1),ex(y1)]))
        for o in parts: o.visible_camera=False
    lm=[]
    for o in D.objects:
        if o.name.startswith('pd') and o.type=='MESH': c=wc(sc,cam,o.location); lm.append([ex(c.x),ex(c.y),o.location.y,12.5])
    json.dump(dict(pl=J_,lamps=lm,lens=LENS,sensor=54.),open(FO+f'/{tag}/lay.json','w'))
    for o in al:
        if not any(o in q for q in GRP) and not o.name.startswith('pd'): o.visible_camera=True
    sc.render.film_transparent=False; sc.render.use_border=False; cam.data.sensor_width/=KX_; sc.render.resolution_x=W; sc.render.resolution_y=H; cam.data.dof.use_dof=True; setf(2.); sc.render.resolution_percentage=round(100*1440/W); shoot(FO+f'/{tag}/bg',None,0.);
if E('SP_LAY',0): pass
elif not E('SP_F0',-1)>=0:
    for t in [float(v) for v in E('SP_T','2').split(',')]: setf(t); shoot(FO+f'/{tag}_{t:g}',None,E('SP_X',0.))
else:
    sc=C.scene; sc.render.image_settings.media_type='IMAGE'; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.image_settings.exr_codec='DWAA'; N=E('SP_N8',71); import time
    for f in range(E('SP_F0',0),E('SP_F1',N),E('SP_FS',1)):
        p=FO+f'/{tag}/{f:03d}.exr'
        if os.path.exists(p): continue
        t0=time.time(); setf(7.*f/(N-1)); sc.render.filepath=p; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t0,1),flush=True)
