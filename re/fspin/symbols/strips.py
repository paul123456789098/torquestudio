import cairosvg,io,numpy as np
from PIL import Image
P=1024                       # px per tile pitch
def tile(k,h=int(P*.94)):
    b=cairosvg.svg2png(url=f'/home/claude/work/sym/{k}.svg',output_height=h,output_width=int(h*500/600)); return Image.open(io.BytesIO(b)).convert('RGBA')
# reel strips, index 0 sits on the payline, then upwards
REELS=[['seven','bell','coin','bar','cherry','star'],['seven','gem','cherry','coin','bolt','bar'],['seven','star','bar','bell','fs','cherry']]
W=int(.405/.37699*P)
for i,r in enumerate(REELS):
    im=Image.new('RGBA',(W,P*6),(0,0,0,0))
    for j,k in enumerate(r):
        t=tile(k); y=(5-j)*P+(P-t.height)//2      # up on the tyre = up in the image
        im.alpha_composite(t,((W-t.width)//2,y))
    im.save(f'strip_{i}.png'); print(im.size)
