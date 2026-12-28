# a piece of a take at final sharpness: SET=docs python3.13 t/crop.py key x0 x1 y0 y1 spp out ; sun and sky together
import sys,os,builtins; _op=open; FILM='/home/claude/film'; FILM_BL=FILM+'/bl'
exec(compile(_op(FILM_BL+'/desk.py').read(),'desk','exec')); SET=os.environ.get('SET','docs'); exec(compile(_op(FILM_BL+'/%s.py'%SET).read(),SET,'exec'))
k,x0,x1,y0,y1,S=[float(q) for q in sys.argv[1:7]]; W=int(os.environ.get('W','2560')); sc=start(W,W*9//16,int(S)); (docs if SET=='docs' else desk2)(); c=(tile if SET=='docs' else tile2)(int(k)); r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0; shoot(sys.argv[7],multi=True)
