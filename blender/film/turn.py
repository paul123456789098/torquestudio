"""Shot 1, the coin turned by hand on its edge: 120 positions of a full turn"""
from week import *
if __name__=='__main__':
    p=argparse.ArgumentParser(); A=p.add_argument
    A('--w',type=int,default=480); A('--spp',type=int,default=32); A('--out',default='/home/claude/film/turn/%04d.exr'); A('--geo',default='/home/claude/film/geo/'); A('--n',type=int,default=120); A('--f',default='0,30,60,90'); A('--gpu',type=int,default=0); A('--thresh',type=float,default=.03); A('--limit',type=int,default=0); A('--crop',default=''); A('--still',type=int,default=0)
    a=p.parse_args(sys.argv[1:]); reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,a.geo); beat(G,.3,rotor=math.radians(ROLL)); stage(M); cam=camera((0,-3.9,.44),(0,0,.94),lens=29,focus=(-.42,-.58,.95),fstop=.24); cam_at(cam,0.)
    def pose(f): rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(YAW+f*360/a.n),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(SPIN),4,'Z')
    F=[int(x) for x in a.f.split(',')] if ',' in a.f else list(range(*[int(x) for x in a.f.split(':')])); sc=setup(a.w,int(a.w*827/1512),a.spp,thresh=a.thresh,gpu=bool(a.gpu)); os.makedirs(os.path.dirname(a.out),exist_ok=True)
    if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[float(x) for x in a.crop.split(',')]
    if a.still:
        import post
        for f in F: pose(f); x=shoot(a.out%f); np.save((a.out%f)[:-4]+'.npy',x.astype(np.float16)); post.save((a.out%f)[:-4]+'.png',post.develop(x,ev=-1.,grain=.010,contrast=1.10,tint=(.94,.985,1.07)))
        raise SystemExit
    bake([rig],range(min(F)-1,max(F)+2),pose); film(F,a.out,limit=a.limit)
