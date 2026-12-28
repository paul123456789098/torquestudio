"""the letters under other lights: a crop of the still frame, one picture for each variant"""
import drop,os,sys,time,post,cv2,numpy as np,bpy; from look import *
F=96; box=eval(sys.argv[2]) if len(sys.argv)>2 else (.05,.50,.34,.66); spp=int(sys.argv[3]) if len(sys.argv)>3 else 40; V=sys.argv[4] if len(sys.argv)>4 else 'eg'
s=drop.Shot(dict(w=1920,h=1080,spp=spp),False); r=s.sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=box[0],box[1],1-box[3],1-box[2]
def shoot(n):
    t=time.time(); s.frame(F,os.path.abspath('exr/test/bv.exr')); x=post.load('exr/test/bv.exr'); y=post.film(post.lens(x,3.5,bloom=.06),con=1.42); h,w=y.shape[:2]; o=(y[int(h*box[2]):int(h*box[3]),int(w*box[0]):int(w*box[1])]*255+.5).astype('uint8')[...,::-1]; cv2.imwrite(f'out/bv_{n}.png',o); print(n,round(time.time()-t,1),flush=True)
def card(nm,at,look_,size,k,c): o=quad(nm,at,size,emis(k,c,nm),look=look_); o.visible_diffuse=False; o.visible_shadow=False; return o
if __name__=='__main__':
    if 'e' in V: shoot('e')
    if 'g' in V: c1=card('fc1',(-40,1500,860),(0,0,0),(1500,560),.16,(.93,.97,1.)); shoot('g')
