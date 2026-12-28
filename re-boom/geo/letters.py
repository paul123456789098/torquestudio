import sys;sys.path.insert(0,'.')
from lib import *
from fontTools.ttLib import TTFont
f=TTFont('../assets/fonts/Lato-900.ttf');CAP=1451.
H=.21          # half depth
METAL,ENAMEL=0,1
def profile(h=H):
    rb=.013
    return [line(METAL,0,-h+rb,0,h-rb,1),
            arc(METAL,rb,h-rb,rb,180,90,6),
            line(METAL,rb,h,.025,h,1),
            arc(METAL,.025,h-.0045,.0045,90,0,4),
            line(METAL,.0295,h-.0045,.030,h-.019,1),
            arc(ENAMEL,.030+.0225,h-.019-.0135,.0265,148,93,10),
            ]
out={}
for ch in 'BOM':
    loops,w=glyph(f,ch);sh=loops_to_shape([[ (x/CAP,y/CAP) for x,y in l] for l in loops])
    x0,y0,x1,y1=sh.bounds;sh=soften(sh.buffer(.011,join_style='mitre'),convex=.056,concave=.022)
    m=Mesh();pr=profile()
    s_end,z_end=pr[-1][1][-1][:2]
    # back edge
    rb=.013;bk=[arc(METAL,rb,-H+rb,rb,270,180,6)]
    emboss(m,sh,bk+pr,ENAMEL,(s_end,z_end),back=(METAL,rb,-H),ang=2.2,maxlen=.05)
    m.save(f'../assets/mesh/{ch}.npz',adv=w/CAP,bounds=np.array(sh.bounds))
