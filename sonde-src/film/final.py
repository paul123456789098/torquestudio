# GOOD NIGHT: the same hall, the servers pushed to the walls, a hundred beds, a lamp by each
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUNF=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/trace.py').read(),'trace','exec'),g_)
PX,PYY,COL,ROW,X0F,Y0F=3350.,2900.,6,16,-8375.,2600.
def recolor(c,name,mp):
    """the same bed with other linen"""
    d=coll(name)
    for o in c.objects:
        q=o.copy(); 
        if o.type=='MESH':
            q.data=o.data.copy()
            for i,m in enumerate(q.data.materials):
                if m and m.name in mp: q.data.materials[i]=MATS[mp[m.name]]
        d.objects.link(q)
    return d
if RUNF:
    lite=g_.get('LITE',0); reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); surf('print',(.82,.81,.76),.6); hall.shell(CLOSED if False else ()); racks.kit(); V=[racks.make(100+i) for i in range(3 if lite else 6)]; rnd=random.Random(7)
    for sx in(-1,1):
        for k in range(88): inst(V[rnd.randrange(len(V))],(sx*10900,-500+k*606,0),math.pi/2 if sx==-1 else -math.pi/2)
    c,s,L=bedset.make(); hr=0
    def fab(n,col):
        src=MATS['duvet']; m=src.copy(); m.name=n; MATS[n]=m
        for nd in m.node_tree.nodes:
            if nd.type=='MIX' and nd.data_type=='RGBA': nd.inputs[6].default_value=(*[x*.9 for x in col],1); nd.inputs[7].default_value=(*col,1)
    fab('duvetb',(.20,.27,.38)); fab('duvetg',(.40,.41,.40)); fab('duvetr',(.42,.13,.06)); B=[c,recolor(c,'bedb',{'duvet':'duvetb'}),recolor(c,'bedg',{'duvet':'duvetg','pillow':'duvetg'}),recolor(c,'bedr',{'duvet':'duvetr'})]; P=[]; lx,ly,lz,r=L; lamps=[]
    for j in range(ROW):
        for i in range(COL):
            x=X0F+i*PX+rnd.uniform(-70,70); y=Y0F+j*PYY+rnd.uniform(-60,60); q=rnd.random(); b=B[0] if q<.5 else B[2] if q<.74 else B[1] if q<.92 else B[3]; e=inst(b,(x-1330/2,y,0),math.pi+rnd.gauss(0,.012)); 
            if rnd.random()<.4: e.scale=(1,-1,1)
            inst(s,(x+665,y+330,0),rnd.uniform(-.2,.2)); p=point((x+665+lx,y+330+ly,lz),r*1.02,150*g_.get('LAMP',1.2)*rnd.uniform(.8,1.15),(1.,.52,.20)); lamps.append(p); P.append([round((x+665+lx)/1000,3),round((y+330+ly)/1000,3)])
    bedset.LAMPN['m'].inputs['Emission Strength'].default_value=22
    m=sun(MOON,8,(.50,.68,1.),.010); K=hall.skylight(420,wbig=420*6); hall.SKY['k'].outputs[0].default_value=1.7; hall.SKY['c'].outputs[0].default_value=(.36,.56,1.,1); group('night',[m]+K+[o for o in D.objects if o.name.startswith(('skyc','bigsky'))]); group('lamp',lamps+[o for o in D.objects if o.name.startswith('globe')]); group('led',[o for c_ in D.collections if c_.name.startswith('rack') for o in c_.objects if not o.name.startswith('glow_')])
    A=dict(x=0,y=-6200,z=3300,mm=28,f=4.,shift=(-.13,-.02)); A.update(g_.get('CAM',{})); o=camera(**A); o.data.dof.focus_distance=13000*U; import json
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/'); json.dump(P,open(out+TAG+'_lamps.json','w'))
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
