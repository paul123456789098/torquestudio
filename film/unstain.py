# the swirls on the concrete are taken out: rings like in wood do not belong there. the shot stands still, so one map of light serves all its pictures
# unstain.py crf [try]: with try only two pictures are developed for a look. unstain.py still: the photograph for browsers that cannot open the film
import sys,os,json,struct,time,glob,shutil,numpy as np,cv2; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import enc,post
from PIL import Image
P='/home/claude/work/assets/t_fall.bin'; B='/home/claude/work/site_prev/assets_t_fall.bin'; W=np.array([.25,.65,.1],'f4')
SPOTS=[(450,153,66,40),(595,205,62,36),(500,246,74,34),(665,262,56,44),(74,366,70,48),(986,70,52,32),(1120,154,58,38),(1642,204,58,34),(1722,288,40,26),(1702,14,44,24),(1352,850,60,26),(192,2,34,16),(2,73,26,22)]
fs=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'exr/fall/f*.exr'))); X=np.stack([post.load(f)@W for f in fs[::5]]).astype('f4'); L=np.log2(X+.003); ref=np.median(L,0).astype('f4'); sd=L.std(0); del X,L
u=((ref-ref.min())/(ref.max()-ref.min())*65535).astype('u2'); m=u
for _ in range(9): m=cv2.medianBlur(m,5)
m=m.astype('f4')/65535*(ref.max()-ref.min())+ref.min(); b=cv2.bilateralFilter(ref,41,.32,15); d=ref-b; Y,Xx=np.mgrid[0:1080,0:1920].astype('f4'); M=np.zeros((1080,1920),'f4')
for x,y,rx,ry in SPOTS: r=np.sqrt(((Xx-x)/rx)**2+((Y-y)/ry)**2); M=np.maximum(M,np.clip((1.18-r)/.30,0,1))
M=M*M*(3-2*M); stay=(cv2.dilate((np.abs(ref-m)>.30).astype('u1'),np.ones((3,3),'u1'))>0)|(sd>.06); M=M*cv2.GaussianBlur(1-stay.astype('f4'),(0,0),1.); C=np.exp2(-d*M)[...,None]; print('spots',len(SPOTS),'most',round(float(np.abs(d*M).max()),3))
LK=enc.LOOK['fall']
def dev(f): x=post.load(f)*C; y=post.film(post.lens(x,LK['exp'],bloom=LK['bloom']),con=LK['con']); return (y*255+.5).astype(np.uint8)
if sys.argv[1]=='still': y=cv2.resize(dev(fs[-1]).astype('f4'),(880,495),interpolation=cv2.INTER_AREA); Image.fromarray((y+.5).clip(0,255).astype('u1')).save('/home/claude/work/assets/s_fall.webp',quality=66,method=6); print('still',os.path.getsize('/home/claude/work/assets/s_fall.webp')); sys.exit()
if len(sys.argv)>2:
    a=dev(fs[15]); C0=C; C=np.ones_like(C0); o=dev(fs[15]); Image.fromarray(np.vstack([o[0:420,0:1700],a[0:420,0:1700]])).save('/tmp/ps/un.jpg',quality=93); sys.exit()
if not os.path.exists(B): shutil.copy(P,B)
raw=open(B,'rb').read(); n=struct.unpack('<I',raw[:4])[0]; h=json.loads(raw[4:4+n]); blob=raw[4+n:]; t=time.time(); assert h['n']==len(fs)
c,_=enc.x264((dev(f) for f in fs),1920,1080,float(sys.argv[1]),'/tmp/fall_c2.h264'); print('colour',round(len(c)/1e6,3),'was',round(h['c']['o'][-1]/1e6,3),round(time.time()-t),'s')
au=enc.split(c); disp,key=enc.order(au,h['g']); o=[]; bb=b''
for a in au: o.append(len(bb)); bb+=a
o.append(len(bb)); assert sorted(disp)==list(range(len(fs))); q=dict(h); q['c']=dict(o=o,d=disp,k=[i for i,v in enumerate(key) if v])
for nm in('m','s'):
    if nm in h: O=h[nm]['o']; s=len(bb)-O[0]; bb+=blob[O[0]:O[-1]]; q[nm]={**h[nm],'o':[v+s for v in O]}
j=json.dumps(q,separators=(',',':')).encode(); open(P,'wb').write(struct.pack('<I',len(j))+j+bb); print('written',round(os.path.getsize(P)/1e6,3),'MB')
