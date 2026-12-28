# python3 reels.py A B1 B2 C D E P   (from the frames that came from the Mac and from the container's own)
import sys; from assets import *
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; V='/home/claude/work/film/cpu/'
def src(names):
    # the first place that has a frame wins
    def p(f):
        for n in names:
            q=f'{n}_{f:04d}.exr'
            if os.path.exists(q) and os.path.getsize(q)>1000: return q
        return names[0]+f'_{f:04d}.exr'
    return p
def even(fr,a,b,s):
    # the loop runs at one speed, so its frames must stand at equal distances
    for q in(s//2,s):
        w=list(range(a,b,q))
        if all(f in fr for f in w): return w
    return fr
def go(n):
    if n=='A':
        full=[f for f in range(-120,0,4) if os.path.exists(U+f'A9_{f:04d}.exr') and os.path.getsize(U+f'A9_{f:04d}.exr')>1000]; s=src([U+'A9'] if len(full)==30 else [U+'A']); fr=even(have(s,range(-120,0)),-120,0,4); r=trim(reel('A',s,fr,lookB,.5,206,'b',2560,1400,dw=640,dh=350,crf=20,poster=OUT+'still.webp'),0,0)
    if n=='B1': nine=os.path.exists(U+'B9_0080.exr') and os.path.exists(U+'B9_0040.exr'); s=src([U+'B9'] if nine else [U+'B']); fr=have(s,range(0,81)); r=trim(reel('B1',s,fr,lookB,.5,206,'b',crf=20,dw=1024,dh=560),0,80)
    if n=='P': s=src([U+'P']); fr=have(s,range(0,81)); r=trim(reel('P',s,fr,lookB,.5,206,'b',crf=21,dw=1024,dh=560),0,80)
    if n=='B2': s=src([U+'B']); fr=have(s,range(216,523)); r=trim(reel('B2',s,fr,lookB,.5,206,'b',crf=20,dw=1024,dh=560),216,522)
    if n=='D': s=src([U+'D',V+'D']); fr=have(s,range(0,137)); r=reel('D',s,fr,lookD,.1,181,'d',crf=21,n0=.4)
    if n=='E': s=src([U+'E',V+'E']); fr=have(s,range(0,73)); r=reel('E',s,fr,lookE,.3,183,'e',crf=20)
    if n=='C':
        s=src([U+'C']); fr=have(s,range(36)); _,m=F.load(U+'B_0522.exr')
        r=pack.make(s,fr,OUT+'C.mp4',2048,1120,.5,206,lookC,crf=20,gop=3,mm=m); c=json.load(open(CAMS+'cam_b.json')); r.update(f0=0,cam=[c['cam'][522-c['f0']]]*1)
    meta['reels'][n]=r; save(); print(n,len(fr),'of the reel',fr[:3],'...',fr[-2:])
for n in sys.argv[1:]: go(n)
