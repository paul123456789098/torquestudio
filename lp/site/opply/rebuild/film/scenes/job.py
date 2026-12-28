# one queue job: FJOB is a python expression list run in turn, each timed
import sys,os,time,subprocess,traceback
F=os.path.expanduser('~/claude-blend/assets/re_opply/film'); sys.path.insert(0,F); sys.path.insert(0,os.path.dirname(F)); OUT=os.path.expanduser('~/claude-blend/out/re_opply/film/'); os.makedirs(OUT,exist_ok=True)
try: subprocess.Popen(['caffeinate','-i','-w',str(os.getpid())])
except Exception: pass
import importlib
for e in os.environ['FJOB'].split(';;'):
    t=time.time()
    try:
        m,c=e.split(':',1); mod=importlib.import_module(m); eval(c,dict(vars(mod),OUT=OUT)); print('>>',e,round(time.time()-t,1),flush=True)
    except Exception: traceback.print_exc(); print('>> FAIL',e,flush=True)
