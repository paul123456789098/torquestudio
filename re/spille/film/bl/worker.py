# one slot of the shared queue: takes the next undone shots from todo.json for up to nine minutes, then lets the neighbours in
import os,json,time,traceback,bpy
H_=os.path.expanduser('~/claude-blend/assets/re_spille/film'); O_=os.path.expanduser('~/claude-blend/out/re_spille/film/'+os.environ.get('SP_OK','ok')+'/'); os.makedirs(O_,exist_ok=True); T0_=time.time(); LIM_=float(os.environ.get('SP_SLOT','530'))
for s_ in json.load(open(H_+'/'+os.environ.get('SP_TODO','todo.json'))):
    k_=O_+s_['id']
    if os.path.exists(k_) and not (open(k_).read()=='run' and time.time()-os.path.getmtime(k_)>1200): continue
    if time.time()-T0_+s_.get('min',s_.get('est',60))>LIM_: continue
    open(k_,'w').write('run'); keep_=dict(os.environ); os.environ.update({a:str(b) for a,b in s_.get('env',{}).items()}); os.environ['SP_TAG']=s_.get('tag',s_['id']); os.environ['SP_LIM']=str(max(20,LIM_-(time.time()-T0_))); t_=time.time()
    try: exec(compile(open(H_+'/'+s_['file']).read(),s_['file'],'exec'),{'__name__':'x'}); open(k_,'w').write('ok %.1f'%(time.time()-t_)); print('DONE',s_['id'],round(time.time()-t_,1),flush=True)
    except Exception as e_:
        if str(e_)=='more': os.remove(k_); print('MORE',s_['id'],flush=True)
        else: open(k_,'w').write('fail\n'+traceback.format_exc()); traceback.print_exc()
    os.environ.clear(); os.environ.update(keep_)
print('SLOT',round(time.time()-T0_,1),'s')
