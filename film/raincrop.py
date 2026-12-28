import sys; FR=[int(v) for v in sys.argv[1].split(",")]
from bevtest import *
for f in FR:
    t=time.time(); s.frame(f,os.path.abspath('exr/test/bv.exr')); x=post.load('exr/test/bv.exr'); y=post.film(post.lens(x,3.5,bloom=.06),con=1.42); h,w=y.shape[:2]; o=(y[int(h*box[2]):int(h*box[3]),int(w*box[0]):int(w*box[1])]*255+.5).astype('uint8')[...,::-1]; cv2.imwrite(f'out/rc_{f}.png',o); print(f,round(time.time()-t,1),flush=True)
