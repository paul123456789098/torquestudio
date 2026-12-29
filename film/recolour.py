# the colour of a take made anew, its motion and everything else stay as they are: recolour.py drop crf
import sys,json,struct,time,numpy as np,cv2; sys.path.insert(0,'/home/claude/work/film'); import enc,post,lift
P='/home/claude/work/assets/t_drop.bin'; B='/home/claude/work/site_prev/assets_t_drop.bin'
import os,shutil
if not os.path.exists(B): shutil.copy(P,B)
d=open(B,'rb').read(); n=struct.unpack('<I',d[:4])[0]; h=json.loads(d[4:4+n]); blob=d[4+n:]; ids=h['at']; print({k:(len(h[k]['o'])-1,h[k]['o'][0],h[k]['o'][-1]) for k in 'cms' if k in h},'frames',len(ids),ids[:3],ids[-2:],h['g'])
if len(sys.argv)<2: sys.exit()
crf=float(sys.argv[1]); LK=enc.LOOK['drop']; t=time.time()
def dev():
    for k,f in enumerate(ids):
        x=post.load(f'/home/claude/work/film/exr/drop3/f{f:04d}.exr'); x=lift.lift(x,f,want=.14); y=post.film(post.lens(x,LK['exp'],bloom=LK['bloom']),con=LK['con']); yield (y*255+.5).astype(np.uint8)
c,_=enc.x264(dev(),1920,1080,crf,'/tmp/drop_c2.h264'); print('colour',round(len(c)/1e6,3),'was',round(h['c']['o'][-1]/1e6,3),round(time.time()-t),'s')
au=enc.split(c); disp,key=enc.order(au,h['g']); o=[]; b=b''
for a in au: o.append(len(b)); b+=a
o.append(len(b)); assert sorted(disp)==list(range(len(ids))); q=dict(h); q['c']=dict(o=o,d=disp,k=[i for i,v in enumerate(key) if v])
for nm in('m','s'):
    if nm in h: O=h[nm]['o']; s=len(b)-O[0]; b+=blob[O[0]:O[-1]]; q[nm]={**h[nm],'o':[v+s for v in O]}
j=json.dumps(q,separators=(',',':')).encode(); open(P,'wb').write(struct.pack('<I',len(j))+j+b); print('written',round(os.path.getsize(P)/1e6,3),'MB')
