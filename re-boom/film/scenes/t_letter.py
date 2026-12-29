import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
reset();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
import cv2
for ch in 'BOM':
    g=soft(glyph(ch),.016);p,h=midline(g.buffer(-WALL),.108);print(ch,'bounds',[round(v,3) for v in g.bounds],'lamps',len(p),'half',round(h,3));K=300;im=np.zeros((360,420,3),np.uint8)
    for r in rings(g): cv2.polylines(im,[np.int32([(20+x*K,340-y*K) for x,y in r])],True,(80,80,255),1,cv2.LINE_AA)
    for x,y in p: cv2.circle(im,(int(20+x*K),int(340-y*K)),10,(120,220,255),1,cv2.LINE_AA)
    cv2.imwrite(f'/home/claude/work/shots/mid_{ch}.png',im)
