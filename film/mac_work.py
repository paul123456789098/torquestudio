# one turn on the card: go through the plan, take the first task with frames still missing, work up to nine minutes, leave
import os,sys,json,zipfile,time,traceback
T0=time.time(); b=os.path.expanduser('~/claude-blend'); A=b+'/assets/re_tx'; O=b+'/out/re_tx/film'; LIM=540
plan=json.load(open(A+'/plan.json')) if os.path.exists(A+'/plan.json') else []; did=0
for t in plan:
    left=T0+t.get('limit',LIM)-time.time()
    if left<(75 if did else 1): break
    bad=f"{O}/{t['name']}_{t['ver']}.broken"
    if os.path.exists(bad): continue
    miss=[f for f in t['frames'] if not os.path.exists(f"{O}/{t['name']}_{f:04d}.exr")]
    if not miss: continue
    d=f"{A}/film_{t['ver']}"
    if not os.path.isdir(d): zipfile.ZipFile(d+'.zip').extractall(d)
    for m in list(sys.modules):
        if getattr(sys.modules[m],'__file__',None) and '/re_tx/film_' in str(sys.modules[m].__file__): del sys.modules[m]
    sys.path[:]=[p for p in sys.path if '/re_tx/film_' not in p]; sys.path.insert(0,d); sys.dont_write_bytecode=True; os.environ['TX_LIMIT']=str(T0+t.get('limit',LIM)); print('TASK',t['name'],t['ver'],len(miss),'frames left',flush=True); did+=1
    sys.argv=['x','--','f='+','.join(map(str,miss+[10**6] if len(miss)==1 else miss)),'out='+O+'/'+t['name'],*t['args']]; f=f"{d}/{t['shot']}.py"
    try: exec(compile(open(f).read(),f,'exec'),{'__file__':f,'__name__':'__main__'})
    except BaseException: e=traceback.format_exc(); print(e,flush=True); open(bad,'w').write(e)
if not did: print('nothing to do')
print('TURN',round(time.time()-T0,1),flush=True)
