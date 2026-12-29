# shoots what is still missing, as long as there is time. Called by every slot of the queue
import os,sys,time,json,traceback
def _go(P,O,T0,limit=560,gpu=True,only=None,scale=1.0,spp=None,cpu_tex=None):
    H=os.path.join(P,'film'); D=os.path.join(O,'film'); os.makedirs(D,exist_ok=True); sys.path.insert(0,H); os.environ['LL_TEX']=cpu_tex or 't2k'
    log=lambda *a:(print(*a,flush=True),open(D+'/log.txt','a').write(time.strftime('%d %H:%M:%S ')+' '.join(str(x) for x in a)+'\n'))
    cfg=json.load(open(H+'/plan.json')); L=[x for x in cfg['takes'] if not only or x[0] in only]; W,Hh,S=cfg['plate']; w,h,s=cfg['frame']
    name=lambda x: dict(p='pl_%s',b='bare_%s',k='coin_%s',m='mi_%s',u='un_%s',o='ov_%s').get(x[0],'')%x[1] if x[0] in 'pbkmuo' else 'arm_%s_%d'%(x[1],x[2]) if x[0]=='a' else 'cl_%s_%02d'%(x[1],x[2]); left=[x for x in L if not os.path.exists(D+'/'+name(x)+'.json')]
    if not left: log('all takes are there'); return
    log('left',len(left),'first',name(left[0]))
    if not any(os.path.exists(q+'/street.blend') for q in(H,'/home/claude/lib')): log('no set here'); return
    import film as FI,takes as TK,shoot; from film import bpy
    FI.reels; F=FI.open_set(rain=9000,coins=True,table=True,faq=True)
    if gpu: shoot.gpu_on()
    est=dict(p=150,c=30,b=60,k=25,a=12,m=36,u=160,o=130); est.update(json.load(open(D+'/est.json')) if os.path.exists(D+'/est.json') else {}); log('set open %.0fs'%(time.time()-T0)); first=True
    for x in left:
        e=est[x[0]]*(1.15 if x[0]=='p' else 1.05)+(25 if first else 0)
        if time.time()-T0+e>limit:
            if x[0]!='c': continue                                  # maybe a frame still fits
            break
        n=name(x); t=time.time(); tmp=D+'/_'+n
        try:
            if x[0]=='p': TK.plate(F,x[1],tmp,round(W*scale),round(Hh*scale),spp or S,gpu=gpu)
            elif x[0]=='b': TK.bare(F,tmp,round(W*scale),round(Hh*scale),spp or S,gpu)
            elif x[0]=='k': TK.coin(F,tmp,round(W*scale),round(Hh*scale),spp or S,gpu)
            elif x[0]=='u': TK.under(F,x[1],tmp,round(W*scale),round(Hh*scale),spp or S,gpu)
            elif x[0]=='o': TK.over(F,x[1],tmp,round(W*scale),round(Hh*scale),spp or S+64,gpu)
            elif x[0]=='m': TK.air(F,x[1],tmp,round(W*scale),round(Hh*scale),spp or 96,gpu)
            elif x[0]=='a': TK.arm(F,x[1],x[2],tmp,round(W*scale),round(Hh*scale),spp or 128,gpu)
            else: q=scale*(1920/w if x[1] in cfg.get('small',[]) else 1); TK.frame(F,x[1],x[2],tmp,round(w*q),round(h*q),spp or s,gpu=gpu)
        except Exception: log('FAIL',n,traceback.format_exc()[-600:]); continue
        zt=D+'/_z'+n; os.path.exists(zt+'.exr') and os.replace(zt+'.exr',D+'/'+('zc'+n[2:] if x[0]=='c' else 'z'+n)+'.exr'); os.replace(tmp+'.exr',D+'/'+n+'.exr'); os.replace(tmp+'.json',D+'/'+n+'.json'); d=time.time()-t; k=x[0]
        if not first: est[k]=d if k in 'pbkmuo' else est[k]*.5+d*.5; json.dump(est,open(D+'/est.json','w'))
        first=False; log(n,'%.1fs'%d)
    log('stop %.0fs'%(time.time()-T0))

def go(P,O,limit=560,**k):
    """if something breaks, say so and wait for the scripts to be mended while the slot lasts"""
    T0=time.time(); H=os.path.join(P,'film'); D=os.path.join(O,'film'); os.makedirs(D,exist_ok=True)
    while True:
        try: _mod()._go(P,O,T0,limit,**k); return
        except Exception:
            t=time.time(); open(D+'/log.txt','a').write(time.strftime('%d %H:%M:%S ')+'BROKEN '+traceback.format_exc()[-1800:]+'\n'); traceback.print_exc()
            while time.time()-T0<limit-100:
                time.sleep(3)
                if any(os.path.getmtime(os.path.join(H,f))>t for f in os.listdir(H) if f.endswith('.py')): time.sleep(2); break
            else: return
            for m in ('run','film','takes','moves','set','shoot','dress','faq','coins','table','mats','kit','lantern'): sys.modules.pop(m,None)
def _mod():
    import importlib; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H] if sys.path[0]!=H else []; sys.modules.pop('run',None); return importlib.import_module('run')
