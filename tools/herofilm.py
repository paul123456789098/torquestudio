# hero film with its matte: colour on top, matte below. background white is taken out of the edges
import cv2, numpy as np, glob, os, sys
W,H=1920,1080; F=sorted(glob.glob('/home/claude/work/src/hero_fr/*.jpg')); os.makedirs('/home/claude/work/hero_o',exist_ok=True)
def bgmodel(im, m):
    """smooth white behind him: heavy blur of the pixels surely outside"""
    s=cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA).astype('f4'); w=(cv2.resize(m,(240,135),interpolation=cv2.INTER_AREA)<4).astype('f4'); w=cv2.erode(w,np.ones((5,5)))
    a=cv2.GaussianBlur(s*w[...,None],(0,0),14); b=cv2.GaussianBlur(w,(0,0),14); return cv2.resize(a/np.maximum(b,1e-3)[...,None],(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
def work(i):
    f=F[i]; im=cv2.imread(f); m=cv2.imread('/home/claude/work/hero_m/'+os.path.basename(f)[:-4]+'.png',0); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC)
    bg=bgmodel(im,m); x=im.astype('f4'); d=(bg-x).max(2)/255.; key=np.clip((d-.035)/.13,0,1); near=cv2.dilate((m>30).astype('uint8'),np.ones((61,61)))   # colour difference counts only close to the person
    lab=(key>.5).astype('uint8'); lab=cv2.morphologyEx(lab,cv2.MORPH_OPEN,np.ones((5,5),'uint8')); n,cc,st,_=cv2.connectedComponentsWithStats(lab); big=np.isin(cc,[k for k in range(1,n) if st[k,4]>1500]).astype('uint8'); big=cv2.dilate(big,np.ones((9,9)))
    key=key*np.maximum(near*0,big)
    # inside of the person comes from the network, the border from the difference to white
    inner=cv2.erode((m>200).astype('uint8'),np.ones((13,13))).astype('f4'); inner=cv2.GaussianBlur(inner,(0,0),2.2); a=np.maximum(key,inner); a=np.maximum(a,np.where(big>0,np.minimum(m/255.,key*1.6),0)); a=np.clip(a,0,1)
    # fill small holes (bright skin, zip) well inside
    s=(a>.5).astype('uint8'); inv=1-s; n,cc,st,_=cv2.connectedComponentsWithStats(inv); hole=np.isin(cc,[k for k in range(1,n) if st[k,4]<900 and d[cc==k].mean()>.022]).astype('f4'); a=np.maximum(a,cv2.GaussianBlur(hole,(0,0),1.))
    # true coverage on the border: how far the pixel stands between the white behind and the colour just inside
    core=cv2.erode((a>.97).astype('uint8'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype('f4')
    def nb(sig):
        gw=cv2.GaussianBlur(core,(0,0),sig); return cv2.GaussianBlur(x*core[...,None],(0,0),sig)/np.maximum(gw,1e-4)[...,None], gw
    F1,w1=nb(3.2); F2,w2=nb(9.); wl=np.clip(w1*30,0,1)[...,None]; Fl=F1*wl+F2*(1-wl); have=np.clip(w2*200,0,1)
    dv=bg-Fl; den=(dv**2).sum(2); t=((bg-x)*dv).sum(2)/np.maximum(den,1.); ok=np.clip((np.sqrt(den)/255.-.14)/.12,0,1)*have; a2=np.clip((t-.06)/.88,0,1); band=np.clip(1-cv2.GaussianBlur(core,(0,0),.8),0,1); an=np.minimum(a,a*(1-ok)+a2*ok); a=a*(1-band)+an*band
    fg=np.where(a[...,None]>.02,(x-(1-a[...,None])*bg)/np.maximum(a[...,None],.10),x); fg=np.clip(fg,0,255); e=(band*ok*np.clip((1-a)*1.6,0,1))[...,None]; fg=fg*(1-e)+Fl*e; mix=np.clip(a,0,1)[...,None]
    # outside: carry on the edge colour so that chroma blocks do not pull white in
    q=cv2.resize((fg*mix),(480,270),interpolation=cv2.INTER_AREA); w=cv2.resize(mix[...,0],(480,270),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(q,(0,0),7); gw=cv2.GaussianBlur(w,(0,0),7); ext=cv2.resize(g/np.maximum(gw,1e-3)[...,None],(W,H)); ew=np.clip(cv2.resize(gw,(W,H))*60,0,1)[...,None]; ext=ext*ew+x*(1-ew)*0+230*(1-ew)
    out=fg*mix+ext*(1-mix); al=(a*255).astype('uint8'); return out.clip(0,255).astype('uint8'), al
if __name__=='__main__':
    ids=range(len(F)) if len(sys.argv)<2 else [int(x) for x in sys.argv[1].split(',')]
    for i in ids:
        o,a=work(i); cv2.imwrite(f'/home/claude/work/hero_o/c{i:03d}.png',o,[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(f'/home/claude/work/hero_o/a{i:03d}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,1])
