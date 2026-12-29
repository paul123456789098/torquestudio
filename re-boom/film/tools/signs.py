# the city wears the brand: two foreign signs on one tower are repainted
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
FONT='/home/claude/work/film/tex/lato900.ttf'
def glyph(w,h,kind,s=8):
    im=Image.new('L',(w*s,h*s),0);d=ImageDraw.Draw(im)
    if kind=='word':
        f=ImageFont.truetype(FONT,int(h*s*1.18));b=d.textbbox((0,0),'BOOM',font=f);im2=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(im2).text((-b[0],-b[1]),'BOOM',font=f,fill=255);im=im2.resize((w*s,h*s),Image.LANCZOS)
    else:
        W,H=w*s,h*s;r=W*.40;cx,cy=W*.46,H-r-2*s;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255);a=np.radians(-52);nx,ny=cx+np.cos(a)*r,cy+np.sin(a)*r;q=r*.30;t=(np.cos(a),np.sin(a));p=(-t[1],t[0]);d.polygon([(nx-p[0]*q-t[0]*q*.4,ny-p[1]*q-t[1]*q*.4),(nx+p[0]*q-t[0]*q*.4,ny+p[1]*q-t[1]*q*.4),(nx+p[0]*q+t[0]*q*.8,ny+p[1]*q+t[1]*q*.8),(nx-p[0]*q+t[0]*q*.8,ny-p[1]*q+t[1]*q*.8)],fill=255)
        pts=[(nx+t[0]*q*.8+v*r*.55,ny+t[1]*q*.8-np.sin(v*2.2)*r*.42) for v in np.linspace(0,1,12)];d.line(pts,fill=255,width=int(r*.17),joint='curve');sx,sy=pts[-1]
        for k in range(8): b=k*np.pi/4;d.line((sx+np.cos(b)*r*.16,sy+np.sin(b)*r*.16,sx+np.cos(b)*r*.42,sy+np.sin(b)*r*.42),fill=255,width=int(r*.13))
    return np.asarray(im,np.float32)/255
SKY=(((1682,934,1738,968),'word',(1685,940,1736,961)),((1686,1020,1746,1068),'bomb',(1690,1016,1732,1062)))
def patch(x,items=SKY,k=None):
    x=x.copy();H,W=x.shape[:2];k=k or W/2720.
    for box,kind,g in items:
        X0,Y0,X1,Y1=[int(round(v*k)) for v in box];pad=26;a=x[Y0-pad:Y1+pad,X0-pad:X1+pad];l=np.log(np.maximum(a,1e-4));m=np.zeros(a.shape[:2],np.float32);m[pad:-pad,pad:-pad]=1;w=1-m
        # the red of the board without its letters: what lies around, spread inwards
        lum=a@np.array([.3,.5,.2],np.float32);inn=(lum<np.percentile(lum[pad:-pad,pad:-pad],38))&(m>0);w=np.maximum(w*0,inn.astype(np.float32));fill=cv2.GaussianBlur(l*w[...,None],(0,0),7)/np.maximum(cv2.GaussianBlur(w,(0,0),7),1e-4)[...,None];ms=cv2.GaussianBlur(m,(0,0),1.6)[...,None];top=np.percentile(a[pad:-pad,pad:-pad].reshape(-1,3),97,axis=0);a[:]=np.exp(l*(1-ms)+fill*ms)
        gx0,gy0,gx1,gy1=[int(round(v*k)) for v in g];q=glyph(gx1-gx0,gy1-gy0,kind);q=cv2.resize(q,(gx1-gx0,gy1-gy0),interpolation=cv2.INTER_AREA);A=np.zeros((H,W),np.float32) if False else np.zeros((Y1-Y0+80,X1-X0+80),np.float32);oy,ox=gy0-Y0+40,gx0-X0+40;A[oy:oy+q.shape[0],ox:ox+q.shape[1]]=q;A=cv2.GaussianBlur(A,(0,0),.75);glow=cv2.GaussianBlur(A,(0,0),3.)
        r=x[Y0-40:Y1+40,X0-40:X1+40];r[:]=r*(1-A[...,None])+top*A[...,None]+top*np.array([.35,.05,.10],np.float32)*glow[...,None]*.35
    return x
if __name__=='__main__':
    from dn import parts
    from grade import film
    x=parts('fin/sky.exr')['Combined_env'][...,:3].astype(np.float32);y=patch(x);o=[]
    for q in(x,y): c=film(np.ascontiguousarray(q[860:1200,1560:1860]),1.6,grain=0)[...,::-1];o.append(cv2.resize((c*255).clip(0,255).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
    cv2.imwrite('/home/claude/work/shots/sg.png',np.hstack(o))
