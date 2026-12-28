from assets import *
D='/home/claude/work/film/dev/'; k=dict(preset='veryfast')
import sys
def go(n):
    s=lambda f:f'{D}{n[0]}_{f:04d}.exr'
    if n=='E': r=reel('E',s,have(s,range(73)),lookE,.3,183,'e',**k)
    if n=='D': r=reel('D',s,have(s,range(137)),lookD,.1,181,'d',n0=.4,**k)
    if n=='C': fr=have(s,range(36)); r=pack.make(s,fr,OUT+'C.mp4',2048,1120,.5,206,lookC,gop=3,**k); c=json.load(open(CAMS+'cam_b.json')); r.update(f0=0,cam=[c['cam'][522-c['f0']]])
    meta['reels'][n]=r; save()
for n in sys.argv[1:]: go(n)
