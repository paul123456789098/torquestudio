# the film at working size on this machine, in the order in which it is needed: every second frame first
import sys,json,time,os; sys.path.insert(0,'/home/claude/og/film/bl')
import job
L={q['name']:q for q in json.load(open('/home/claude/og/film/todo.json'))}; O='/home/claude/og/film/mid/'
WD=dict(well=1344,court=1408,hall_d=1344); SP=dict(well=14,court=14,hall_d=14)
def go(n,ks):
    o=O+n+'/'; left=[k for k in ks if not os.path.exists(o+k+'.done')]
    if left: job.one(dict(L[n],left=left,out=o,home='/home/claude/og/film/bl/',t0=time.time(),budget=1e9,spp=SP.get(n,16),thr=.045,w=min(WD.get(n,1536),L[n].get('w',1536))))
K=lambda n: L[n]['keys']
# what the other machine takes last comes first here
go('well',K('well')[::2]); go('well',K('well')); go('hall_d',K('hall_d')); go('court',K('court'))
