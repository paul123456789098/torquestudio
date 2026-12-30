# a frame as the visitor will see it, plants and water included. -- shot t w spp out [kind]
import sys; sys.path.insert(0,'/home/claude/og/film/bl')
from shots import *
sh,t,W,sp,out=sys.argv[sys.argv.index('--')+1:][:5]; W=int(W); sc=setup(W,round(W*827/1512/2)*2,int(sp),.06); reset(); build(sh,False); 
k='hall' if sh[:4]=='hall' else 'well' if sh[:4]=='well' else sh
if sh[:3]!='bay': garden(k,True)
p,d,f,*sv=cams(sh,float(t)); cam(p,Vector(p)+d,f,0.,(0,sv[0] if sv else 0)); render(out,False)
