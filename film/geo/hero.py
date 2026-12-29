import sys; sys.path[:0]=['/home/claude/og/src','/home/claude/og/film/geo']
from kit import *; import letters as L
MODE=sys.argv[1] if len(sys.argv)>1 else 'tall'
X=15.; H=17.4; D=1.5; Y=-46.
if MODE=='tall':
    CAP=11.2; g,w=L.line('OBRA GRIS','sgc',CAP,.06,.03); sx=26./w; g=scale(g,sx,1,origin=(0,0)); g=translate(g,-13.,2.3)
else:
    a,wa=L.line('OBRA','sge',1.,.075); b,wb=L.line('GRIS','sge',1.,.075); T=22.; ha,hb=T/wa,T/wb; k=12.4/(ha+hb+.75); a=scale(a,ha,ha*k,origin=(0,0)); b=scale(b,hb,hb*k,origin=(0,0)); g=unary_union([translate(b,-T/2,1.9),translate(a,-T/2,1.9+hb*k+.75)])
print(MODE,g.bounds)
s=Set()
slab(s,'letters','lw',box(-X,0,X,H).difference(g),(0,0,0),(1,0,0),(0,0,1),D,uv0=(-X,0),side='reveal',bevel=.02)
# side walls: board marked, with fins that take the light
for sg in (-1,1):
    n='L' if sg<0 else 'R'
    if sg<0: slab(s,'wall'+n,'bw',box(0,0,46,H-.0),(-X,Y,0),(0,1,0),(0,0,1),.6,uv0=(0,0))
    else: slab(s,'wall'+n,'bw',box(0,0,46,H-.0),(X,0,0),(0,-1,0),(0,0,1),.6,uv0=(0,0))
    for i in range(9):
        y=-2.6-i*4.9; boxm(s,'fin'+n,'fin',(sg*X-sg*1.15,y-.24,0),(sg*X,y+.24,H-1.3),bevel=.018)
# roof: slab with deep beams, open slots by the walls and one across the back
roof=box(-X+.95,Y,X-.95,0.); slab(s,'roof','ceil',roof,(0,0,H),(1,0,0),(0,-1,0),.7,uv0=(-X,0)) if False else None
r=box(-X+1.15,0,X-1.15,46); slab(s,'roof','ceil',r,(0,0,H-.0),(1,0,0),(0,-1,0),.8,uv0=(-X,0))
for i in range(9):
    y=-2.6-i*4.9; boxm(s,'beam','fin',(-X,y-.24,H-1.3),(X,y+.24,H+.0),bevel=.018)
slab(s,'floor','floor',box(-X,Y-30,X,0),(0,0,0),(1,0,0),(0,1,0),.4,uv0=(-X,-46))
# the ledge of the gallery we stand on: words sit on it
boxm(s,'ledge','ledge',(-X,-28.6,0),(X,-28.17,2.755),faces='yYZ')
# what lies outside
if 0: slab(s,'ground','sand',box(-300,-200,300,400).difference(box(-X,Y-30,X,D)),(0,0,-.02),(1,0,0),(0,1,0),.1,back=False)
s.save('/home/claude/og/film/geo/hero_%s.npz'%MODE)
import pickle; pickle.dump(g,open('/home/claude/og/film/geo/hero_%s.pkl'%MODE,'wb'))
