"""python3 encode_all.py <src root> <out> <width> <crf> [takes...]: every take with its own settings"""
import sys,os,glob; sys.path.insert(0,'/home/claude/film'); from encode import reel
C=dict(lamps=dict(gop=4,aw=1280,edge=2,every=4),push=dict(gop=6,aw=1280,edge=2),sheets=dict(gop=6,aw=1280,edge=1,leaf=True,auxcrf=12),orb=dict(gop=6,aw=1280,edge=2),docs=dict(gop=2,back=None,bloom=.5),desk2=dict(gop=2,back=None,bloom=.5),council=dict(gop=6,back=46.,flow=True,bloom=.3),cabinet=dict(gop=6,back=13.,aw=1280,edge=2,mask=True,bloom=.4),board=dict(gop=2,back=None,bloom=.3),dome=dict(gop=6,aw=1280,edge=2,bare=True),peers=dict(gop=2,every=2),foot=dict(gop=2,every=2))
# how fine each take is packed, against the common number: the first screen and the paper that is looked at from close by get the most
Q=dict(lamps=-6,push=-4,sheets=-4,orb=-4,dome=-4,peers=-3,foot=-5,board=-3,council=-2,cabinet=-2,docs=-6,desk2=-6)
if __name__=='__main__':
    src,out,w,crf=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T=sys.argv[5:] or list(C)
    for n in T:
        if glob.glob('%s/%s/[0-9]*.json'%(src,n)):
            if C[n].get('flow') or C[n].get('leaf'): os.system('python3.13 /home/claude/film/flow.py %s %s/%s 2>&1 | grep "own motion\\|rror"'%(n,src,n))
            try: reel(n,'%s/%s'%(src,n),out,w,crf+Q.get(n,0),reuse=os.environ.get('REUSE'),**C[n])
            except Exception as e: print('FAILED',n,repr(e)[:300])
