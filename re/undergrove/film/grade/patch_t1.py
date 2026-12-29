# put one shot, worked out afresh, into the bundle that is already there: python3 patch_t1.py t1
import sys; S_=sys.argv[1]; sys.argv=['x','-','28']; exec(open('/home/claude/work/film/bundle.py').read().split("if __name__=='__main__':")[0])
M=json.load(open(PK+'film.json')); B=open(PK+'film.bin','rb').read(); m,blob=shot(S_); old=M['shots'].get(S_,{}); hi=old.get('hi')
if hi: m['hi']={str(min(range(m['n']),key=lambda j:abs(m['t'][j]-(old['t'][int(k)] if 't' in old else int(k))))):v for k,v in hi.items()}
M['shots'][S_]=m; dense(M,blob); o=len(B); add=[]
for k,b in blob.items(): M['ix'][k]=[o,len(b)]; o+=len(b); add.append(b)
open(PK+'film.bin','wb').write(B+b''.join(add)); json.dump(M,open(PK+'film.json','w'),separators=(',',':')); print(S_,m['n'],sum(len(b) for b in add)//1024,'KB','distances',sum(len(blob[q[0]]) for q in m['d'])//1024,'KB')
