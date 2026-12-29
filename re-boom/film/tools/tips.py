# the glowing end of the fuse is drawn live, so it must not be in the twelve photographs of its light (two of them are mixed at a time and the end would be seen twice)
import numpy as np,cv2,json,sys,os
from PIL import Image
os.chdir('/home/claude/work/film');K=40.;LM=np.log2(1+64*K);dec=lambda c:(np.exp2(c*LM)-1)/K
def go(pre,show=None):
    j=json.load(open(f'web/dist/{pre}hero.json'));n=j['nf'];P=np.array(j['path']['p'],float);at=np.array(j['at'],float);f=np.array(j['to'],float)-at;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f);t=np.tan(np.radians(j['fov'])/2);O=[]
    for k in range(n):
        im=np.asarray(Image.open(f'fin/tips_orig/{pre}hero_f{k}.avif').convert('RGB')).copy();H,W=im.shape[:2];x=dec(im.astype(np.float32)/255);lum=x.max(2);p=P[min(len(P)-1,round(k/(n-1)*(len(P)-1)))];M=np.zeros((H,W),np.uint8)
        for q in(p,p*np.array([1,1,-1.])):
            d=q-at;z=d@f;cx=(d@r/(z*t*W/H)*.5+.5)*W;cy=(.5-d@u/(z*t)*.5)*H;R=.17/(z*t)*H*.5;yy,xx=np.mgrid[:H,:W];D=np.hypot(xx-cx,(yy-cy)/(1. if q[2]>=p[2] else 1.7));loc=D<R;
            if loc.sum()<4: continue
            th=max(.40,np.percentile(lum[loc],45)*2.);m=(loc&(lum>th)).astype(np.uint8);M|=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
        o=cv2.inpaint(im,M,7,cv2.INPAINT_TELEA);b=cv2.GaussianBlur(o,(0,0),2.);w=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.5)[...,None];o=(o*(1-w)+b*w).clip(0,255).astype(np.uint8);Image.fromarray(o).save(f'web/dist/{pre}hero_f{k}.avif',quality=80,subsampling='4:2:0',speed=4);O.append(((np.clip(1-np.exp(-dec(o.astype(np.float32)/255)*2.),0,1)**(1/2.2))*255).astype(np.uint8)[...,::-1]);print(pre,k,int(M.sum()),end=' ')
    return O
A=go('');B=go('p_');cv2.imwrite('/home/claude/work/shots/fs.png',np.vstack([np.hstack([cv2.resize(A[i],(680,372)) for i in(0,4,6,9)]),np.hstack([cv2.resize(B[i],(340,722)) for i in(0,3,5,7,8,9,10,11)])]))
