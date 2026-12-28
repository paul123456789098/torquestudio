# takes the next undone shots from todo.json until the slot is used up (9 minutes)
import os,json,time,sys,traceback
H=os.path.expanduser('~/claude-blend/assets/re_sonde/film'); O=os.path.expanduser('~/claude-blend/out/re_sonde/film/'); T0=time.time(); LIM=540
sys.path.insert(0,H)
for s in json.load(open(H+'/todo.json')):
    k=O+s['id']+'.ok'
    if os.path.exists(k) and open(k).read()!='part': continue
    if time.time()-T0+s.get('est',60)>LIM: continue
    open(k,'w').write('run'); a=dict(s.get('a',{})); a['__name__']='x'; a['T_END']=T0+LIM; f=H+'/'+s['file']; a['__file__']=f; t=time.time()
    try: exec(compile(open(f).read(),f,'exec'),a); open(k,'w').write('ok %.1f'%(time.time()-t)); print('DONE',s['id'],round(time.time()-t,1),flush=True)
    except SystemError as e:
        print('PAUSED',s['id'],flush=True); open(k+'_part','w').write('part'); open(k,'w').write('part'); break
    except Exception: open(k,'w').write('fail\n'+traceback.format_exc()); traceback.print_exc()
print('SLOT',round(time.time()-T0,1),'s')
