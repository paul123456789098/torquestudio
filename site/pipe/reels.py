# python3 reels.py A B1 B2 C D E   (from the frames that came from the Mac)
import sys; from assets import *
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'
def go(n):
    p=lambda k:(lambda f:f'{U}{k}_{f:04d}.exr')
    if n=='A': fr=have(p('A'),range(-120,0,1)); r=trim(reel('A',p('A'),fr,lookB,.5,206,'b',2560,1400,dw=640,dh=350,crf=21,poster=OUT+'still.webp'),0,0)
    if n=='B1': fr=have(p('B'),range(0,81)); r=trim(reel('B1',p('B'),fr,lookB,.5,206,'b',crf=21),0,80)
    if n=='B2': fr=have(p('B'),range(216,523)); r=trim(reel('B2',p('B'),fr,lookB,.5,206,'b',crf=21,dw=1024,dh=560),216,522)
    if n=='D': fr=have(p('D'),range(0,137)); r=reel('D',p('D'),fr,lookD,.1,181,'d',crf=22,n0=.4)
    if n=='E': fr=have(p('E'),range(0,73)); r=reel('E',p('E'),fr,lookE,.3,183,'e',crf=21)
    if n=='C':
        fr=have(p('C'),range(36)); _,m=F.load(U+'B_0522.exr')
        r=pack.make(p('C'),fr,OUT+'C.mp4',2048,1120,.5,206,lookC,crf=21,gop=3,mm=m); c=json.load(open(CAMS+'cam_b.json')); r.update(f0=0,cam=[c['cam'][522-c['f0']]]*1)
    meta['reels'][n]=r; save(); print(n,len(fr),'of the reel',fr[:3],'...',fr[-2:])
for n in sys.argv[1:]: go(n)
