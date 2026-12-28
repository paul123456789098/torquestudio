import sys; sys.path.insert(0,'/home/claude/og/src')
from letters import *
from PIL import Image, ImageDraw
W,H=1800,900; im=Image.new('L',(W,H),230); d=ImageDraw.Draw(im)
def draw(g,x,y,S,sy=1.0):
    for p in polys(g):
        d.polygon([(x+a*S,y-b*S*sy) for a,b in p.exterior.coords],fill=20)
        for r in p.interiors: d.polygon([(x+a*S,y-b*S*sy) for a,b in r.coords],fill=230)
g,w=line('OBRA GRIS',cap=1); print('width/cap',w); draw(g,40,230,1700/w); draw(g,40,560,1700/w,1.5)
for i,t in enumerate(['Obra gris is Spanish for the moment','a building stands and nobody has finished it.','You live in the part we don’t pour.  4 210 m²']):
    g,w=line(t,cap=1,bridge=.09); print(t,w); draw(g,40,660+i*80,46)
im.save('/home/claude/og/out/letters.png')
