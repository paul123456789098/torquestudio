# THE JOINT BETWEEN TWO SHOTS, 3: an old crane girder of the turbine hall passes close to the lens. Riveted steel, a hundred years of paint
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import racks,random,numpy as np
g_=globals(); W_=g_.get('W',1440); H_=g_.get('H',270); S_=g_.get('S',48); TAG=g_.get('TAG','bm')
import fx as _fx; _fx.G_BORDER=g_.get('BORDER')
VW_=2562.; L_=3100.; H=300.                                      # width in view, length, height of the web
def old_paint(name,col,letter=None):
    """brush paint over red lead over steel. Chips at rivets and edges, rust runs, soot on top"""
    m,g,o=new(name); v=g('ShaderNodeTexCoord',out=3); s=tex(g,'smudge',v,900); d=tex(g,'dust',v,420,.2); gr=tex(g,'grime',v,760,.3); sc=tex(g,'scratch',v,380,.7)
    n=g('ShaderNodeTexNoise',{'Vector':v,'Scale':3.1,'Detail':9.,'Roughness':.66,'Distortion':.3}); fine=g('ShaderNodeTexNoise',{'Vector':v,'Scale':17.,'Detail':5.,'Roughness':.6}); run=g('ShaderNodeTexNoise',{'Vector':g('ShaderNodeMapping',{'Vector':v,'Scale':(1.,1.,.055)}),'Scale':8.5,'Detail':4.,'Roughness':.62})
    ao=g('ShaderNodeAmbientOcclusion',{'Distance':.16},samples=6,out=1); nook=g.ramp(ao,.45,.92,1.,0.)
    bv=g('ShaderNodeBevel',{'Radius':.028},samples=4); ge=g('ShaderNodeNewGeometry',out=1); dt=g('ShaderNodeVectorMath',{0:bv,1:ge},operation='DOT_PRODUCT',out=1); edge=g.ramp(g.m('SUBTRACT',1.,dt),.02,.26)
    chip=g.m('ADD',g.m('ADD',(n,0),g.m('MULTIPLY',g.m('SUBTRACT',(fine,0),.5),.26)),g.m('ADD',g.m('MULTIPLY',edge,.24),g.m('MULTIPLY',nook,.085))); bare=g.ramp(chip,.690,.706); lead=g.ramp(chip,.662,.674)
    paint=g.mix(g.ramp(s,.25,.8),tuple(x*.80 for x in col),col); paint=g.mix(g.m('MULTIPLY',g.ramp((fine,0),.35,.75),.22),paint,tuple(min(1,x*1.35+.02) for x in col))
    if letter: paint=letter(g,v,paint)
    rust=g.mix(g.ramp((fine,0),.3,.7),(.052,.020,.010),(.17,.062,.022)); c=g.mix(lead,paint,(.20,.048,.022)); c=g.mix(bare,c,rust)
    st=g.m('MULTIPLY',g.ramp((run,0),.54,.76),g.ramp((n,0),.38,.62)); c=g.mix(g.m('MULTIPLY',st,.62),c,(.105,.045,.020)); c=g.mix(g.m('MULTIPLY',nook,.62),c,(.030,.022,.017)); up=g('ShaderNodeSeparateXYZ',{0:ge},out=2); k=g.m('MULTIPLY',g.m('MULTIPLY',g.m('ADD',(d,0),.30),g.m('ADD',.16,g.m('MULTIPLY',g.m('MAXIMUM',up,0.),1.1))),.95,clamp=True); c=g.mix(k,c,(.27,.245,.215))
    r=g.m('ADD',.40,g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',s,.5),.5),g.m('ADD',g.m('MULTIPLY',lead,.34),g.m('MULTIPLY',k,.35)))); h=g.m('ADD',g.m('MULTIPLY',lead,-1.),g.m('ADD',g.m('MULTIPLY',(fine,0),.50),g.m('MULTIPLY',sc,-.35))); b=g('ShaderNodeBump',{'Height':h,'Strength':.55,'Distance':.0060}); p=g('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':g.m('MINIMUM',g.m('MAXIMUM',r,.18),1.),'Metallic':g.m('MULTIPLY',bare,.25),'Normal':b,'Specular IOR Level':.45}); g.put(o,'Surface',p)
def flat(txt,size,mt,font='SG600.ttf',align='LEFT'):
    cu=D.curves.new('t','FONT'); cu.body=txt; cu.font=D.fonts.load(HERE+'/'+font); cu.size=size*U; cu.align_x=align; cu.fill_mode='FRONT'; cu.resolution_u=6; o=D.objects.new('t',cu); link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(MATS[mt]); return me
def build(seed=5):
    rn=random.Random(seed); r=np.random.default_rng(seed); racks.mats(); old_paint('girder',(.175,.215,.205)); old_paint('mark',(.62,.60,.53)); surf('zinc',(.55,.56,.55),.42,1,smudge=.16,scr=.5,dust=.6,tile=180); surf('tagm',(.70,.52,.16),.45,dust=.4,scr=.5,tile=120)
    G=Group('web'); G.add(box(L_,12,H-4,.8,1,(0,0,H/2)),'girder')
    # flange angles and cover plates
    for z,s in((H,-1),(0,1)):
        G.add(box(L_,10,92,2.2,3,(0,-11,z+s*46)),'girder'); G.add(box(L_,92,10,2.2,3,(0,-52,z-s*0+s*5)),'girder'); G.add(box(L_,214,12,2.,3,(0,0,z-s*6.2)),'girder'); G.add(box(L_,10,92,2.,2,(0,11,z+s*46)),'girder')
    R=[(0,8.6),(3.2,8.3),(6.4,7.2),(9.2,5.1),(10.9,2.5),(11.6,.6),(12.2,0)]; riv=lambda x,y,z:G.add(lathe([(a,-b) for a,b in R][::-1],20,'Y',(0,0,0),False),'girder',tr(x+rn.uniform(-.7,.7),y,z+rn.uniform(-.7,.7)))
    P=78.; n=int(L_/P)
    for i in range(n):
        x=-L_/2+P*(i+.5)
        for z in(H-30,H-66,30,66): riv(x+(P/2 if z in(H-66,66) else 0),-16.4,z)
        for z,sg in((H+6.4,1),): pass
    # stiffeners every so often, a splice in one bay
    for x in(-1170,-560,60,700,1310):
        G.add(box(10,84,H-26,1.6,2,(x,-58,H/2)),'girder'); G.add(box(74,9,H-196,1.6,2,(x+36,-11,H/2)),'girder')
        for z in(H/2-38,H/2,H/2+38): riv(x+46,-15.9,z)
    G.add(box(330,11,104,1.8,2,(-300,-12,H/2)),'girder')
    for i in range(6):
        for z in(H/2-32,H/2+32): riv(-300-137.5+55*i,-18,z)
    G.build(angle=36)
    t=link(D.objects.new('t1',flat('SWL 10 t',86,'mark'))); t.matrix_world=tr(205,-6.35,H/2-30)@Matrix.Rotation(math.pi/2,4,'X'); t=link(D.objects.new('t2',flat('2',118,'mark'))); t.matrix_world=tr(-930,-6.35,H/2-41)@Matrix.Rotation(math.pi/2,4,'X')
    # what this century added: patch leads clipped along the lower flange, some of them over the top
    G=Group('new'); xs=np.linspace(-L_/2,L_/2,64)
    def lead(y,z,m,q,ph,a=3.): G.add(tube([(x,y+1.2*math.sin(x/190+ph),z+a*abs(math.sin((x+610+ph*9)/305*math.pi/2))*-1+a) for x in xs],q,14),m)
    for k,(m,q) in enumerate((('cblack',5.2),('corange',3.2),('cblue',3.2),('corange',3.2),('cblack',5.2),('cgrey',3.8),('cblue',3.2))): lead(-24-k*8.6,17.2+q*.3,m,q,k*1.3,1.6)
    for x in(-1240,-880,-320,330,980): G.add(box(16,74,5,1.4,2,(x,-51,26)),'zinc'); G.add(cyl(5,5,.6,6,'Z',(x,-88,29)),'steel')
    for x,w,m,q in((-760,64,'corange',3.2),(-742,60,'corange',3.2),(486,-70,'cblue',3.2),(505,-66,'cblack',5.2),(1120,40,'cgrey',3.8)):
        y=-112-rn.uniform(0,5); G.add(tube(racks.cat([(x-w,96,H+12.5+q),(x-w*.6,0,H+12.5+q),(x-w*.3,-94,H+12.5+q),(x-w*.2,-107-q,H+9),(x-w*.14,y,H-16),(x,y+3,H-90),(x+w*.1,y+7,H/2),(x+w*.2,y+3,70),(x+w*.3,y,10),(x+w*.4,-107-q,-9),(x+w*.52,-94,-12.5-q),(x+w*.7,0,-12.5-q),(x+w,96,-12.5-q)],8),q,14),m)
    G.build(angle=50)
    M=tr(985,-24,H/2-8)@rot(4,'Y'); G=Group('tag'); G.add(plate([rr(96,44,4,0,0,6)],1.6,.3,2,'XZ',(0,0,0)),'tagm',M); G.build(angle=40); t=link(D.objects.new('t3',flat('No. 2  1912',15,'blackface','SG500.ttf','CENTER'))); t.matrix_world=M@tr(0,-1.2,-5)@Matrix.Rotation(math.pi/2,4,'X')
if g_.get('RUN',1):
    reset(); build(); s=bpy.context.scene; s.render.film_transparent=True
    a=area((-1500,-520,1150),(-200,-20,180),(900,700),2500.,(1,1,1)); a2=area((1500,-420,1200),(500,-20,160),(1200,500),1250.,(1,1,1)); b=area((400,-560,-900),(100,-20,120),(2600,420),1500.,(1,1,1)); c=area((0,-2700,900),(0,0,140),(2800,700),520.,(1,1,1)); e=area((-300,-2400,-700),(0,0,120),(2600,600),300.,(1,1,1)); group('top',[a,a2,c]); group('low',[b,e])
    zc=g_.get('ZC',150.); o=lens((0,-9000,zc),(0,0,zc),36*9000/VW_,.95,focus=(0,-20,zc))
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,depth=False,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
