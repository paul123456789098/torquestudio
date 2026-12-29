# the words on the walls, taken again with thin letters, laid over the first pictures: patch.py shot  (writes raw/shot/NNNN.npz, see.load puts it in)
import sys,json,os,numpy as np,cv2; sys.path.insert(0,'/home/claude/w/blend'); from see import load
n=sys.argv[1]; P='/home/claude/w/bh/claude-blend/out/re_causa/film/%s_p/'%n; done=0
for f in sorted(os.listdir('raw/'+n)):
    if not f.endswith('.json'): continue
    k=int(f[:4]); q=37 if n=='bowl' and k>=9 else k; o='raw/%s/%04d.npz'%(n,k)
    if os.path.exists(o): os.remove(o)
    if not os.path.exists(P+'%04d.json'%q): continue
    G=json.load(open(P+'%04d.json'%q))['poly']
    if not G: continue
    old=load('raw/%s/%04d.exr'%(n,k)); I=np.rint(old['ViewLayer.Object Index.X'].astype(np.float32)); H,W=I.shape; D={'n':len(G)}
    for c,g in enumerate(G):
        ch=load(P+'%04d_%d.exr'%(q,c)); m=np.zeros((H,W),np.uint8); [cv2.fillPoly(m,[np.round(np.array(h)).astype(np.int32)],255) for h in g]; m[[0,-1]]=np.maximum(m[[0,-1]],0); ys,xs=np.where(m>0); s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]
        pad=cv2.copyMakeBorder(m,8,8,8,8,cv2.BORDER_REPLICATE); a=np.clip(cv2.distanceTransform(pad,cv2.DIST_L2,5)[8:-8,8:-8]/4.,0,1); a[(I==1)|(I==2)]=0; a[ch['ViewLayer.Depth.Z']<=0]=0
        D.update({'s%d'%c:[s[0].start,s[0].stop,s[1].start,s[1].stop],'a%d'%c:a[s].astype(np.float16),'c%d'%c:np.stack([ch['ViewLayer.Combined.'+x][s] for x in 'RGB'],-1).astype(np.float16),'z%d'%c:ch['ViewLayer.Depth.Z'][s],'i%d'%c:ch['ViewLayer.Object Index.X'][s]})
    np.savez_compressed(o,**D); os.utime('raw/%s/%04d.exr'%(n,k)); done+=1
print(n,done,'patched')
