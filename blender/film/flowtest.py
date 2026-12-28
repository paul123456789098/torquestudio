from week import *
import post,exr
reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,'/home/claude/film/geo/'); beat(G,.3); stage(M); cam=camera((0,-3.9,.44),(0,0,.94),lens=29,focus=(-.42,-.58,.95),fstop=.24); sc=setup(640,350,40,thresh=0)
N=240; F=[int(x) for x in sys.argv[1].split(',')]
def pose(f): t=f/N; coin_at(rig,t); cam_at(cam,t)
bake([rig,cam],range(min(F)-1,max(F)+2),pose); os.makedirs('/home/claude/film/ft',exist_ok=True); film(F,'/home/claude/film/ft/%04d.exr')
for f in F: D=exr.layers('/home/claude/film/ft/%04d.exr'%f); print(f,{k:v.shape for k,v in D.items()}); v=D['Vector']; print(np.percentile(v.reshape(-1,v.shape[-1]),[1,50,99],axis=0).round(2))
