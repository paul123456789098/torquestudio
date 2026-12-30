# a quick look at one room: look.py hour width samples [x0,x1,y0,y1 of the frame]
import sys,os,json; sys.path.insert(0,'/home/claude/og/film/bl'); from shots import *; import shots
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; h=int(a[0]); W=int(a[1]); spp=int(a[2]); i=(h-6)%24
sc=setup(W,round(W*827/1512/2)*2,spp,.03); reset(); build('bay%d'%i,False); 
for l in bpy.data.objects: pass
p,d,f,*sv=cams('bay%d'%i,0.); f=2*math.degrees(math.atan(math.tan(math.radians(f)/2)*1.03)); o=cam(p,Vector(p)+d,f,0.,(0,(sv[0] if sv else 0)/1.03))
if len(a)>3: b=[float(q) for q in a[3].split(',')]; r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b
render('/tmp/look_%d.exr'%h,True)
sys.path.insert(0,'/home/claude/og/film/lab'); import exr,cv2; EV={6:1.55,7:-.05,8:-.80,9:-1.15,10:-1.40,11:-1.40,12:-1.40,13:-1.40,14:-1.30,15:-1.30,16:-1.25,17:-.95,18:-.35,19:1.35,20:1.55,21:1.72,22:.95,23:1.9,0:1.25,1:1.95,2:1.4,3:1.1,4:.85,5:.65}
e=exr.read('/tmp/look_%d.exr'%h); c=np.nan_to_num(exr.rgb(e,'Combined')).astype(np.float32)*2**EV[h]; c=c*np.array([1,1,1],np.float32); x=c*.88; y=np.clip((x*(2.51*x+.06))/(x*(2.43*x+.60)+.14),0,1); y=y+.12*(y*y*(3-2*y)-y); y=y**(1/2.2) if 0 else y; cv2.imwrite('/tmp/look_%d.jpg'%h,(np.clip(y,0,1)[...,::-1]*255).astype(np.uint8),[1,93]); print(c.shape)
