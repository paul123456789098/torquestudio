# the grill bar behind the viewer: what the glazed wall, the glass and the chrome reflect
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille'))
import importlib,sp; importlib.reload(sp); from sp import *
MODE=os.environ.get('SP_MODE','day')
def build():
    reset(); newmats(); sc=gpu(192)
    X0,X1,Y1,H=-380,360,-560,312
    wal=M('plaster',(.72,.69,.62),0,.85); cei=M('ceil',(.8,.79,.75),0,.9); steel=M('steel',(.62,.63,.64),1,.28); dark=M('dark',(.035,.03,.028),0,.45)
    teak=M('teak',(.28,.13,.055),0,.42); white=M('lam',(.8,.79,.76),0,.3); blue=M('blue',(.012,.055,.33),0,.35); yel=M('yel',(.85,.42,.01),0,.4); chrome=M('chrome',(.85,.85,.85),1,.08)
    # floor: checker terrazzo
    fl=M('floor',(.5,.48,.44),0,.25); nt=fl.node_tree; ch=nt.nodes.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value=18; ch.inputs['Color1'].default_value=(.46,.44,.4,1); ch.inputs['Color2'].default_value=(.10,.12,.16,1)
    nt.links.new(ch.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    box('floor',(X1-X0,-Y1+300,4),((X0+X1)/2,(Y1-300)/2+0,-2),mat=fl)
    box('ceiling',(X1-X0,-Y1,4),((X0+X1)/2,Y1/2,H+2),mat=cei)
    wl=box('wl',(8,-Y1,H),(X0-4,Y1/2,H/2),mat=wal); boolean(wl,box('c',(60,430,176),(X0-4,-245,172)))
    fr2=M('frame',(.03,.05,.10),0,.35)
    for y in (-30,-173,-317,-460): box('smv',(7,5,182),(X0-3,y,172),.6,2,fr2)
    for z in (84,214,260): box('smh',(7,435,5),(X0-3,-245,z),.6,2,fr2)
    box('ssill',(34,460,4),(X0+16,-245,81),.8,2,teak)
    f2=box('facade2',(20,2600,900),(-2000,-600,450),mat=M('fac2',(.52,.50,.46),0,.9,emit=(.55,.52,.46),es=0)); f2.visible_shadow=False
    for i in range(12):
        for j in range(3): _=box('fw2',(8,92,150),(-1988,-1700+i*196,300+j*240),1,2,M('wh',(.75,.73,.68),0,.7)); _.visible_shadow=False; _=box('fg2',(8,76,134),(-1984,-1700+i*196,300+j*240),mat=M('gw',(.05,.07,.10),0,.1)); _.visible_shadow=False
    box('wr',(4,-Y1,H),(X1+2,Y1/2,H/2),mat=wal)
    # front wall is the page itself: light tile tone so the bounce is right
    box('page',(X1-X0,2,H),((X0+X1)/2,1,H/2),mat=M('tile',(.70,.69,.65),0,.2))
    # window wall with openings
    win=(-150,190,78,262); door=(-330,-230,0,238)
    w=slab('ww',[(X0,0),(X1,0),(X1,H),(X0,H)],8,0,holes=[[(win[0],win[2]),(win[1],win[2]),(win[1],win[3]),(win[0],win[3])]],y=0,mat=wal); w.location.y=Y1
    cut=box('c',(door[1]-door[0],60,door[3]*2),((door[0]+door[1])/2,Y1-4,0)); boolean(w,cut)
    fr=M('frame',(.03,.05,.10),0,.35)
    for x in (win[0],-37,77,win[1]): box('mv',(5,7,win[3]-win[2]+6),(x,Y1-3,(win[2]+win[3])/2),.6,2,fr)
    for z in (win[2],220,win[3]): box('mh',(win[1]-win[0]+5,7,5),((win[0]+win[1])/2,Y1-3,z),.6,2,fr)
    for x in (door[0]+3,door[1]-3): box('dv',(8,6,door[3]),(x,Y1-3,door[3]/2),.6,2,fr)
    for z in (8,110,door[3]-3): box('dh',(door[1]-door[0],6,9),((door[0]+door[1])/2,Y1-3,z),.6,2,fr)
    box('sill',(win[1]-win[0]+30,34,4),((win[0]+win[1])/2,Y1+16,win[2]-3),.8,2,teak)
    # counter along the left wall, menu light box over it
    box('counter',(70,330,92),(X1-60,-270,46),1,2,steel); box('top',(78,336,5),(X1-62,-270,95),1,3,white)
    for i in range(7): box('seam',(1,1.2,86),(X1-95.4,-120-i*50,46),mat=dark)
    menu=M('menu',(.9,.88,.8),0,.5,emit=(1,.86,.62),es=0)
    box('mb',(16,250,52),(X1-30,-270,214),1.2,3,dark); box('mf',(1,244,46),(X1-38.6,-270,214),mat=menu)
    rnd=random.Random(3)
    for r in range(5):
        y=-155
        while y>-385:
            L=rnd.uniform(6,22); box('l',(.6,L,4.2),(X1-39.4,y-L/2,230-r*8.4),mat=dark if rnd.random()>.2 else blue); y-=L+rnd.uniform(3,9)
    # shelves, bottles, coffee machine: small things that make the reflections read as a real place
    box('shelf',(24,200,2.4),(X1-14,-270,158),.4,2,teak)
    for i in range(16):
        c=[blue,yel,white,chrome,teak][i%5]; cyl('b',3.2,rnd.uniform(14,24),(X1-14,-180-i*12,170),bev=.6,v=24,mat=c)
    box('cm',(46,56,44),(X1-60,-180,120),2,4,chrome); box('cm2',(30,60,30),(X1-58,-330,112),2,4,blue)
    # table and stools
    for (x,y) in ((-190,-330),(-60,-440),(-280,-470)):
        cyl('tt',38,3,(x,y,74),bev=.8,mat=teak); cyl('tl',3.4,72,(x,y,37),mat=chrome); cyl('tf',22,2,(x,y,1),bev=.6,mat=chrome)
        for a in (30,150,270):
            sx,sy=x+62*math.cos(math.radians(a)),y+62*math.sin(math.radians(a)); cyl('st',17,6,(sx,sy,47),bev=2,mat=blue); cyl('sl',2.2,45,(sx,sy,22),mat=chrome); cyl('sf',17,1.6,(sx,sy,.8),bev=.5,mat=chrome)
    # pendant globes
    globals()['_mats']=sp._mats; glob=M('globe',(.92,.9,.84),0,.25,emit=(1,.72,.42),es=0)
    for i in range(5):
        x=-240+i*120; cyl('cord',.35,H-226,(x,-255,(H+240)/2),v=12,mat=dark); cyl('cap',3.4,6,(x,-255,241),bev=.8,mat=chrome); sphere('gl',14.5,(x,-255,224),glob)
    # street: opposite facade, pavement
    fac=M('fac',(.62,.36,.13),0,.9,emit=(.62,.36,.13),es=0); f_=box('facade',(2400,20,900),(0,-2100,450),mat=fac); f_.visible_shadow=False
    gw=M('gw',(.05,.07,.10),0,.1); wh=M('wh',(.75,.73,.68),0,.7)
    for i in range(12):
        for j in range(3): _=box('fw',(92,8,150),(-1080+i*196,-2088,300+j*240),1,2,wh); _.visible_shadow=False; _=box('fg',(76,8,134),(-1080+i*196,-2084,300+j*240),mat=gw); _.visible_shadow=False
    box('fshop',(2400,30,250),(0,-2080,125),mat=M('shop',(.16,.20,.18),0,.6)); box('street',(4200,1600,4),(0,-1380,-6),mat=M('asph',(.13,.13,.135),0,.8))
    # window lettering seen from inside
    return sc,menu,glob,gw,fac
def setE(m,s): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=s
def world(col,s):
    w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*col,1); w.node_tree.nodes['Background'].inputs[1].default_value=s; return w
def pano(path,w=2048,spp=256,loc=(0,-16,150)):
    c=D.cameras.new('p'); c.type='PANO'; 
    try: c.panorama_type='EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
    o=link(D.objects.new('p',c)); o.location=loc; o.rotation_euler=(math.radians(90),0,math.radians(180)); bpy.context.scene.camera=o   # centre of the image looks into the room (-y)
    c.clip_start=1; c.clip_end=1e5
    sc=bpy.context.scene; sc.cycles.samples=spp; sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x=.25; sc.render.border_max_x=.75; sc.render.border_min_y=0; sc.render.border_max_y=1; render(path,w,w//2,'OPEN_EXR')
sc,menu,glob,gw,fac=build()
N=int(os.environ.get('SP_W','2048')); S=int(os.environ.get('SP_S','256'))
which=os.environ.get('SP_WHICH','day,night').split(',')
if 'day' in which:
    world((.42,.60,.95),1.25); setE(menu,0); setE(glob,0); setE(fac,.9); setE(_mats['fac2'],1.15)
    s=D.lights.new('sun','SUN'); s.energy=12; s.angle=math.radians(.6); s.color=(1,.78,.52); so=link(D.objects.new('sun',s))
    # sun comes through the window toward the page, going right and down
    d=Vector((.80,.48,-.36)).normalized(); so.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    pano(OUT+'/pano_day.exr',N,S); D.objects.remove(so)
if 'night' in which:
    world((.012,.022,.06),.6); setE(fac,0); setE(_mats['fac2'],0); setE(menu,3.2); setE(glob,16); setE(gw,0)
    for i in (1,4,6,9): 
        l=area('fwl',(-1080+i*196,-2060,300+240*(i%3)),(-1080+i*196,0,300),(70,120),90000,(1,.62,.28))
    area('streetlamp',(-500,-1500,560),(-300,-1200,0),(40,40),900000,(1,.6,.28)); area('streetlamp2',(600,-1500,560),(500,-1200,0),(40,40),700000,(1,.6,.28))
    pano(OUT+'/pano_night.exr',N,S)
print('ROOM DONE',flush=True)
