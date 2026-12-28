"""headlines as rubber prints: every letter filled with lines that follow its edge"""
import numpy as np, cv2, sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont
SRC='/home/claude/umbra/web/node_modules/@fontsource-variable/mona-sans/files/mona-sans-latin-standard-normal.woff2'
def font(w,wd,size):
    p=f'/tmp/mona_{w}_{wd}.ttf'
    if not os.path.exists(p): f=TTFont(SRC); f=instantiateVariableFont(f,dict(wght=w,wdth=wd)); f.flavor=None; f.save(p)
    return ImageFont.truetype(p,size)
def draw(W,H,items,ss=2):
    im=Image.new('L',(W*ss,H*ss),0); d=ImageDraw.Draw(im)
    for (t,f,x,y,al,track) in items:
        size=f.size; tr=track*size; wd=sum(f.getlength(c) for c in t)+tr*(len(t)-1); wd=f.getlength(t)+tr*(len(t)-1); X=x*ss if al=='l' else x*ss-wd
        for i,c in enumerate(t): # kerning kept by measuring prefixes
            d.text((X+f.getlength(t[:i+1])-f.getlength(c)+tr*i,y*ss),c,font=f,fill=255,anchor='ls')
    return np.asarray(im)
def lines(a,border,gap,line,ss=2):
    # one groove that follows the edge, the rest of the stroke is a solid lug
    b=(a>127).astype(np.uint8); d=cv2.distanceTransform(b,cv2.DIST_L2,5)/ss; d=np.where(b>0,cv2.GaussianBlur(d,(0,0),1.6),0); s=lambda e:np.clip(e*ss*.6+.5,0,1); L=np.maximum(s(border-d),s(d-border-gap))*(b>0); r=lambda v:cv2.resize(v.astype(np.float32),None,fx=1/ss,fy=1/ss,interpolation=cv2.INTER_AREA); return r(L),r(b)
if __name__=='__main__':
    W,H=3072,768; f=font(900,100,344*2); a=draw(W,H,[('Two millimetres',f,6,292,'l',-.022),('touch the road.',f,W-6,292+384,'r',-.022)])
    L,B=lines(a,10.5,8.5,10.5); g=cv2.GaussianBlur(L,(0,0),26); im=np.stack([g/g.max(),B,L],2); im=(np.clip(im,0,1)*255).astype(np.uint8); cv2.imwrite('../tex/words.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite('../out/words.jpg',(L*255).astype(np.uint8)); print(os.path.getsize('../tex/words.webp')>>10,'KB')
