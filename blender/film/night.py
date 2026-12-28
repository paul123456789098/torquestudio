"""Shot 10: the movement at night, one small lamp in your hand"""
from week import *
def lamp(x,y,z=.62,size=.34,k=70.): return silk('lamp',(x,y,z),(size,size),(x*.55,y*.55,0),k=k,fall=1.2,col=(1.,.97,.93))
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=640); A('--h',type=int,default=350); A('--spp',type=int,default=32); A('--out',default='/home/claude/film/night'); A('--geo',default='/home/claude/film/geo/'); A('--l',default='-.5,.1'); A('--cam',default='.15,-1.75,1.12'); A('--tgt',default='.02,-.02,.12'); A('--lens',type=float,default=36); A('--f',type=float,default=.30); A('--foc',default='-.05,-.12,.2'); A('--ev',type=float,default=-1.); A('--crop',default=''); A('--turn',type=float,default=0.); A('--amb',type=float,default=.5); a=p.parse_args(sys.argv[1:]); V=lambda s:tuple(float(x) for x in s.split(','))
    reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,a.geo); beat(G,.3); G['glass'].parent.matrix_basis=Matrix.Rotation(math.pi,4,'Y'); rig.matrix_basis=Matrix.Translation((0,0,.13))@Matrix.Rotation(math.radians(a.turn),4,'Z')@Matrix.Rotation(math.pi,4,'Y')
    mesh('floor',np.array([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],float),np.array([(0,1,2),(0,2,3)]),None,mats.brushed('nfloor',(.012,.020,.050),.30,240.,'x',.5,.6)); world((.02,.05,.20),.10*a.amb)
    x,y=V(a.l); lamp(x,y); silk('rim',(-7,9,3.2),(9,3),(0,0,0),k=1.5*a.amb,fall=1.5,col=(.35,.55,1.)); silk('sky',(2,10,7),(12,5),(0,0,0),k=.5*a.amb,fall=1.5,col=(.45,.62,1.))
    r=np.random.default_rng(5)
    for i in range(14): az=math.radians(r.uniform(40,150)); d=r.uniform(16,30); q=r.uniform(.05,.16); c=(.45,.65,1.) if r.random()<.75 else (1.,.86,.7); m=emitter(f'b{i}',lambda t,e,c=c,k=r.uniform(1.5,9):(setattr(e.inputs[0],'default_value',(*c,1)),setattr(e.inputs[1],'default_value',k))); quad(f'b{i}',(d*math.cos(az),d*math.sin(az),r.uniform(.2,6)),(q,q),(0,0,.5),m,cam=True)
    camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f); sc=setup(a.w,a.h,a.spp,thresh=.03); import post
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
    x=shoot(a.out+'.exr'); np.save(a.out+'.npy',x.astype(np.float16)); print('levels',np.percentile(x,[1,25,50,75,99]).round(3)); post.save(a.out+'.png',post.develop(x,ev=a.ev,grain=.008,contrast=1.1,tint=(.94,.985,1.07)))
