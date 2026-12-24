import json,sys
for f in sys.argv[1:]:
    R=[json.loads(l) for l in open(f)]; R=[r for r in R]; t0=min(r['st'] for r in R); R.sort(key=lambda r:r['st']); print('=====',f,'%.1f MB, cut off %.1f MB'%(sum(r['o'] for r in R)/1e6,sum(r['o'] for r in R if r.get('cut'))/1e6))
    for r in R:
        if r['o']>30000 or 'alpha' in r['f']: print('%6.1f -> %6.1f u%d %6.0fk of %6.0fk %s %s %s'%((r['st']-t0)/1e3,(r['e']-t0)/1e3,r['u'],r['o']/1e3,r['n']/1e3,'CUT' if r.get('cut') else '   ',r['f'][-44:],r['r']))
