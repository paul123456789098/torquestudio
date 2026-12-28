# one place in the queue: takes my unfinished frames in the order of plan.json and stops in good time for the neighbours
import os,sys,json,time,traceback
B=os.path.expanduser('~/claude-blend/assets/re_clover/film'); O=os.path.expanduser('~/claude-blend/out/re_clover/film'); T0=time.time(); LIMIT=float(os.environ.get('SLOT','545'))
for name,most in json.load(open(B+'/plan.json')):
    if name=='quiet':
        if not os.path.exists(B+'/quiet_done'): print('QUIET',most,flush=True); time.sleep(most); open(B+'/quiet_done','w').write('1'); print('QUIET END',flush=True)
        continue
    j=B+'/todo/'+name+'.json'
    if not os.path.exists(j): continue
    t=json.load(open(j)); d=O+'/'+t['name']; os.makedirs(d,exist_ok=True); FR=[(d+'/'+f[0]+'.exr',f[1]) for f in t['frames']]; left=[f for f in FR if not os.path.exists(f[0])][:most]; sec=float(t.get('sec',25))
    if not left: continue
    if time.time()-T0>LIMIT-sec-12: continue
    print('TASK',name,len(left),'of',len(FR),flush=True); sys.argv=[t['script'],str(t['w']),str(t['h']),str(t['spp']),left[0][0]]+t['args'].split()
    try: exec(compile(open(B+'/'+t['script']).read(),t['script'],'exec'),{'__name__':'slot','FRAMES':left,'DEADLINE':T0+LIMIT-sec})
    except Exception: traceback.print_exc()
    print('SPENT',round(time.time()-T0),flush=True)
