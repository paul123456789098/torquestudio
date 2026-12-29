# the whole film, one small group of frames after another; a group that dies is taken again
# python3 farm.py OUT "A 0:96:2 .6667 24" "B 0:64:2 .6667 24" ...
import sys,os,subprocess,time
O=sys.argv[1]; G=int(os.environ.get('GROUP','6'))
def rng(x): return [i for p in x.split(',') for i in (range(*[int(k) for k in p.split(':')]) if ':' in p else [int(p)])]
for j in sys.argv[2:]:
    s,f,sc,spp=j.split(); d=f'{O}/{s}'; os.makedirs(d,exist_ok=True); bad=0
    while True:
        todo=[i for i in rng(f) if not os.path.exists(f'{d}/{s}_{i:03d}.exr')]
        if not todo or bad>6: break
        t=time.time(); n0=len(todo); subprocess.run(['nice','-n','12','python3.13','shots.py',s,','.join(map(str,todo[:G])),d,sc,spp],stdout=open('/tmp/film/farm_raw.log','w'),stderr=subprocess.STDOUT,cwd='/home/claude/umbra/film')
        left=sum(not os.path.exists(f'{d}/{s}_{i:03d}.exr') for i in todo); bad=bad+1 if left==n0 else 0; print(time.strftime('%H:%M'),s,'left',left,'of',len(rng(f)),'sec per frame',round((time.time()-t)/max(1,n0-left)),flush=True)
print('done',flush=True)
