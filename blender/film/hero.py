"""Shot 1: the coin on its edge in a white daylight studio, seen through a macro probe lens."""
import sys,os,json; _h=os.path.expanduser('~/claude-blend/assets/re_spiko/film'); sys.path.insert(0,_h if os.path.isdir(_h) else os.path.dirname(os.path.abspath(__file__)))
from fb import *; import mats, dust
def words(O,M): # raised letters and studs of the edge are handled more than the face
    for k,q in (('letters.blue','word'),('caps.blue','word'),('ring.edge','ring')):
        if k in O and q in M: O[k].data.materials[0]=M[q]
    return O
def coin(M,loc,yaw,spin=0.,tilt=0.,src=None,dusty=True,seed=1,scale=1.):
    rig=empty('coin'); rig.matrix_basis=Matrix.Translation(loc)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(spin),4,'Z'); O=words(load(src,M,rig),M)
    a=np.arange(256)*2*np.pi/256; v=np.concatenate([np.stack([.89*np.cos(a),.89*np.sin(a),np.full(256,-.112)],1),[[0,0,-.112]]]); f=np.stack([np.arange(256),np.full(256,256),(np.arange(256)+1)%256],1); mesh('back',v,f,None,M['pol'],rig)
    if dusty:
        r=np.random.default_rng(seed); dm=M['dust']
        P,N=dust.disc(r,150,0,.89,.0985); dust.dust('d1',P,N,.0011,dm,seed,rig)
        P,N=dust.rimpts(r,130,.9995,-.10,.10); dust.dust('d2',P,N,.0011,dm,seed+1,rig)
        P,N=dust.disc(r,5,.2,.86,.0985); dust.lint('l1',P,N,.075,.00042,dm,seed+2,rig)
        P,N=dust.rimpts(r,7,1.0,-.10,.10); dust.lint('l2',P,N,.06,.0004,dm,seed+3,rig)
    return rig
def window(name,loc,size,target,k,col=(1,1,1),panes=(2,3),bar=.045,hot=(.5,.6),fall=1.):
    """tall studio window: panes of soft sky with dark bars between them"""
    q=(Vector(target)-Vector(loc)).to_track_quat('Z','Y').to_matrix(); O=[]
    w,h=size; nw,nh=panes; b=bar*w
    for i in range(nw):
        for j in range(nh):
            pw,ph=(w-b*(nw+1))/nw,(h-b*(nh+1))/nh; c=Vector((-w/2+b+pw/2+i*(pw+b),-h/2+b+ph/2+j*(ph+b),0)); u=(c.x/w+.5,c.y/h+.5); g=k*(.45+.55*math.exp(-fall*((u[0]-hot[0])**2+(u[1]-hot[1])**2)*4))
            o=silk(f'{name}{i}{j}',(0,0,0),(pw,ph),(0,0,1),k=g,col=col,fall=.4,hot=(.5,.7),edge=.012); o.matrix_basis=Matrix.Translation(Vector(loc)+q@c)@q.to_4x4(); O.append(o)
    return O
def stage(M,table='lacquer',mix=None,front=-1.75,seen=(),cut=True,bokeh=True):
    """the studio: window behind left, three lamps on the right, dark blue room behind the camera; returns the lamps by name"""
    K=dict(key=1.15,top=.75,front=.6,right=.27,high=.12,left=.06); K.update(mix or {})
    sweep(mats.lacquer('table') if table=='lacquer' else mats.paper('table'),front=front,right=(lambda y:max(2.0,.43*(y+3.9)+.25+max(0.,y-5.)*.07)) if cut else None); world((.03,.07,.25),.28)
    G={'key':window('key',(-17,19,15),(32,26),(0,0,.6),15*K['key'],panes=(3,2),bar=.022),
       'front':[silk('front',(16,-8,6.5),(4.2,16),(0,0,1),k=20*K['front'],fall=2.4,hot=(.5,.6))],
       'right':[silk('right',(17,6,8.5),(7,4),(0,0,1),k=20*K['right'],fall=2.4)],
       'high':[silk('high',(12,-3,14),(7,7),(0,0,1),k=20*K['high'],fall=2.4)],
       'left':[silk('left',(-12,-12,7),(6,10),(0,0,1),k=20*K['left'],fall=2.4)],
       'top':[silk('top',(0,3,26),(26,20),(0,0,0),k=2*K['top'],fall=1.)]}
    if bokeh: # far lamps and windows of the room, only ever seen as soft discs
        r=np.random.default_rng(21); G['far']=[]
        for i in range(20):
            az=math.radians(r.uniform(-104,-18)); el=math.radians(r.uniform(-1,20)); d=r.uniform(24,40); c=(.42,.62,1.) if r.random()<.72 else (1.,.90,.80); q=r.uniform(.07,.26); p=(d*math.cos(az)*math.cos(el),d*math.sin(az)*math.cos(el),1+d*math.sin(el))
            m=emitter(f'far{i}',lambda t,e,c=c,k=r.uniform(2,10):(setattr(e.inputs[0],'default_value',(*c,1)),setattr(e.inputs[1],'default_value',k))); G['far'].append(quad(f'far{i}',p,(q,q*r.uniform(1,3.2)),(0,0,1),m,cam=True))
    for n in seen:
        for o in G[n]: o.visible_camera=True
    fl=emitter('dark',lambda t,e:(setattr(e.inputs[0],'default_value',(.018,.085,.42,1)),t.L.new(t.m('MULTIPLY',t.rng(t.xyz(t.n('TexCoord').outputs['UV'])[1],.25,.85,1.,.25),.070),e.inputs[1]))); quad('flag',(0,-46,10),(150,70),(0,0,1),fl,cam=True); quad('flagR',(52,-4,10),(110,70),(0,0,1),fl,cam=True)
    r=np.random.default_rng(11); P,N=dust.disc(r,2600,0,3.4,0.); q=P[:,1]>-2.1; dust.dust('td',P[q],N[q],.0013,M['dust'],5); P,N=dust.disc(r,22,.5,2.,0.); dust.lint('tl',P,N,.10,.00045,M['dust'],6)
    return G
def materials(): return dict(pol=mats.polished('pol'),satin=mats.band('satin'),edge=mats.aged('edge',run=0),ring=mats.aged('ring',.12,run=1,flat=.520),blue=mats.blued('blue',.055),word=mats.aged('word',.06,(30.,34.5),wear=.7,flat=.570),sun=mats.sunray('sun'),dust=mats.dustmat())
if __name__=='__main__':
    import argparse; p=argparse.ArgumentParser(); A=p.add_argument
    A('--w',type=int,default=640); A('--h',type=int,default=0); A('--spp',type=int,default=32); A('--out',default='/home/claude/film/h'); A('--yaw',type=float,default=44); A('--spin',type=float,default=4.); A('--table',default='lacquer'); A('--cam',default='-.55,-4.9,.7'); A('--tgt',default='-.55,0,1.0'); A('--lens',type=float,default=40); A('--f',type=float,default=.22); A('--foc',default='-.36,-.55,1.0'); A('--crop',default=''); A('--k',default=''); A('--shift',default='0,0'); A('--geo',default='/home/claude/film/geo/coin.npz'); A('--ev',type=float,default=0.)
    A('--gpu',type=int,default=0); A('--thresh',type=float,default=.03); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); coin(M,(0,0,1.0),a.yaw,a.spin,src=a.geo); stage(M,a.table,json.loads(a.k) if a.k else None); camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f,shift=V(a.shift))
    sc=setup(a.w,a.h or int(a.w*827/1512),a.spp,thresh=a.thresh,gpu=bool(a.gpu))
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr')
    if a.gpu: raise SystemExit
    import post; np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008))
