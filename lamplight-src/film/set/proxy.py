# rough copies of every take, for building the page while the real ones wait in the queue; exact distance for the final ones
import sys,os,json,time,traceback; sys.path.insert(0,'/home/claude/film'); os.environ['LL_TEX']='t512'
import film as FI,takes as TK,moves as MV; from film import *
D='/home/claude/px/'; F=FI.open_set(rain=2500,coins=True,table=True,faq=True); cfg=json.load(open('/home/claude/film/plan.json'))
def go(n,f):
    if os.path.exists(D+n+'.ok'): return
    t=time.time()
    try: f()
    except Exception: traceback.print_exc(); return
    open(D+n+'.ok','w').write('1'); print(n,'%.0fs'%(time.time()-t),flush=True)
T=cfg['takes']
for x in [q for q in T if q[0]=='p']:
    k=x[1]; go('pl_'+k,lambda: TK.plate(F,k,D+'pl_'+k,1440,810,8)); F.mode=''
    go('zp_'+k,lambda: (TK.regroup(F,k),FI.stand(F,k),TK.CN.show(F,F.coins,130 if k in 'GRMTFX' else None),F.P['arm'].__setattr__('hide_render',k in 'HVCGR'),TK.depth(F,D+'zp_'+k,2880,1620),F.P['arm'].__setattr__('hide_render',False))); F.mode=''
O=['HV','VC','TF','MT','RM','CG','GR','FX']
for x in sorted([q for q in T if q[0]=='c'],key=lambda q:(O.index(q[1]),q[2])):
    n='%s_%02d'%(x[1],x[2]); go('cl_'+n,lambda: TK.frame(F,x[1],x[2],D+'cl_'+n,480,270,8))
    go('zc_'+n,lambda: (MV.put(F,MV.at(x[1][0],x[1][1],x[2]/(MV.N[x[1]]-1))),TK.depth(F,D+'zc_'+n,1920,1080)))
print('all done')
