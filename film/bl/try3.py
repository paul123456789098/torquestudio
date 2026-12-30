# small quick drafts of every set, here: -- names w spp
import sys,json,time; sys.path.insert(0,'/home/claude/og/film/bl')
import job
ns,w,sp=sys.argv[sys.argv.index('--')+1:]; T=json.load(open('/home/claude/og/film/todo3.json')); D='/home/claude/og/film/draft3/'
import os
for n in ns.split(','):
    for it in T:
        if it['name']!=n and not (n.endswith('*') and it['name'].startswith(n[:-1])): continue
        left=[k for k in it['keys'] if not os.path.exists(D+it['name']+'/%s.done'%k)]
        if left: job.one(dict(it,left=left,out=D+it['name']+'/',home='/home/claude/og/film/bl/',t0=time.time(),budget=1e9,spp=int(sp),thr=.08,w=min(int(w),it.get('w',99999))))
