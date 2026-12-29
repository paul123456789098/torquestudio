# everything the page shows, made from whatever frames have arrived so far
import sys,os,json,glob,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film as F, pack, plates as PL
SITE='/home/claude/work/site'; OUT=SITE+'/a/'; CAMS='/home/claude/work/film/out/'; os.makedirs(OUT,exist_ok=True); MP=SITE+'/meta.json'
meta=json.load(open(MP)) if os.path.exists(MP) else dict(reels={},lamps=[])
TG=dict(gold=.062,noon=.090,blue=.034,night=.040,leaf=.060,rain=.046,snow=.205,snowsun=.150,snownight=.060,dawn=.050,left=.040,grey=.07,high=.080)
SEQL='gold blue noon leaf night snow dawn noon rain gold snownight high blue leaf left snowsun noon gold rain night high snow blue dawn leaf noon left gold snownight high rain blue snowsun noon dawn gold'.split()
AIR=.17; EVB=.10
lookB=lambda f,x,m:F.film(F.glare(F.air(x,m,AIR,.5,206),m),EVB)
# one camera, one light: the haze of the first scene is the same in every frame, whatever flies past the lens
def still_air(s,fr):
    q=np.median(np.stack([F.hazeof(F.load(s(f))[0]) for f in fr]),0).astype('f'); return lambda f,x,m:F.film(F.glare(F.air(x,m,AIR,.5,206,hz=q),m),EVB)
lookD=lambda f,x,m:F.film(x,.35,bloom=.6,tail=.8)
lookE=lambda f,x,m:F.film(F.air(x,m,.10,.3,183,(.5,.5,.6)),.25,bloom=.45,tail=.55)
lookC=lambda f,x,m:F.film(x,float(np.log2(TG[SEQL[f]]/x.mean())))
def reel(name,src,frames,look,near,far,cam,W=2048,H=1120,**k):
    c=json.load(open(CAMS+f'cam_{cam}.json')); r=pack.make(src,frames,OUT+name+'.mp4',W,H,near,far,look,**k); r.update(f0=c['f0'],cam=c['cam']);
    for q in('balls','ball'):
        if q in c: r[q]=c[q]
    return r
def trim(r,a,b): r['cam']=r['cam'][a-r['f0']:b-r['f0']+1]; r['f0']=a; return r
def save(): json.dump(meta,open(MP,'w'),separators=(',',':'))
def have(pat,frames): return [f for f in frames if os.path.exists(pat(f)) and os.path.getsize(pat(f))>1000]
