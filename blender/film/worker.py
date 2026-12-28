"""renders whatever is still missing from todo.json until the time of this slot is up"""
import os,sys,json,time,glob
T0=time.time(); A=os.path.expanduser('~/claude-blend/assets/re_spiko/film/'); O=os.path.expanduser('~/claude-blend/out/re_spiko/film/')
if not os.path.isdir(A): A=os.path.dirname(os.path.abspath(__file__))+'/'; O=os.environ.get('SPIKO_FILM','/home/claude/film/final/')
sys.path.insert(0,A); LIM=float(os.environ.get('SPIKO_LIMIT','530')); GPU=os.environ.get('SPIKO_GPU','1')
import shots
from fb import cli
for t in json.load(open(A+'todo.json')):
    a=cli(['--shot',t['shot'],'--f',str(t['f']),'--w',str(t.get('w',1920)),'--h',str(t.get('h',0)),'--spp',str(t.get('spp',48)),'--thresh',str(t.get('thresh',.02)),'--gpu',GPU,'--geo',os.environ.get('SPIKO_GEO',A),'--crop='+t.get('crop',''),'--vec',str(t.get('vec',1)),'--out',O+t.get('dir',t['shot'])+'/%04d.exr','--set',json.dumps(t.get('set',{}))])
    miss=[f for f in a.frames if not os.path.exists(a.out%int(f))]
    if not miss: continue
    left=LIM-(time.time()-T0)
    if left<45: print('slot is full'); break
    a.frames=miss; a.limit=left-25; print('task',t['shot'],len(miss),'frames missing,',round(left),'s left',flush=True)
    try: shots.SHOTS[t['shot']](a)
    except Exception as e: import traceback; traceback.print_exc()
print('worker done',round(time.time()-T0))
