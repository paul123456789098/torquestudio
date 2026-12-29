# the calm cut of the film: behind the ball of the rainy night and behind the race the lens is wide open, in the first scene and in the climb only a few balls fly. every frame is worked out once and kept
# python3 quiet.py D E A B1
import sys,os,json,numpy as np,cv2; from multiprocessing import Pool
from assets import *; import lens; from night import fixer,clean_ball,rays,FOC
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; V='/home/claude/work/film/cpu/'; Q='/home/claude/work/film/quiet/'; os.makedirs(Q,exist_ok=True)
ok=lambda q:os.path.exists(q) and os.path.getsize(q)>1000
def first(n,f): return next((p for p in (U+f'{n}_{f:04d}.exr',V+f'{n}_{f:04d}.exr') if ok(p)),None)
def frames(n,r): return [f for f in r if first(n,f)]
def keep_(n,f,x,m): np.savez(Q+f'{n}_{f:04d}.npz',x=np.minimum(x,6e4).astype('f2'),m=m.astype('f'))
def get(n):
    # for reels.py: a frame that is already worked out
    def lay(f,x,m): z=np.load(Q+f'{n}_{f:04d}.npz'); return z['x'].astype('f'),z['m']
    return lay
_d=None
def D(f,K=52.):
    global _d
    if _d is None: a=json.load(open(CAMS+'cam_d.json')); _d=(a,fixer(a['cam'],a['ball']),clean_ball(a['cam'],a['ball'],lambda f:V+f'N_{f:04d}.exr',F.load,ok))
    a,fix,clean=_d; x,m=clean(f,*F.load(first('D',f))); m=fix(f,pack.no_drops(m,.1,181)); H,W=m.shape; c=a['cam'][f]; r=rays(c,W,H); e=np.array([a['ball'][f],-.6,.1085])-np.array(c[:3]); b=r@e; off=np.sqrt(np.maximum(e@e-b*b,0)); keep=np.where(b>0,np.clip((.1128-off)/.0016+.5,0,1),0).astype('f'); d=.1+180.9*m; fo=max(float(FOC(f)),float(np.linalg.norm(e))-.11)
    keep_('D',f,lens.wide(x,(K*W/2048*np.clip(1-fo*1.10/d,0,1)).astype('f'),keep),m); return f
_e=None
def E(f,K=40.):
    a=json.load(open(CAMS+'cam_e.json')); x=np.load(Q+f'big_{f:04d}.npy').astype('f'); _,m=F.load(first('E',f)); H,W=m.shape; c=a['cam'][f]; r=rays(c,W,H); C=np.array(c[:3]); keep=np.zeros((H,W),'f')
    for k,bx in enumerate(a['balls'][f-a['f0']]): e=np.array([bx,36.5+1.22*(k+.5),.244])-C; b=r@e; off=np.sqrt(np.maximum(e@e-b*b,0)); keep=np.maximum(keep,np.where(b>0,np.clip((.2425-off)/.0022+.5,0,1),0).astype('f'))
    x=F.air(x,m,.10,.3,183,(.5,.5,.6)); d=.3+182.7*m; fo=float(np.interp(f,[0,36,72],[8.2,5,2.9])); keep_('E',f,lens.wide(x,(K*W/2048*np.clip((1-fo*1.9/d)/(1-fo*1.9/140),0,1)**1.2).astype('f'),keep),m); return f
def A(f): import fewer; x,m=F.load(U+f'A9_{f:04d}.exr'); y,k=fewer.lay_A(f,x,m); keep_('A',f,y,fewer.ball_depth(f,k,fewer.cams()[0],fewer.KEEP)); return f
def B1(f): import fewer; x,m=F.load(U+f'B9_{f:04d}.exr'); keep_('B1',f,*fewer.lay_B1(f,x,m)); return f
def one(a): cv2.setNumThreads(1); return globals()[a[0]](a[1])
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t=time.time(); fr={'D':lambda:frames('D',range(137)),'E':lambda:frames('E',range(73)),'A':lambda:list(range(-120,0,4)),'B1':lambda:frames('B9',range(81))}[n]()
        if n=='E' and not ok(Q+f'big_{fr[-1]:04d}.npy'):
            import steady; big=steady.film_of(U+'E',json.load(open(CAMS+'cam_e.json')),fr,.3,183,steady.race,log=lambda *a,**k:None); [np.save(Q+f'big_{f:04d}.npy',big[f]) for f in fr]; del big; print('E steady',round(time.time()-t),'s',flush=True)
        with Pool(2) as p:
            for i,f in enumerate(p.imap_unordered(one,[(n,f) for f in fr if not ok(Q+f'{n}_{f:04d}.npz') or os.environ.get('AGAIN')])):
                if i%10==0: print(n,f,round(time.time()-t),'s',flush=True)
        print(n,'done',len(fr),round(time.time()-t),'s',flush=True)
