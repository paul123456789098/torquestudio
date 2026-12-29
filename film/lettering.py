# the big lettering: condensed capitals, every line drawn out to the same width, the way the name stands on the first screen
from PIL import Image,ImageDraw,ImageFont
import numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); F=ImageFont.truetype(os.path.join(H,'hc.ttf'),1000); CAP=.718; TR=-.026
def word(t,tr=TR):
    """a line as a mask, cropped to its ink left and right, from the cap line to the base line with a little room for round letters. returns mask, and where cap line and base line lie in it"""
    x=0.; pos=[]
    for i,c in enumerate(t): pos.append(x); x+=(F.getlength(t[i:i+2])-F.getlength(t[i+1:i+2]) if i<len(t)-1 else F.getlength(c))+tr*1000
    L=Image.new('L',(int(x)+400,1100),0); d=ImageDraw.Draw(L)
    for p,c in zip(pos,t): d.text((200+p,900),c,font=F,fill=255,anchor='ls')
    a=np.asarray(L); q=np.nonzero(a.max(0))[0]; r=30; return L.crop((q[0],900-718-r,q[-1]+1,900+r)),r
def natural(t): m,_=word(t); return m.width/718.
def block(lines,W,gap,heights=None,px=1.):
    """justified block. W, gap and heights in the units of the picture, px: pixels to a unit. returns mask and its height"""
    ms=[word(t) for t in lines]; hs=heights or [W*718./m.width for m,_ in ms]; T=sum(hs)+gap*(len(hs)-1); o=Image.new('L',(round(W*px),round(T*px)+8),0); y=4.
    for (m,r),h in zip(ms,hs): k=h*px/718.; g=m.resize((o.width,max(1,round(m.height*k))),Image.LANCZOS); t=Image.new('L',o.size,0); t.paste(g,(0,round(y-r*k))); o=Image.fromarray(np.maximum(np.asarray(o),np.asarray(t))); y+=(h+gap)*px
    return o,T
if __name__=='__main__':
    for t in ('OBSKURA','PLEASE REMOVE','YOUR EYEWEAR','ONE ITEM','PER TRAY','NULLA','KASTEL','VITRINE','GRAVA','PARAPET','SUBJECT','€340','LOOK','INTO THE','CAMERA','DO NOT LEAVE YOURSELF','UNATTENDED','DO NOT LEAVE','YOURSELF','KEEP MOVING','640 PAIRS LEFT','THEN','NEVER','AGAIN','THEN NEVER AGAIN','WAIT BEHIND THE LINE','WAIT BEHIND','THE LINE','COLLECT','YOUR','BELONGINGS','7075 ALUMINIUM','31 GRAMS','WANT THIS LEVEL','OF DESIGN','EVERY MONTH?','DID YOU PACK','THIS BAG YOURSELF?'): print(f'{t:24s}{natural(t):.2f}')
