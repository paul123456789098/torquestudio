# single pictures or a whole reel exchanged in the finished bundle, everything else stays byte for byte.  python3 swap.py name file
import sys,json
P='/home/claude/work/film/pk/'
def swap(new,also=None):
    M=json.load(open(P+'film.json')); B=open(P+'film.bin','rb').read(); o=0; out=[]; ix={}
    for k,(a,l) in sorted(M['ix'].items(),key=lambda x:x[1][0]): d=new.get(k,B[a:a+l]); ix[k]=[o,len(d)]; out.append(d); o+=len(d)
    M['ix']={k:ix[k] for k in M['ix']}; (also and also(M)); open(P+'film.bin','wb').write(b''.join(out)); json.dump(M,open(P+'film.json','w'),separators=(',',':')); print('reel',len(B),'->',o)
if __name__=='__main__': swap({sys.argv[1]:open(sys.argv[2],'rb').read()})
