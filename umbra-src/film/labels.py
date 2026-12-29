# what is printed on the end of each box
from PIL import Image, ImageDraw, ImageFont
import numpy as np
O='/home/claude/umbra/out/'
def font(px,w,wd): f=ImageFont.truetype(O+'mona.ttf',px); f.set_variation_by_axes([wd,w]); return f
US=[5.5,6.5,7,8,8.5,9.5,10,11,12,12.5]; rng=np.random.default_rng(3)
for i,eu in enumerate(range(38,48)):
    W,H=1040,560; im=Image.new('L',(W,H),232); d=ImageDraw.Draw(im); us=US[i]; g=round(168*((eu/1.5-2)/(43/1.5-2))**2.05)
    d.text((34,-6),str(eu),font=font(372,850,96),fill=18); d.text((566,58),'Strata 01',font=font(88,820,96),fill=18); d.text((568,170),'Bone, midnight, oxide',font=font(38,540,98),fill=40); d.text((566,262),f'{g} g',font=font(88,820,96),fill=18); d.text((568,374),f'UK {us-1:g}   US {us:g}   {us+18:.1f} cm',font=font(36,540,98),fill=40)
    x=46; r=np.random.default_rng(eu)
    while x<500: w=int(r.choice([3,3,5,7,10])); d.rectangle((x,430,x+w,508),fill=20); x+=w+int(r.choice([3,4,6,8]))
    d.text((568,452),f'8 435{eu}0 21{eu} {eu%10}',font=font(34,540,98),fill=40); a=np.asarray(im).astype(np.float32); a+=rng.normal(0,2.2,a.shape); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+f'label{eu}.png')
