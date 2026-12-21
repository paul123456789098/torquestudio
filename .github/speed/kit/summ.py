import json,glob,sys,os
d=sys.argv[1]
for prof in ('phone','desk'):
    print('==',prof)
    print(f"{'page':22s} {'fcp':>6s} {'lcp':>6s} {'quiet':>6s} {'req':>4s} {'KB':>6s} {'LTsum':>6s} {'LTmax':>6s} | rest: {'ticks':>5s} {'draw/f':>6s} {'js%':>4s} {'tmr':>4s} {'anim':>4s} {'vid':>3s} | move: {'fps':>4s} {'p95':>5s} {'>50':>4s} {'tex':>4s} {'js%':>4s} {'lay/s':>5s}")
    for f in sorted(glob.glob(f'{d}/*-{prof}.json')):
        o=json.load(open(f)); L=o['load']; R=o.get('rest',[]); M=o.get('move',{})
        w=max(R,key=lambda r:(r['perFrame'],r['main'])) if R else {}
        print(f"{os.path.basename(f)[:-len(prof)-6][:22]:22s} {L['fcp'] or 0:6d} {L['lcp'] or 0:6d} {L['quietAfterMs']:6d} {L['requests']:4d} {L['bytes']//1024:6d} {L['longTaskSum']:6d} {L['longTaskMax']:6d} |       {min(r['ticks'] for r in R) if R else 0:5.0f} {w.get('perFrame',0):6.0f} {max(r['main'] for r in R) if R else 0:4.0f} {max(r['timers'] for r in R) if R else 0:4.0f} {max(r['anims'] for r in R) if R else 0:4d} {max(r['videos'] for r in R) if R else 0:3d} |       {M.get('ticksPerSec',0):4.0f} {M.get('p95') or 0:5.0f} {M.get('over50',0):4d} {M.get('texUploads',0):4d} {M.get('main',0):4.0f} {M.get('layoutsPerSec',0):5.0f}")
        if len(sys.argv)>2:
            for x in o.get('findings',[]): print('      -',x[:300])
