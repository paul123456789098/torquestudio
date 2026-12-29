# one turn on the card: goes down the list, renders what is missing, gives the card back in time
import os,sys,time,traceback
F=os.path.expanduser('~/claude-blend/assets/re_undergrove/film') if sys.platform=='darwin' else '/home/claude/work/film'; O=os.path.expanduser('~/claude-blend/out/re_undergrove/film') if sys.platform=='darwin' else '/home/claude/work/mac/out/re_undergrove/film'; os.makedirs(O,exist_ok=True)
sys.path.insert(0,F); T=time.time(); LIM=float(os.environ.get('LIM','540'))
for line in open(F+'/todo.txt').read().splitlines():
    line=line.split('#')[0].strip()
    if not line: continue
    kv=dict(a.split('=',1) for a in line.split()); need=float(kv.pop('NEED','45'))
    if time.time()-T+need>LIM: print('no time for',line,flush=True); continue
    old=dict(os.environ); os.environ.update(kv); os.environ['DEADLINE']=str(T+LIM); print('>>',line,flush=True)
    for m in [m for m,x in list(sys.modules.items()) if str(getattr(x,'__file__',None) or '').startswith(F)]: del sys.modules[m]   # every shot sets up its own world, nothing may linger from the one before
    try: exec(compile(open(F+'/takes.py').read(),'takes.py','exec'),{'__name__':'__main__','__file__':F+'/takes.py'})
    except SystemExit: pass
    except Exception: traceback.print_exc()
    os.environ.clear(); os.environ.update(old)
print('slot done %.0fs'%(time.time()-T),flush=True)
