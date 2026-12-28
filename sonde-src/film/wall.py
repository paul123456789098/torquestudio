# STACK: ten racks as one display. Every honeycomb has light behind it, the page decides which cells are lit
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN1=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/board.py').read(),'board','exec'),g_)
LINES=[(4,10),(11,17),(18,24),(25,31),(32,38)]; WY=(16800,26400)
def wide():
    """1U blade that is all grille"""
    G=Group('srvw'); h=43.6; zc=UU_/2; G.add(plate([rr(482.6,h,1.6,0,zc,4),rr(446,37.4,3,0,zc,6)],3,.45,2,'XZ',(0,0,0)),'bladew'); G.add(rack.hexgrille(89,8,5.0,2.1,3.6,0,zc,1.0),'bladew')
    G.add(box(448,1,40,0,1,(0,9.2,zc)),'diff'); G.add(box(5,1.2,1.8,.4,1,(-233,-.3,34)),'led')
    for sx in(1,-1): G.add(cyl(3.4,2.2,.5,20,'Y',(sx*233.5,-1,12)),'steel')
    G.add(box(439,560,41,.6,1,(0,292,zc)),'dark'); o=G.build(); return o
def wall_rack(seed,k):
    rnd=random.Random(seed); c=coll(f'rackW{seed}'); f=racks.KIT['frame'][0]; c.objects.link(D.objects.new(f'frw_{seed}',f.data))
    def put(n,u,me=None,gl=None):
        o=D.objects.new(f'{n}_{seed}_{u}',me or racks.KIT[n][0].data); o.location=(rnd.uniform(-.5,.5)*U,rnd.uniform(-.8,.8)*U,(racks.ZU+u*UU_)*U); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; c.objects.link(o)
        if gl: q=D.objects.new(f'glow_{seed}_{u}',gl); q.location=o.location; c.objects.link(q)
    for a,b in LINES:
        for u in range(a,b): put('srvw',u,k[0].data,k[1].data)
    u=0
    for u in (0,2): put('drv',u)
    for u in (10,17,24,31): put('b1',u)
    put('sw',38); put('b1',39); put('mgr',40); put('b1',41)
    T=[(x,racks.ZU+38*UU_+z,rnd.choice(['cblack','cblue','cgrey']),2.6) for x,z in racks.KIT['swP'] if rnd.random()<.5]
    G=Group(f'wireup{seed}')
    for x,z,mt,r in T:                       # leads go up into the tray, never across the grilles
        s=1 if x>0 else -1; G.add(tube(racks.cat([(x,3,z),(x,-26,z-1),(x+s*20,-52,z+4),((x+s*250)*.62,-60,z+40),(s*252,-34,z+120),(s*256+rnd.uniform(-8,8),-14,z+260),(s*250+rnd.uniform(-9,9),60,2440)],6),r,7),mt); G.add(box(10,20,9,1.2,1,(x,-7,z)),'cwhite' if mt!='cblack' else 'cgrey')
    w=G.build(angle=70); move([w],c); return c
if RUN1:
    lite=g_.get('LITE',0); reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); surf('bladew',(.20,.205,.212),.38,smudge=.10,dust=.35,scr=.45,finger=.18,tile=380,orange=.5,edge=.35,ecol=(.45,.45,.45)); hall.shell(CLOSED)
    ids=[]; 
    for g in range(7):
        for i in range(10):
            y=-3000+g*7600+300+i*606
            if WY[0]<=y<=WY[1]: ids.append((-1,g,i,y))
    P=hall.rows(variants=3 if lite else 6,skip={(a,b,c) for a,b,c,_ in ids}); w=wide(); wg=racks.split(w,'diff','srvw_g'); h=D.collections.new('kitw'); move([w,wg],h); W3=[wall_rack(900+k,(w,wg)) for k in range(3)]
    for k,(a,b,c,y) in enumerate(ids): inst(W3[k%3],(-hall.AIS,y,0),math.pi/2)
    hall.props(); print('wall racks',len(ids),[round(q[3]) for q in ids]); day(**g_.get('DAY_',{})); racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',9.); racks.WAVE['a'].outputs[0].default_value=-1e6
    cy=g_.get('CY',22700); c=D.cameras.new('cam'); c.sensor_width=36; c.lens=35; c.clip_end=3000; c.shift_y=-.006; o=link(D.objects.new('cam',c)); o.location=Vector((1290,cy,1290))*U; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((-1,0,0)).to_track_quat('-Z','Z') if False else (Matrix(((0,0,1),(1,0,0),(0,1,0))).to_quaternion()); bpy.context.scene.camera=o; c.dof.use_dof=True; c.dof.focus_distance=3640*U; c.dof.aperture_fstop=.4
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
