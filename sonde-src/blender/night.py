# the night set: an empty hall, moonlight through a tall window behind the camera, one lamp in the rack
from look import *
import bed,export
HALL=dict(x0=-2400,x1=2700,y0=-3000,y1=1750,h=3400)
def hall():
    mat('hfloor',(.20,.21,.22),0,.42); mat('hwall',(.42,.43,.44),0,.9); H=HALL; G=Group('hallfloor'); G.add(box(H['x1']-H['x0'],H['y1']-H['y0'],10,0,1,((H['x0']+H['x1'])/2,(H['y0']+H['y1'])/2,-5)),'hfloor'); F=G.build()
    W={}
    for n,s,at in(('back',(H['x1']-H['x0'],10,H['h']),((H['x0']+H['x1'])/2,H['y1']+5,H['h']/2)),('left',(10,H['y1']-H['y0'],H['h']),(H['x0']-5,(H['y0']+H['y1'])/2,H['h']/2)),('right',(10,H['y1']-H['y0'],H['h']),(H['x1']+5,(H['y0']+H['y1'])/2,H['h']/2))):
        G=Group('wall_'+n); G.add(box(*s,0,1,at),'hwall'); W[n]=G.build()
    # front wall with the window: 2 x 4 panes
    G=Group('wall_front'); panes=[rr(470,600,4,-1950+c*520,1260+r*650,2) for c in range(3) for r in range(3)]
    G.add(plate([rr(H['x1']-H['x0'],H['h'],1,(H['x0']+H['x1'])/2,H['h']/2,1)]+panes,60,0,1,'XZ',(0,H['y0']-60,0)),'hwall'); W['front']=G.build(); G=Group('ceil'); G.add(box(H['x1']-H['x0'],H['y1']-H['y0'],10,0,1,((H['x0']+H['x1'])/2,(H['y0']+H['y1'])/2,H['h']+5)),'hwall'); W['ceil']=G.build()
    return F,W
MOON=Vector((.40,.80,-.40)).normalized()
def lights_night(k=1.0):
    s=D.lights.new('moon','SUN'); s.energy=5.2*k; s.angle=.02; s.color=(1,1,1); o=D.objects.new('moon',s); bpy.context.scene.collection.objects.link(o); o.rotation_euler=MOON.to_track_quat('-Z','Y').to_euler()
    a=area((-1500,-2700,1900),(0,300,500),(1500,1300),1100*k); b=area((1900,900,1700),(0,300,450),(500,1500),520*k); return [o,a,b]
def lamp(k=1.0,col=(1,1,1)):
    x,y,z,r=bed.LAMP; p=MATS['opal'].node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=60*k
def leds(R,k=1.0,col=(1,1,1),only=None):
    L=[]
    for n,o in R['blades'].items():
        l=D.lights.new('led_'+n,'AREA'); l.shape='RECTANGLE'; l.size=3.28; l.size_y=.34; l.energy=9*k; l.color=col; q=D.objects.new('led_'+n,l); bpy.context.scene.collection.objects.link(q); q.parent=o; q.location=(0,-.6*U,UU_/2*U); q.rotation_euler=(math.pi/2,0,math.pi) if False else Vector((0,-1,0)).to_track_quat('-Z','Z').to_euler(); q.visible_camera=False; L.append(q)
    return L
UU_=44.45
def scene(state='N'):
    P,Q=export.all_parts(); R={'P':P,'blades':{}}
    for o in Q.values(): D.objects.remove(o)
    P['clock'].location.z=rack.uz(rack.CLOCK_U)*U; P['ledger'].location.z=rack.uz(0)*U
    for n in('bedframe','room','props','globe','duvetN','pillowN','sock','duvetM','pillowM','mug'): P[n].location.z=rack.uz(rack.BED_U)*U
    for k,n in enumerate(rack.SERV):
        o=P['blade'] if k==0 else P['blade'].copy()
        if k: bpy.context.scene.collection.objects.link(o)
        o.name='blade_'+n; o.location.z=rack.uz(rack.BLADE_U[n])*U; R['blades'][n]=o
    for c,x in(('d4',-166),('d0',-112)): P[c].location=(x*U,-2*U,(rack.uz(0)+UU_-23.5)*U)
    P['plug'].hide_render=True
    for n in('duvetM','pillowM','mug'): P[n].hide_render=(state!='M')
    for n in('duvetN','pillowN','sock'): P[n].hide_render=(state=='M')
    return R
def slide(R,t=1.0):
    for n,o in R['blades'].items(): o.location.y=-rack.slide_mm(n)*t*U
    P=R['P']; P['ledger'].location.y=-rack.slide_mm('ledger-db')*t*U
    for c in('d4','d0'): P[c].location.y=(-2-rack.slide_mm('ledger-db')*t)*U
