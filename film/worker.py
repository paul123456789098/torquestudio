# runs waiting tasks one after another inside a single queue job, leaves the card to the others after BUDGET seconds. tasks added while it runs are picked up
# every task is gone through four times: a frame or two to look at, every fourth key, every second, all
import os,sys,time,glob,traceback
T0=time.time(); BUDGET=float(os.environ.get('VERA_BUDGET','530'))
FILM=os.path.expanduser('~/claude-blend/assets/re_vera/film'); OUTF=os.path.expanduser('~/claude-blend/out/re_vera/film'); os.makedirs(OUTF+'/done',exist_ok=True)
def left(): return BUDGET-(time.time()-T0)
print('VERA WORKER',time.strftime('%H:%M:%S'),flush=True); tried=set(); mark=lambda n,st: OUTF+'/done/'+n+('' if st==1 else '.s%d'%st)
def nxt():
    for st in (0,4,2,1):
        for f in sorted(glob.glob(FILM+'/tasks/*.py')):
            n=os.path.basename(f)[:-3]
            if os.path.exists(mark(n,1)) or os.path.exists(mark(n,st)) or (f,st) in tried: continue
            return f,n,st
while left()>25:
    q=nxt()
    if not q: break
    f,n,st=q; t=time.time(); g={'__name__':'__task__','left':left,'FILM':FILM,'OUTF':OUTF,'TASK':n,'STEP':st}; tried.add((f,st))
    try: exec(compile(open(f).read(),f,'exec'),g); ok=g.get('FINISHED',True)
    except Exception: traceback.print_exc(); ok=False; open(OUTF+'/done/'+n+'.err','w').write(traceback.format_exc())
    print('TASK',n,'step',st,'finished' if ok else 'to be continued','%.1fs'%(time.time()-t),flush=True)
    if ok: open(mark(n,st),'w').write('%.1f'%(time.time()-t))
print('VERA WORKER END %.1fs'%(time.time()-T0),flush=True)
