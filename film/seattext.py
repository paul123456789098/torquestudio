import numpy as np
from PIL import Image, ImageDraw, ImageFont
def grid(text,cols=144,rows=62,size=44,font='bc700.ttf',asp=1.0,dx=0,dy=0,here=None):
    # text drawn into a grid of seats: rows go up, one cell is a seat
    import os; f=os.path.join(here or os.path.dirname(os.path.abspath(__file__)),font); S=8; F=ImageFont.truetype(f,size*S); im=Image.new('L',(cols*S,rows*S),0); d=ImageDraw.Draw(im)
    b=d.textbbox((0,0),text,font=F); w,h=b[2]-b[0],b[3]-b[1]; t=Image.new('L',(w,h),0); ImageDraw.Draw(t).text((-b[0],-b[1]),text,font=F,fill=255); t=t.resize((int(w*asp),h),Image.LANCZOS)
    im.paste(t,(int((cols*S-t.size[0])/2+dx*S),int((rows*S-h)/2+dy*S))); a=np.asarray(im.resize((cols,rows),Image.BOX),'f')/255; return a[::-1]   # row 0 at the bottom
if __name__=='__main__':
    for t in('8ms','99.9%'):
        a=grid(t); print(a.shape); print('\n'.join(''.join('#' if v>.5 else '.' for v in r[::2]) for r in a[::-2]))
