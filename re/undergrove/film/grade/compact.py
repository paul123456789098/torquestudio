# throw out of the bundle what nothing points to any more
import json,sys
P='/home/claude/work/film/pk/'; M=json.load(open(P+'film.json')); B=open(P+'film.bin','rb').read(); ix=M['ix']; used=set()
def walk(x):
    if isinstance(x,str): used.add(x)
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
walk({k:v for k,v in M.items() if k!='ix'}); o=0; n={}; out=[]
for k,(a,l) in ix.items():
    if k in used: n[k]=[o,l]; out.append(B[a:a+l]); o+=l
M['ix']=n; open(P+'film.bin','wb').write(b''.join(out)); json.dump(M,open(P+'film.json','w'),separators=(',',':')); print('kept',len(n),'of',len(ix),round(len(B)/1048576,2),'->',round(o/1048576,2),'MB')
