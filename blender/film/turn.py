"""Shot 1, the coin turned by hand on its edge"""
from hero import *; import argparse
p=argparse.ArgumentParser(); A=p.add_argument
A('--w',type=int,default=480); A('--spp',type=int,default=32); A('--out',default='/home/claude/film/turn/%04d.exr'); A('--geo',default='/home/claude/film/geo/coin.npz'); A('--n',type=int,default=120); A('--f',default='0,1,2,3'); A('--gpu',type=int,default=0); A('--thresh',type=float,default=.03)
a=p.parse_args(sys.argv[1:]); reset(); M=materials(); rig=coin(M,(0,0,1.),48,4.,src=a.geo); stage(M); cam=camera((0,-3.9,.44),(0,0,.94),lens=29,focus=(-.42,-.58,.95),fstop=.24,shift=(-.155,.02))
def pose(f): rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(48+f*360/a.n),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(4),4,'Z')
F=[int(x) for x in a.f.split(',')] if ',' in a.f else list(range(*[int(x) for x in a.f.split(':')]))
bake([rig],range(min(F)-1,max(F)+2),pose); setup(a.w,int(a.w*827/1512),a.spp,thresh=a.thresh,gpu=bool(a.gpu)); os.makedirs(os.path.dirname(a.out),exist_ok=True); film(F,a.out)
