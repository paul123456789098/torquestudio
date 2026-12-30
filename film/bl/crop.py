# the rooms without the Mac: only the part of a frame where things and their shadows are is counted anew, the rest is the frame of version 3 (the same light on the same bare walls)
import sys,os,time,json; sys.path.insert(0,'/home/claude/og/film/bl'); from shots import *; import shots
sys.path.insert(0,'/home/claude/og/film/lab'); import exr,numpy as np,cv2
OUT='/home/claude/og/film/final4/bay/'; OLD='/home/claude/og/film/final3/bay/'; os.makedirs(OUT,exist_ok=True)
def one(h,spp,box,W=2560):
    i=(h-6)%24; H=round(W*827/1512/2)*2; sc=setup(W,H,spp,.02); reset(); build('bay%d'%i,False); p,d,f,*sv=cams('bay%d'%i,0.); f=2*math.degrees(math.atan(math.tan(math.radians(f)/2)*1.03)); o=cam(p,Vector(p)+d,f,0.,(0,(sv[0] if sv else 0)/1.03)); r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=box; t=time.time(); render(OUT+'part_%d.exr'%i,True); print('ROOM',h,'%.0f s'%(time.time()-t),flush=True)
if __name__=='__main__':
    a=sys.argv[1:]; h=int(a[0]); spp=int(a[1]); one(h,spp,[float(q) for q in a[2].split(',')])
