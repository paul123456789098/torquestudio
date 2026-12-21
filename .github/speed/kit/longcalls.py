# python3 longcalls.py <profile.json> <root function name> [min ms]  -> each long run of one root call, and the functions that filled it
import json,sys
p=json.load(open(sys.argv[1])); root=sys.argv[2]; mn=float(sys.argv[3]) if len(sys.argv)>3 else 60
N={n['id']:n for n in p['nodes']}; par={}
for n in p['nodes']:
    for c in n.get('children',[]): par[c]=n['id']
def nm(i):
    f=N[i]['callFrame']; return (f['functionName'] or '(anon)')+':'+str(f['lineNumber'])+':'+str(f['columnNumber'])
memo={}
def path(i):
    if i in memo: return memo[i]
    r=[i]; x=i
    while x in par: x=par[x]; r.append(x)
    memo[i]=r[::-1]; return memo[i]
t=p['startTime']; run=None; runs=[]
for s,dt in zip(p['samples'],p['timeDeltas']):
    t+=dt; pa=path(s); k=next((i for i,x in enumerate(pa) if N[x]['callFrame']['functionName']==root),None)
    if k is None:
        if run and (t-run['last'])>1500: runs.append(run); run=None
        continue
    if run is None or t-run['last']>4000:
        if run: runs.append(run)
        run={'start':t,'last':t,'incl':{},'self':{}}
    run['last']=t
    for x in set(nm(y) for y in pa[k+1:]): run['incl'][x]=run['incl'].get(x,0)+dt/1000
    run['self'][nm(s)]=run['self'].get(nm(s),0)+dt/1000
if run: runs.append(run)
for r in runs:
    d=(r['last']-r['start'])/1000
    if d<mn: continue
    print('--- at %.1f s, %d ms'%((r['start']-p['startTime'])/1e6,d)); print('   inside:',', '.join('%s %d'%(k,v) for k,v in sorted(r['incl'].items(),key=lambda a:-a[1])[:14])); print('   self:  ',', '.join('%s %d'%(k,v) for k,v in sorted(r['self'].items(),key=lambda a:-a[1])[:8]))
