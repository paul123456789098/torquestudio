"""python3 encode_all.py <src root> <out> <width> <crf> [takes...]: every take with its own settings"""
import sys,os,glob; sys.path.insert(0,'/home/claude/film'); from encode import reel
C=dict(lamps=dict(gop=4),push=dict(gop=6),sheets=dict(gop=6,flow=True),orb=dict(gop=6),docs=dict(gop=2,back=None,bloom=.5),desk2=dict(gop=2,back=None,bloom=.5),council=dict(gop=6,back=46.,flow=True),cabinet=dict(gop=6,back=13.),board=dict(gop=2,back=None,bloom=.3),dome=dict(gop=6,flow=True),peers=dict(gop=2),foot=dict(gop=2))
if __name__=='__main__':
    src,out,w,crf=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T=sys.argv[5:] or list(C)
    for n in T:
        if glob.glob('%s/%s/[0-9]*.json'%(src,n)):
            if C[n].get('flow'): os.system('python3.13 /home/claude/film/flow.py %s %s/%s 2>&1 | grep "own motion\\|rror"'%(n,src,n))
            try: reel(n,'%s/%s'%(src,n),out,w,crf,**C[n])
            except Exception as e: print('FAILED',n,repr(e)[:300])
