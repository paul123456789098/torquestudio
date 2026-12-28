# renders what the plan asks for until its time is up; the next job goes on from there
import os,sys,time,json; T0=time.time(); H=os.path.expanduser('~/claude-blend/assets/re_obskura/film'); O=os.path.expanduser('~/claude-blend/out/re_obskura/film')
if not os.path.isdir(H): H=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(H,'out')
sys.path.insert(0,H); 
for m in('look','exit','geo','glyphs','drop','pose','fall','turn','endshot'): sys.modules.pop(m,None)
BUD=float(globals().get('BUDGET',540)); WHO=globals().get('ONLY'); GPU='claude-blend' in H
plan=json.load(open(os.path.join(H,'plan.json'))); print('WORKER',time.strftime('%H:%M:%S'),'budget',BUD,flush=True); last=0.; n=0
for sh in plan:
    if WHO and sh['name'] not in WHO: continue
    d=os.path.join(O,sh['name']); os.makedirs(d,exist_ok=True); todo=[f for f in sh['frames'] if not os.path.exists(os.path.join(d,f"{sh.get('tag','f')}{f:04d}.exr"))]
    if not todo: continue
    if time.time()-T0>BUD-15: break
    mod=__import__(sh['module']); shot=mod.Shot(sh,GPU); print('BUILD',sh['name'],round(time.time()-T0,1),'todo',len(todo),flush=True); stop=False
    for f in todo:
        if time.time()-T0+last*1.15>BUD: stop=True; break
        p=os.path.join(d,f"{sh.get('tag','f')}{f:04d}.exr")
        if os.path.exists(p): continue
        t=time.time(); shot.frame(f,p); last=time.time()-t; n+=1; print('FRAME',sh['name'],f,round(last,2),os.path.getsize(p) if os.path.exists(p) else 'LOST',flush=True)
    if stop: break
print('WORKER end',n,'frames',round(time.time()-T0,1),flush=True)
