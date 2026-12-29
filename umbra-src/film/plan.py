# render.json -> the list of jobs for the servers: every job takes a few frames of one shot
import json,os
R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'render.json'))); J=[]
for q in R['shots']:
    f=q['frames']; f=[i for p in f.split(',') for i in (range(*map(int,p.split(':'))) if ':' in p else [int(p)])]; n=q['per']
    for k in range(0,len(f),n): J.append(dict(name='%s-%03d'%(q['shot'],f[k]),shot=q['shot'],frames=','.join(map(str,f[k:k+n])),scale=q['scale'],spp=q['spp']))
print('jobs='+json.dumps(J))
