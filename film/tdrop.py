import drop,os,sys,time,post,cv2,numpy as np
fr=eval(sys.argv[1]); spp=int(sys.argv[2]); W=int(sys.argv[3]); e,c=float(sys.argv[4]),float(sys.argv[5]); s=drop.Shot(dict(w=W,h=W*9//16,spp=spp),False); T=[]
for f in fr: t=time.time(); s.frame(f,os.path.abspath('exr/test/td.exr')); print('T',f,round(time.time()-t,1),flush=True); T.append(post.grain(post.film(post.lens(post.load('exr/test/td.exr'),e,bloom=.06),con=c),.012))
cv2.imwrite('out/td.jpg',(np.vstack(T)*255)[...,::-1],[1,92])
