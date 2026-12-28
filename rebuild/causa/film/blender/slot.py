# one turn in the queue: does whatever is next on the list and leaves in time
import os,json,time,traceback
_A=os.path.expanduser('~/claude-blend/assets/re_causa/film/'); _O=os.path.expanduser('~/claude-blend/out/re_causa/film/'); _t=time.time()
for it in json.load(open(_A+'todo.json')):
    n=it['cfg']['name']; fr=it['cfg']['frames']; left=[k for k in fr if not os.path.exists(_O+n+'/%04d.exr'%k)]
    if not left: continue
    if time.time()-_t>470: break
    print('TURN',n,len(left),flush=True); CFG=dict(it['cfg'],budget=535.)
    try: exec(compile(open(_A+it['script']).read(),it['script'],'exec'))
    except Exception: traceback.print_exc()
print('TURN over %.0f s'%(time.time()-_t),flush=True)
