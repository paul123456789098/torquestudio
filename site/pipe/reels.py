# python3 reels.py A B1 B2 C D E  (wide)   Am B1m B2m Cm Dm Em  (narrow prints for phones).  frames come from the Mac and from the container's own
import sys; from assets import *
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; V='/home/claude/work/film/cpu/'
CROP=dict(A=(.36,.84),B1=(.30,.82),B2=(.26,.82),K=(.26,.82),C=(.36,.82),D=(.36,.84),E=(.30,.77))
# on a phone the picture is a narrow window. in the night it goes along with the ball: film frame, middle of the window
EYE=dict(D=[(0,.625),(40,.61),(72,.60),(80,.585),(84,.49),(88,.37),(92,.25),(96,.180),(104,.188),(112,.298),(120,.43),(128,.55),(136,.60)],E=[(0,.40),(72,.60)])
def eye(k):
    from scipy.interpolate import PchipInterpolator as PI
    a=np.array(EYE[k],'f'); g=PI(a[:,0],a[:,1]); return lambda f:float(g(np.clip(f,a[0,0],a[-1,0])))
def window(k,w=.42): g=eye(k); return lambda f:(g(f)-w/2,g(f)+w/2)
ok=lambda q:os.path.exists(q) and os.path.getsize(q)>1000
def src(names):
    # the first place that has a frame wins
    def p(f):
        for n in names:
            if ok(f'{n}_{f:04d}.exr'): return f'{n}_{f:04d}.exr'
        return names[0]+f'_{f:04d}.exr'
    return p
def even(fr,a,b,s):
    # the loop runs at one speed, so its frames must stand at equal distances
    for q in(s//2,s):
        w=list(range(a,b,q))
        if all(f in fr for f in w): return w
    return fr
def pack_k(s,fr,n,c):
    # half the size: it is only ever seen between the balls
    # and it must hang in the same air and the same shade as the frame it is put into
    from bare import balls,shade; a=json.load(open(CAMS+'cam_b.json'))
    def look(f,x,m):
        p=U+f'B_{f:04d}.exr'; hz=None
        if ok(p): b,_=F.load(p); hz=F.hazeof(b); x=shade(b,x,balls(a['cam'],a['f0'],f,x.shape[1],x.shape[0],1.12,3))
        return F.film(F.glare(F.air(x,m,AIR,.5,206,hz=hz),m),EVB)
    return reel(n,s,fr,look,.5,206,'b',1024,560,dw=512,dh=280,fine=True,crop=c,crf=23,gop=4)
BIG={}
def go(n):
    ph=n.endswith('m'); k=n[:-1] if ph else n; c=(window(k) if k in EYE else CROP[k]) if ph else None; q=23 if ph else {'B1':22,'B2':23,'E':22}.get(k,21); X=dict(dw=1024,dh=560,fine=True,crop=c,crf=q)
    if k=='A': nine=all(ok(U+f'A9_{f:04d}.exr') for f in range(-120,0,4)); s=src([U+'A9'] if nine else [U+'A']); fr=even(have(s,range(-120,0)),-120,0,4); r=trim(reel(n,s,fr,still_air(s,fr),.5,206,'b',2560,1400,dw=640,dh=350,crf=q-1,crop=c,poster=None if ph else '/home/claude/work/film/still_plain.webp'),0,0); r['blur']=.5; r['plate']='a0m' if ph else 'a0'
    if n=='A' and not os.environ.get('DUMP'): import still; still.bake('/home/claude/work/film/still_plain.webp',OUT+'still.webp')
    if k=='B1': s=src([U+'P'] if ph and ok(U+'P_0080.exr') else [U+'B9'] if ok(U+'B9_0080.exr') else [U+'B']); fr=have(s,range(0,81)); r=trim(reel(n,s,fr,lookB,.5,206,'b',**X),0,80)
    if k=='B2': s=src([U+'B',V+'B']); fr=have(s,range(216,523)); from bare import bare; a=json.load(open(CAMS+'cam_b.json')); r=trim(reel(n,s,fr,lookB,.5,206,'b',fix=bare(a['cam'],a['f0']),**X),216,522)
    if k=='K': s=src([V+'K',V+'Kt']); fr=have(s,range(232,449,8)); r=trim(pack_k(s,fr,n,c),216,522)
    if k=='D': s=src([U+'D',V+'D']); fr=have(s,range(0,137)); a=json.load(open(CAMS+'cam_d.json')); from night import fixer,clean_ball; r=reel(n,s,fr,lookD,.1,181,'d',n0=.4,rain=True,fix=fixer(a['cam'],a['ball']),lay=clean_ball(a['cam'],a['ball'],lambda f:V+f'N_{f:04d}.exr',F.load,ok),**{**X,'crf':q+3})
    if k=='E':
        s=src([U+'E',V+'E']); fr=have(s,range(0,73)); import steady; cam=json.load(open(CAMS+'cam_e.json')); big=BIG.get('E') or BIG.setdefault('E',steady.film_of(U+'E',cam,fr,.3,183,steady.race,log=lambda *a,**k:None)); r=reel(n,s,fr,lambda f,x,m:lookE(f,big[f].astype('f'),m),.3,183,'e',**X)
    if k=='C':
        s=src([U+'C',V+'C']); fr=have(s,range(36)); _,m=F.load(next(q+'B_0522.exr' for q in (U,V) if ok(q+'B_0522.exr')))
        r=pack.make(s,fr,OUT+n+'.mp4',2048,1120,.5,206,lookC,crf=q,gop=3,mm=m,crop=c); a=json.load(open(CAMS+'cam_b.json')); r.update(f0=0,cam=[a['cam'][522-a['f0']]]*1)
    if ph and k in EYE: g=eye(k); r['eye']=[round(g(f),4) for f in range(fr[0],{'D':137,'E':73}[k])]
    if os.environ.get('DUMP'): print('kept',n,len(fr),flush=True); return
    global meta; meta=json.load(open(MP)); meta['reels'][n]=r; json.dump(meta,open(MP,'w'),separators=(',',':')); print(n,len(fr),'of the reel',fr[:3],'...',fr[-2:],flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: go(n)
