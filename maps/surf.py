import numpy as np,OpenEXR,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont
U='/mnt/user-data/uploads/claude-blend/out/re_tx/'; A='/home/claude/work/app/assets/'
def rd(n):
    c=OpenEXR.File(U+n+'.exr').channels(); return np.asarray(c['RGB'].pixels,np.float32)[...,:3]
def s(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def wr(n,a,q): Image.fromarray((s(a)*255+.5).astype(np.uint8)).save(A+n+'.webp',quality=q,method=6); print(n,a.shape,os.path.getsize(A+n+'.webp'),a.mean((0,1)),np.percentile(a,99))
def rs(a,w): return cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA)
a=rd('court_alb'); wr('court_c',rs(a,2640),80)
for n,q in(('grass',70),('sand',72)):
    m=rd(n+'_amb'); u=rd(n+'_sun'); print(n,m.mean((0,1)),u.mean((0,1)),np.percentile(m,99.5),np.percentile(u,99.5)); w=2580 if n=='grass' else 3800; wr(n+'_a',rs(m,w if n=='grass' else 1900),q); wr(n+'_s',rs(u,w),q)
# paint on the maple: key, arc, circle, all in page px (1760x1000, origin -880,-50)
W,H=1760,1000; k=3; im=Image.new('RGBA',(W*k,H*k),(0,0,0,0)); d=ImageDraw.Draw(im); nv=(0,30,80,255); wh=(244,243,238,255); co=(238,92,70,255)
X=lambda x:(x+880)*k; Y=lambda y:(y+50)*k; hx=372; lw=15*k
d.rectangle([X(hx-150),Y(-60),X(hx+150),Y(470)],fill=nv); d.ellipse([X(hx-150),Y(470-150),X(hx+150),Y(470+150)],fill=nv); d.rectangle([X(hx-150),Y(-60),X(hx+150),Y(470)],outline=wh,width=lw); d.arc([X(hx-150),Y(470-150),X(hx+150),Y(470+150)],0,180,fill=wh,width=lw); d.line([X(hx-150),Y(470),X(hx+150),Y(470)],fill=wh,width=lw)
R=560; d.arc([X(hx-R),Y(180-R),X(hx+R),Y(180+R)],0,180,fill=wh,width=lw); d.line([X(hx-R)+lw/2,Y(-60),X(hx-R)+lw/2,Y(180)],fill=wh,width=lw)
r=250; cx,cy=-880+40,960; d.ellipse([X(cx-r),Y(cy-r),X(cx+r),Y(cy+r)],fill=co,outline=wh,width=lw)
im=im.resize((W*2,H*2),Image.LANCZOS); b=np.asarray(im).astype(np.float32); al=b[...,3:]/255; c=b[...,:3]; m=al[...,0]>.002; from scipy.ndimage import distance_transform_edt as E; ix=E(al[...,0]<.6,return_distances=False,return_indices=True); c=c[ix[0],ix[1]]; o=np.concatenate([c,al*255],-1).astype(np.uint8); Image.fromarray(o,'RGBA').save(A+'court_p.webp',quality=90,method=6,exact=True); print('paint',os.path.getsize(A+'court_p.webp'))
