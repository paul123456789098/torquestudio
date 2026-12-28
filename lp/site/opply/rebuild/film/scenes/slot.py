# one turn in the shared queue: takes the list todo.json, renders what is still missing, leaves after nine minutes
import sys,os,time,json,subprocess,traceback,importlib,glob
T0=time.time(); F=os.path.expanduser('~/claude-blend/assets/re_opply/film'); sys.path.insert(0,F); sys.path.insert(0,os.path.dirname(F)); OUT=os.path.expanduser('~/claude-blend/out/re_opply/film/'); os.makedirs(OUT,exist_ok=True); os.environ['FJOB']='1'
LIM=float(os.environ.get('FLIM','540'))
try: todo=json.load(open(F+'/todo.json'))
except Exception as e: print('>> no list',e); todo=[]
if todo:
    try: subprocess.Popen(['caffeinate','-i','-w',str(os.getpid())])
    except Exception: pass
n=0; per=0
nm=lambda f:'%04d'%(f if f==int(f) else 5000+int(round(f*2)))   # half moments get names after 5000
for t in todo:
    d=OUT+t['name']+'/'; os.makedirs(d,exist_ok=True); miss=[f for f in t['frames'] if not os.path.exists(d+nm(f)+'.exr')]
    if not miss: continue
    if time.time()-T0>LIM-max(25,per*2): break
    try:
        mod=t['mod']; port=t.get('port')
        if port or 'up' in sys.modules: import up
        if port: m,S=up.start(mod,t); fr=lambda f:up.frame(mod,m,S,f)
        else:
            if 'up' in sys.modules: up.before(mod,False)
            m=importlib.import_module(mod); S=m.start(t); fr=lambda f:m.frame(S,f)
        print('>> set',t['name'],round(time.time()-T0,1),flush=True)
        for f in miss:
            if time.time()-T0>LIM-per*1.3: raise SystemExit
            a=time.time(); tmp=d+'tmp_'+nm(f)+'.exr'; fr(f); S.shot(tmp); os.replace(tmp,d+nm(f)+'.exr'); per=time.time()-a; n+=1; print('>>',t['name'],f,round(per,1),flush=True)
    except SystemExit: break
    except Exception: traceback.print_exc(); print('>> FAIL',t['name'],flush=True)
print('>> frames',n,'in',round(time.time()-T0,1))
