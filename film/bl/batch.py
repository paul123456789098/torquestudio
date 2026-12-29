# the whole shooting list at draft size, here on the processor
import sys,json,time,os; sys.path.insert(0,'/home/claude/og/film/bl')
L=json.load(open('/home/claude/og/film/todo.json')); a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]); W=int(a.get('w',720)); SP=int(a.get('spp',28)); OUT='/home/claude/og/film/%s/'%a.get('out','draft')
import job
for it in L:
    if a.get('only') and it['name'] not in a['only'].split(','): continue
    o=OUT+it['name']+'/'; left=[k for k in it['keys'] if not os.path.exists(o+k+'.done')]
    if left: c=dict(it,left=left,out=o,home='/home/claude/og/film/bl/',t0=time.time(),budget=1e9,spp=SP,thr=float(a.get('thr',.04))); c['w']=min(W,it.get('w',2560)); c['w']=min(480 if a.get('out','draft')=='draft' else 720,c['w']) if it['name'].startswith('hall_i') or it['name']=='bay16l' else c['w']; job.one(c)
