# a few keys of one item, small and quick: -- name k1,k2 w spp out
import sys,json,time; sys.path.insert(0,'/home/claude/og/film/bl')
import job
n,ks,w,sp,out=sys.argv[sys.argv.index('--')+1:]; it=[q for q in json.load(open('/home/claude/og/film/todo.json')) if q['name']==n][0]
job.one(dict(it,left=ks.split(','),out='/home/claude/og/film/%s/%s/'%(out,n),home='/home/claude/og/film/bl/',t0=time.time(),budget=1e9,spp=int(sp),thr=.05,w=int(w)))
