import sys; from hero import *; import post,argparse
p=argparse.ArgumentParser(); A=p.add_argument; A('--w',type=int,default=560); A('--spp',type=int,default=40); A('--yaw',type=float,default=50); A('--cam',default='-.62,-3.7,.42'); A('--tgt',default='-.55,0,1.0'); A('--lens',type=float,default=30); A('--f',type=float,default=.24); A('--foc',default='-.42,-.6,.95'); A('--out',default='/home/claude/film/lg'); A('--crop',default=''); a=p.parse_args(); V=lambda s:tuple(float(x) for x in s.split(','))
reset(); M=materials(); coin(M,(0,0,1.0),a.yaw,4.,src='/home/claude/film/geo/coin.npz'); sweep(mats.lacquer('table')); world((.03,.07,.25),.28); fl=mats.flat('dark',(.004,.008,.03),.9); quad('flag',(0,-30,10),(60,40),(0,0,1),fl); quad('flagR',(34,-6,10),(40,40),(0,0,1),fl)
r=np.random.default_rng(11); P,N=dust.disc(r,900,0,5.5,0.); dust.dust('td',P,N,.0014,M['dust'],5); P,N=dust.disc(r,26,.4,4.,0.); dust.lint('tl',P,N,.11,.0005,M['dust'],6)
G={'key':window('key',(-17,19,15),(32,26),(0,0,.6),15,panes=(3,2),bar=.022),'front':[silk('a',(16,-8,6.5),(4.2,16),(0,0,1),k=20,fall=2.4,hot=(.5,.6))],'right':[silk('b',(17,6,8.5),(7,4),(0,0,1),k=20,fall=2.4)],'low':[silk('c',(18,7,3.),(3,6),(0,0,1),k=20,fall=2.4)],'high':[silk('d',(12,-3,14),(7,7),(0,0,1),k=20,fall=2.4)],'back':[silk('e',(5,13,14),(8,6),(0,0,1),k=20,fall=2.4)],'top':[silk('t',(0,3,26),(26,20),(0,0,0),k=2,fall=1.)],'left':[silk('f',(-12,-12,7),(6,10),(0,0,1),k=20,fall=2.4)]}
groups(G,'sky'); camera(V(a.cam),V(a.tgt),lens=a.lens,focus=V(a.foc),fstop=a.f); sc=setup(a.w,int(a.w*827/1512),a.spp,thresh=0)
if a.crop: r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=V(a.crop)
shoot_layers(a.out+'.exr')
import exr; D=exr.layers(a.out+'.exr'); D={k:v for k,v in D.items() if k not in('Combined','Noisy Image')}
np.savez(a.out+'.npz',**D)
import cv2; T=[]
for g,x in D.items(): im=post.develop(x.astype(np.float32),ev=0); cv2.putText(im,g,(8,20),0,.6,(230,60,20),2); T.append(im)
while len(T)%3: T.append(T[-1]*0)
post.save(a.out+'.png',np.vstack([np.hstack(T[i:i+3]) for i in range(0,len(T),3)]))
