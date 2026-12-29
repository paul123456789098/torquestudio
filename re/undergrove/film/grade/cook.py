# work out grades, distances and motion for final frames as they land, so the bundle has nothing left to wait for
import sys; sys.argv=['x','-','28']; import time
exec(open('/home/claude/work/film/bundle.py').read().split("if __name__=='__main__':")[0])
DONE=set(); T=time.time(); once=bool(os.environ.get('ONCE'))
while True:
    n=0
    for s in(os.environ.get('SH') or 't1,tray,cave,cellar,row').split(','):
        L=reel(s,N[s]); C=camtable(s); P=PLAN[s]
        for i,e in enumerate(L):
            k=(e[1],os.path.getmtime(e[1]))
            if k not in DONE: picture(s,e,C); owner(e,s); DONE.add(k); n+=1; print(s,e[0],'%.0f'%(time.time()-T),flush=True)
            if i and (os.environ.get("ALL") or P.index(L[i][0])-P.index(L[i-1][0])==1):
                q=(k,L[i-1][1],os.path.getmtime(L[i-1][1]))
                if q not in DONE: moves(s,L[i-1],e,C); DONE.add(q); n+=1
    if once: break
    if not n: time.sleep(15)
