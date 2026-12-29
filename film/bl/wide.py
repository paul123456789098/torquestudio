# one key of a set through a wider lens, to see what leaves the frame next to the camera: -- set key overscan w spp
import sys,json,time; sys.path.insert(0,'/home/claude/og/film/bl')
import job
n,k,ov,w,sp=sys.argv[sys.argv.index('--')+1:]; it=[q for q in json.load(open('/home/claude/og/film/todo.json')) if q['name']==n][0]
job.one(dict(it,left=[k],ov=float(ov),out='/home/claude/og/film/final_w/%s/'%n,home='/home/claude/og/film/bl/',t0=time.time(),budget=1e9,spp=int(sp),thr=.03,w=int(w)))
