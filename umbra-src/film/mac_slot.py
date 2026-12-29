# one turn in the Mac's queue: take the frames that are still missing, stop in time for the next in line
import os,sys,time,json,traceback
T=time.time(); B=os.path.expanduser('~/claude-blend/'); A=B+'assets/re_umbra/'; os.environ.update(UMBRA_ROOT=A,UMBRA_TEX=A+'tex/',UMBRA_GPU='METAL',ADAPT='.03',AMIN='12'); sys.path.insert(0,A+'film'); sys.argv=['slot']
O=B+'out/re_umbra/film/'
for q in json.load(open(A+'todo.json')):
    s,f,sc,spp=q[:4]; d=O+(q[4] if len(q)>4 else s); todo=[i for i in f if not os.path.exists('%s/%s_%03d.exr'%(d,s,i))]
    if not todo or os.path.exists(A+'skip_'+s): continue
    if time.time()-T>400: break
    print('TURN',s,len(todo),'left',flush=True)
    try: import shots; shots.run(s,todo,d,sc,spp,until=T+480)
    except Exception: traceback.print_exc()
    print('SPENT',round(time.time()-T),flush=True)
