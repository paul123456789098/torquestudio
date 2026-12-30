# dmap.py A B name k : where two frames differ (amplified), with the busiest spot cut out of both
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import sys, numpy as np
from PIL import Image
a,b,n=sys.argv[1:4]; k=float(sys.argv[4]) if len(sys.argv)>4 else 8
x=Image.open(f'{a}/{n}.png').convert('RGB'); y=Image.open(f'{b}/{n}.png').convert('RGB'); X=np.asarray(x).astype(int); Y=np.asarray(y).astype(int); d=np.abs(X-Y).max(2)
B=64; h,w=d.shape; g=d[:h//B*B,:w//B*B].reshape(h//B,B,w//B,B).mean((1,3)); j,i=np.unravel_index(g.argmax(),g.shape); cx,cy=i*B+32,j*B+32; print('busiest',cx,cy,g.max())
m=Image.fromarray(np.clip(d*k,0,255).astype('uint8')).convert('RGB').resize((w//3,h//3)); r=(max(0,cx-160),max(0,cy-160),max(0,cx-160)+320,max(0,cy-160)+320); q=int(h/3); S=Image.new('RGB',(m.width+6+2*q+6,q)); S.paste(m,(0,0)); S.paste(x.crop(r).resize((q,q),0),(m.width+6,0)); S.paste(y.crop(r).resize((q,q),0),(m.width+12+q,0)); S.save(TMP+'/dmap.jpg',quality=92)
