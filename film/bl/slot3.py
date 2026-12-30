# one turn in the queue: does whatever is next on the list and leaves in time
import os,json,time,traceback
_A=os.path.expanduser('~/claude-blend/assets/re_obragris/film3/'); _O=os.path.expanduser('~/claude-blend/out/re_obragris/film3/'); _t=time.time()
_L=json.load(open(_A+'todo.json')) if os.path.exists(_A+'todo.json') else []
for it in _L:
    n=it['name']; left=[k for k in it['keys'] if not os.path.exists(_O+n+'/%s.done'%k)]
    if not left: continue
    if time.time()-_t>470: break
    print('TURN',n,len(left),flush=True); CFG=dict(it,left=left,out=_O+n+'/',home=_A,t0=_t,budget=530.)
    try: exec(compile(open(_A+it.get('script','job.py')).read(),it.get('script','job.py'),'exec'))
    except Exception: traceback.print_exc()
print('TURN over %.0f s'%(time.time()-_t),flush=True)
