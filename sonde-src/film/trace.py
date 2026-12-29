# TRACE: the camera has moved to the left row. Nine services slide out of one rack, each by the time it took
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import racks,hall,bedset,rack,random
g_=globals(); import fx as _fx; _fx.G_BORDER=g_.get('BORDER'); MS=.140; Y_T=4600+300+3*606; HK=(20,30)
exec(open(HERE+'/n1.py').read().split("if g_.get('RUN',1):")[0].split('from fx import *')[1])
def flat(txt,size,mt,font='SG500.ttf',align='LEFT'):
    cu=D.curves.new('t','FONT'); cu.body=txt; cu.font=D.fonts.load(HERE+'/'+font); cu.size=size*U; cu.align_x=align; cu.fill_mode='FRONT'; cu.resolution_u=4; o=D.objects.new('t',cu); link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(MATS[mt]); return me
def side(parent,name,ms,h,ledger=False):
    """silkscreen on the side that the camera sees (local -x): a scale that reads the time at the rack face, the name near the front"""
    x=-220.9; z=h-4.; G=Group('rule_'+name); t=0
    while t*MS<585:
        L=9.5 if t%1000==0 else 6.2 if t%500==0 else 3.4; G.add(box(.12,1.0 if t%1000==0 else .7,L,0,1,(x,t*MS+1,z-L/2)),'print'); t+=100
    G.add(box(.12,585,.8,0,1,(x,292,z+.1)),'print'); o=G.build(); o.parent=parent; out=[o]
    M0=Matrix(((0,0,-1,0),(-1,0,0,0),(0,1,0,0),(0,0,0,1)))        # flat text -> faces -x, reads along -y (left to right for the camera)
    for t in range(1000,4001,1000):
        q=D.objects.new('n',flat(f'{t//1000} s',9.4,'print','SG600.ttf','LEFT')); link(q); q.parent=parent; q.matrix_local=Matrix.Translation(Vector((x-.05,t*MS-1.5,z-11))*U)@M0; out.append(q)
    q=D.objects.new('n',flat(name,18.5 if not ledger else 30.,'print','SG600.ttf')); link(q); q.parent=parent; q.matrix_local=Matrix.Translation(Vector((x-.05,127 if not ledger else 165,15.6 if not ledger else 24))*U)@M0; out.append(q); return out
def hero_rack(sx=-1,y=Y_T,slide=0.,row='trace'):
    c=racks.make(777,'rackT',keep=HK,calm=30); rz=math.pi/2 if sx==-1 else -math.pi/2; inst(c,(sx*hall.AIS,y,0),rz); c2=racks.make(779,'rackU',calm=27); inst(c2,(sx*hall.AIS,y-606,0),rz); c3=racks.make(781,'rackV',calm=31); inst(c3,(sx*hall.AIS,y+606,0),rz)
    E=D.objects.new('T',None); link(E); E.location=(sx*hall.AIS*U,y*U,0); E.rotation_euler=(0,0,rz); B={}
    surf('print',(.82,.81,.76),.6,smudge=.06); surf('bladeh',(.125,.128,.134),.36,smudge=.09,dust=.35,scr=.45,finger=.18,tile=360,orange=.5,edge=.35,ecol=(.34,.34,.34))
    def dark(me):
        me=me.copy()
        for i,m in enumerate(me.materials):
            if m and m.name=='blade': me.materials[i]=MATS['bladeh']
        return me
    HB=dark(racks.KIT['srv'][0].data)
    for k,n in enumerate(rack.SERV):
        o=D.objects.new('b_'+n,HB); link(o); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; o.parent=E; u=HK[0]+9-k; o.location=(0,-rack.SPAN[n]*MS*slide*U,(racks.ZU+u*UU_)*U); g=D.objects.new('bg_'+n,racks.KIT['srv_g'][0].data); link(g); g.parent=o; B[n]=[o,g]+side(o,n,rack.SPAN[n],43.6)
    l=rack.ledger(); l.data=dark(l.data); l.parent=E; l.location=(0,-rack.SPAN['ledger-db']*MS*slide*U,(racks.ZU+HK[0]*UU_)*U); B['ledger-db']=[l]+side(l,'ledger-db',3912,88,True)
    for c_,x in(('4',-166),('0',-112)): q=rack.digit(c_,HERE+'/SGX.ttf'); q.parent=l; q.location=(x*U,-2*U,(UU_-23.5)*U); B['ledger-db'].append(q)
    for k,n in enumerate(rack.SERV+['ledger-db']):
        for q in B[n]: q.pass_index=k+1
    return E,B
UU_=44.45
def build2(lite,slide,near=False):
    reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); hall.shell(CLOSED); P=hall.rows(variants=3 if lite else 6,skip={(-1,1,3),(-1,1,2),(-1,1,4)})
    c,s,L=bedset.make(near=near); BY=12000; inst(c,(-250,BY,0),math.pi); inst(s,(1080,BY+330,0),0); hall.props(); D.objects['slip'].location=(-300*U,(BY-1000)*U,0); E,B=hero_rack(slide=slide); return P,L,B
if g_.get('RUN',1):
    P,L,B=build2(g_.get('LITE',0),g_.get('SLIDE',1.)); night(L=L,**g_.get('NIGHT',{})); ZE=(60000,34000,25500,18500,12500,7200,-9000); al=hall.alarm(P,ZE,g_.get('AL',42.)); [group(f'z{k}',[l for i,l in al if i==k]) for k in range(6)]; racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',7.); racks.WAVE['a'].outputs[0].default_value=-1e6
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    FOC=[(0,12000,700),(-300,11000,750),(-900,9000,900),(-1500,7400,1050),(-1900,Y_T-300,1150)]
    def at(L,k):
        i=int(k)
        if i==k: return L[i]
        mx=lambda u,v:tuple(mx(x,y) for x,y in zip(u,v)) if isinstance(u,(tuple,list)) else u+(v-u)*(k-i)
        return {n:mx(L[i][n],L[i+1][n]) for n in L[i]} if isinstance(L[i],dict) else mx(L[i],L[i+1])
    for k in g_.get('KEYS',[4]):
        A=dict(at(PATH,k),mm=30,f=2.8); A.update(g_.get('CAM',{})); fc=A.pop('focus',at(FOC,k)); o=camera(**A); o.data.dof.focus_distance=(Vector(fc)*U-o.location).dot(Vector((0,1,0))); n=TAG+str(k).replace('.','')
        if k==4 or g_.get('ALLOUT'): pass
        if g_.get('PLATE'): expose(out+n,W_,H_,S_,**g_.get('SH',{}))
        else: shoot(out+n+'.exr',W_,H_,S_,**g_.get('SH',{}))
