# WORKS WITH: the face of one rack, nine servers, each carries the name of something you already run
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); W_=g_.get('W',760); H_=g_.get('H',412); S_=g_.get('S',0); TAG=g_.get('TAG','nm')
from fx import *
import racks,rack
UU_=44.45; U0=20; NAMES=['OpenTelemetry','Kubernetes','Postgres','Kafka','Redis','gRPC','Slack','Linear','PagerDuty']
def flat(txt,size,mt,font='SG600.ttf',al='LEFT',res=8):
    cu=D.curves.new('t','FONT'); cu.body=txt; cu.font=D.fonts.load(HERE+'/'+font); cu.size=size*U; cu.align_x=al; cu.fill_mode='FRONT'; cu.resolution_u=res; o=D.objects.new('t',cu); link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(MATS[mt]); return me
def mats():
    surf('face',(.62,.595,.53),.36,smudge=.05,dust=.03,scr=.07,finger=.06,tile=380,orange=.12,edge=.45,ecol=(.26,.25,.23),dcol=(.30,.28,.25),var=.07,coat=.12); surf('lidg',(.33,.335,.345),.34,.55,smudge=.08,dust=.06,scr=.20,finger=.12,tile=480,edge=.25,ecol=(.65,.65,.65)); surf('nprint',(.016,.016,.018),.5,smudge=.04,dust=.02,tile=120); surf('hole',(.003,.003,.0035),.8); surf('bar',(.50,.50,.51),.26,1,smudge=.10,scr=.4,finger=.15,tile=90); emit('okled',(.10,1.,.34),g_.get('LEDK',26.),(.02,.06,.03)); surf('ledring',(.05,.05,.052),.3,smudge=.05)
def server():
    """1U with a plain face for a name, a honeycomb for the air and a pull bar"""
    G=Group('nsrv'); h=43.6; zc=UU_/2; vx,vw=96.,118.
    G.add(plate([rr(482.6,h,1.8,0,zc,5),rr(vw,33.6,3.,vx,zc,6),circ(3.6,186,zc,28)],3.,.55,3,'XZ',(0,0,0)),'face'); G.add(rack.hexgrille(round((vw-4)/5.),7,5.0,2.1,3.2,vx,zc,1.0),'face'); G.add(box(vw+4,1,36,0,1,(vx,16.,zc)),'hole')
    rack.ears(G,h)
    G.add(tube(racks.cat([(209,0,zc-13.5),(209,-17,zc-13.5),(209,-22,zc-9.5),(209,-22,zc+9.5),(209,-17,zc+13.5),(209,0,zc+13.5)],10),3.1,18),'bar')
    for s in(-1,1): G.add(cyl(5.2,1.4,.4,28,'Y',(209,-.7,zc+s*13.5)),'bar')
    G.add(lathe([(4.6,0),(4.6,-1.1),(3.9,-1.6),(3.2,-1.2)],32,'Y',(186,0,zc),caps=False),'ledring')
    G.add(openfront(box(439,597,40.6,.9,2,(0,302,zc-.3))),'lidg'); G.add(plate([rr(438.6,585,2.,0,300,5)]+[circ(3.1,sx*206,y,18) for sx in(1,-1) for y in(40,300,560)],1.3,.4,2,'XY',(0,0,zc+20.9)),'lidg')
    for y in(40,300,560):
        for sx in(1,-1): G.add(screw(2.7,.9,(sx*206,y,zc+20.6),'Z'),'steel')
    for sx in(1,-1): G.add(box(2.6,590,9,.5,2,(sx*220.6,300,9.)),'bar')
    o=G.build(angle=36); L=Group('nled'); L.add(lathe([(3.2,-1.0),(2.4,-1.9),(1.2,-2.4),(0,-2.5)],28,'Y',(186,0,zc),caps=False),'okled'); return o,L.build(angle=60)
def build(slide):
    reset(); racks.mats(); racks.kit(); mats(); c=racks.make(401,'rackN',keep=(U0,U0+9),calm=1); inst(c,(0,0,0)); c2=racks.make(402,'rackM',calm=1); inst(c2,(-612,0,0)); inst(c2,(612,0,0))
    G=Group('bk'); G.add(box(3000,40,2600,0,1,(0,900,1100)),'hole'); G.build(); s,l=server(); B=[]
    for k,n in enumerate(NAMES):
        z=racks.ZU+(U0+8-k)*UU_; d=slide*(g_.get('D0',22.)+g_.get('D1',19.)*k); q=link(D.objects.new('nm',flat(n,30.5,'nprint')))
        a=link(D.objects.new('sv',s.data)); w=a.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; b=link(D.objects.new('lb',l.data)); a.location=b.location=Vector((0,-d,z))*U; q.matrix_world=Matrix.Translation(Vector((-213,-d-.09,z+11.1))*U)@Matrix.Rotation(math.pi/2,4,'X')
        for o in(a,b,q): o.pass_index=k+1
        B.append((a,b,q))
    s.hide_render=l.hide_render=True; return B
def light(B):
    zc=racks.ZU+(U0+4.5)*UU_; K=[area((900,-1500,zc+1150),(40,0,zc-20),(520,520),g_.get('KEY',150.),(1.,.90,.77),math.radians(g_.get('SPR',44)))]; group('sun',K)
    S=[area((-1500,-1700,zc+500),(0,0,zc),(1500,1300),g_.get('SKY',60.),(.60,.78,1.),math.radians(120)),area((300,-700,zc-900),(0,0,zc),(900,300),g_.get('LOW',12.),(1.,.86,.70),math.radians(120))]; group('sky',S); group('glow',[b for a,b,q in B])
def cam():
    FW=g_.get('FW',934.); mm=g_.get('MM',60.); d=mm/36*FW; zc=racks.ZU+(U0+4.5)*UU_; xf=g_.get('XF',-161.6); x=g_.get('CX',-400.); z=zc+g_.get('CZ',300.); return lens((x,-d,z),(x,0,z),mm,g_.get('F',6.3),(0,-60,zc),((xf-x)/FW,(zc-z)/FW))
if g_.get('RUN',1):
    B=build(g_.get('SLIDE',0.)); light(B); cam(); out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    elif S_: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
