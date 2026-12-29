# his film: cut-out of every moment. the hands that come and go are the best picture of them, moved as arms move: the film itself has only smeared fingers there
import cv2,numpy as np,sys,os; sys.path.insert(0,'/home/claude/work/hero2'); from seq import S
W,H=1920,1080; Y=np.arange(1080,dtype='f4'); X=np.arange(1920,dtype='f4')[None]; D='/home/claude/work/hero2/'; el=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); sm=lambda a,b,x: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bgmodel(im,m):
    s=cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA).astype('f4'); w=(cv2.resize(m,(240,135),interpolation=cv2.INTER_AREA)<4).astype('f4'); w=cv2.erode(w,np.ones((5,5)))
    a=cv2.GaussianBlur(s*w[...,None],(0,0),14); b=cv2.GaussianBlur(w,(0,0),14); return cv2.resize(a/np.maximum(b,1e-3)[...,None],(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
def cut(im,m):
    """picture and rough mask -> colour of the person alone, coverage"""
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC); bg=bgmodel(im,m); x=im.astype('f4'); d=(bg-x).max(2)/255.; key=np.clip((d-.035)/.13,0,1)
    lab=cv2.morphologyEx((key>.5).astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5),'uint8')); n,cc,st,_=cv2.connectedComponentsWithStats(lab); big=np.isin(cc,[k for k in range(1,n) if st[k,4]>1500]).astype('uint8'); big=cv2.dilate(big,np.ones((9,9))); key=key*big
    inner=cv2.erode((m>200).astype('uint8'),np.ones((13,13))).astype('f4'); inner=cv2.GaussianBlur(inner,(0,0),2.2); a=np.maximum(key,inner); a=np.maximum(a,np.where(big>0,np.minimum(m/255.,key*1.6),0)); a=np.clip(a,0,1)
    # what is white inside the outline: between fingers it is the wall behind him, on the sleeve it is the zip
    lum=x.mean(2); sat=cv2.GaussianBlur(cv2.medianBlur((x.max(2)-x.min(2)).clip(0,255).astype('uint8'),3).astype('f4'),(0,0),.8); limb=np.clip((np.abs(X-960)-170)/10,0,1)*np.clip((Y[:,None]-322)/6,0,1)*np.clip((770-Y[:,None])/10,0,1); a=np.maximum(a,np.clip((sat-5.5)/4.5,0,1)*np.clip((m.astype('f4')-90)/80,0,1)*limb); person=cv2.morphologyEx((a>.5).astype('uint8'),cv2.MORPH_CLOSE,el(25)); w=((d<.045)&(person>0)).astype('uint8'); n,cc,st,ce=cv2.connectedComponentsWithStats(w,connectivity=8); out=cv2.connectedComponents((a<.5).astype('uint8'))[1]; o0=out[2,2]
    fillm=np.zeros((H,W),'f4'); holem=np.zeros((H,W),'f4')
    for k in range(1,n):
        x0,y0,ww,hh,ar=st[k]; 
        if ar<14: continue
        X0,Y0,X1,Y1=max(0,x0-9),max(0,y0-9),min(W,x0+ww+9),min(H,y0+hh+9); c=(cc[Y0:Y1,X0:X1]==k).astype('uint8')
        if (out[Y0:Y1,X0:X1][c>0]==o0).mean()>.3 and ar>6000: continue
        r=(cv2.dilate(c,el(15))>0)&(cv2.dilate(c,el(5))==0); L=lum[Y0:Y1,X0:X1][r]
        if L.size<10: continue
        dark=(L<95).mean(); cx,cy=ce[k]; zipp=abs(cx-960)>345 and cy>745
        if zipp and dark>.2 or dark>.9: fillm[Y0:Y1,X0:X1]=np.maximum(fillm[Y0:Y1,X0:X1],cv2.dilate(c,el(7)))
        elif not zipp:
            # the wall is neutral, light skin never is
            ear=146<abs(cx-960)<246 and 325<cy<560; tl=(11,.031) if ear else (4.5,.009)
            if ar>=14 and np.median(sat[Y0:Y1,X0:X1][c>0])<=tl[0] and np.percentile(d[Y0:Y1,X0:X1][c>0],20)<tl[1] and not (abs(cx-960)<75 and cy>680): holem[Y0:Y1,X0:X1]=np.maximum(holem[Y0:Y1,X0:X1],cv2.dilate(c,el(3)))
    s=(a>.5).astype('uint8'); n,cc,st,ce=cv2.connectedComponentsWithStats(1-s)   # closed gaps in what is dark all around: sleeve, zip
    for k in range(1,n):
        x0,y0,ww,hh,ar=st[k]
        if ar>7000 or x0==0 or y0==0: continue
        X0,Y0,X1,Y1=max(0,x0-9),max(0,y0-9),min(W,x0+ww+9),min(H,y0+hh+9); c=(cc[Y0:Y1,X0:X1]==k).astype('uint8'); r=(cv2.dilate(c,el(17))>0)&(cv2.dilate(c,el(5))==0); L=lum[Y0:Y1,X0:X1][r]
        if L.size and (np.median(L)<100 and abs(ce[k][0]-960)>345 and ce[k][1]>745 or (ar<900 and d[Y0:Y1,X0:X1][c>0].min()>.05)): fillm[Y0:Y1,X0:X1]=np.maximum(fillm[Y0:Y1,X0:X1],cv2.dilate(c,el(7)))
    sp=((a>.5)|(holem>0)).astype('uint8'); n,cc,st,ce2=cv2.connectedComponentsWithStats(1-sp,connectivity=4)
    for k in range(1,n):
        if st[k,4]<1200 and st[k,0]>0 and st[k,1]>0:
            q=cc==k
            ear=146<abs(ce2[k][0]-960)<246 and 325<ce2[k][1]<560; tl=(11,.031) if ear else (4.5,.009)
            if np.median(sat[q])<=tl[0] and np.percentile(d[q],20)<tl[1]: holem[q]=1.; continue
            if cv2.dilate(holem*q,el(1)).any(): continue
            a[cv2.dilate(q.astype('uint8'),el(7))>0]=1.
    a=np.where(holem>0,np.minimum(a,np.clip((d-.03)/.10,0,1)),a); a=np.maximum(a,np.clip(cv2.GaussianBlur(fillm,(0,0),1.)*1.6,0,1))
    zone=((np.abs(X-960)>345)&(Y[:,None]>745)).astype('uint8'); dk=((lum<92)&(a>.6)).astype('uint8')*zone
    if dk.sum()>20000:
        dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,el(5)); q=cv2.copyMakeBorder(dk,80,80,80,80,cv2.BORDER_REPLICATE); q=cv2.erode(cv2.dilate(q,el(57)),el(61))[80:-80,80:-80]*zone; q=q*(a>.0).astype('uint8') if False else q; sl=np.clip(cv2.GaussianBlur(q.astype('f4'),(0,0),1.5)*1.3,0,1); a=np.maximum(a,sl); fillm=np.maximum(fillm,q.astype('f4'))
    keep=cv2.GaussianBlur(fillm,(0,0),2.)
    core=cv2.erode((a>.97).astype('uint8'),el(9)).astype('f4')
    def nb(sig):
        gw=cv2.GaussianBlur(core,(0,0),sig); return cv2.GaussianBlur(x*core[...,None],(0,0),sig)/np.maximum(gw,1e-4)[...,None],gw
    F1,w1=nb(3.2); F2,w2=nb(9.); wl=np.clip(w1*30,0,1)[...,None]; Fl=F1*wl+F2*(1-wl); have=np.clip(w2*200,0,1)
    dv=bg-Fl; den=(dv**2).sum(2); t=((bg-x)*dv).sum(2)/np.maximum(den,1.); ok=np.clip((np.sqrt(den)/255.-.14)/.12,0,1)*have*np.clip(1-keep*1.5,0,1); a2=np.clip((t-.06)/.88,0,1); band=np.clip(1-cv2.GaussianBlur(core,(0,0),.8),0,1); an=np.minimum(a,a*(1-ok)+a2*ok); a=a*(1-band)+an*band
    fg=np.where(a[...,None]>.02,(x-(1-a[...,None])*bg)/np.maximum(a[...,None],.10),x); fg=np.clip(fg,0,255); e=(band*ok*np.clip((1-a)*1.6,0,1))[...,None]; fg=fg*(1-e)+Fl*e
    # a finger in full light is light skin, not paper
    l=fg.mean(2); hand=np.clip((np.abs(X-960)-175)/20,0,1)*np.clip((Y[:,None]-325)/10,0,1)*(1-np.clip(cv2.GaussianBlur(zone.astype('f4')*cv2.dilate(dk,el(41)).astype('f4'),(0,0),6)*1.5,0,1)); q=(sm(212,246,l)*hand)[...,None]; fg=fg*(1-q)+fg*np.array([.835,.865,.955],'f4')*q
    return fg.astype('f4'),np.clip(a,0,1).astype('f4')
def finish(fg,a):
    mix=a[...,None]; q=cv2.resize(fg*mix,(480,270),interpolation=cv2.INTER_AREA); w=cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(q,(0,0),7); gw=cv2.GaussianBlur(w,(0,0),7); ext=cv2.resize(g/np.maximum(gw,1e-3)[...,None],(W,H)); ew=np.clip(cv2.resize(gw,(W,H))*60,0,1)[...,None]; ext=ext*ew+230*(1-ew); return (fg*mix+ext*(1-mix)).clip(0,255).astype('uint8'),(a*255+.5).astype('uint8')
def seq(k): return cut(cv2.imread(D+f'col/{k:03d}.png'),cv2.imread(D+f'msk/{k:03d}.png',0))
def frame(i): return cut(cv2.imread(D+f'src/f{i+1:03d}.png'),cv2.imread(f'/home/claude/work/hero_m/f{i:03d}.png',0))
# --- the two layers ---
ip=lambda P: np.interp(Y,[p[0] for p in P],[p[1] for p in P])[:,None].astype('f4')
side=lambda P,s: np.clip((ip(P)-X)*s/2.2+.5,0,1)          # 1 on the left (s=1) or on the right (s=-1) of a line
def poly(P,f=1.3): m=np.zeros((H*2,W*2),'uint8'); cv2.fillPoly(m,[np.round(np.array(P)*2).astype(int)],255,cv2.LINE_AA); return cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255,(0,0),f)
def align(src,dst,box):
    x0,y0,x1,y1=box; g=lambda c: cv2.GaussianBlur(c.mean(2),(0,0),1.2)[y0:y1,x0:x1]; M=np.eye(2,3,dtype='f4'); cc,M=cv2.findTransformECC(g(dst[0]),g(src[0]),M,cv2.MOTION_TRANSLATION,(3,200,1e-6),None,5); return M[0,2],M[1,2],cc
def move(L,dx,dy,edge=cv2.BORDER_REPLICATE): M=np.float32([[1,0,dx],[0,1,dy]]); return cv2.warpAffine(L[0],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=edge),np.clip(cv2.warpAffine(L[1],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=edge),0,1)
LA=[(330,770),(425,772),(440,764),(452,752),(500,744),(540,736),(600,724),(650,719),(690,701),(730,674),(757,657),(768,664),(790,692),(805,694),(830,682),(880,661),(950,635),(1010,601),(1080,580)]
RA=[(320,1170),(345,1167),(395,1165),(430,1169),(445,1175),(500,1194),(550,1204),(600,1211),(650,1224),(690,1249),(730,1272),(752,1280),(764,1268),(785,1237),(800,1235),(830,1249),(860,1262),(900,1284),(950,1305),(1010,1339),(1080,1362)]
def hands79(k,b):
    fg,a=k; m=np.maximum(side(LA,1),side(RA,-1))*np.clip((Y[:,None]-322)/6,0,1); return fg,a*m
LB=[(552,757),(580,769),(600,774),(625,778),(645,787),(700,787),(716,783),(735,770),(748,734),(770,718),(850,706),(900,682),(925,664),(950,652),(1080,652)]; RB=[(552,1181),(580,1165),(600,1157),(625,1151),(645,1145),(690,1150),(705,1168),(720,1193),(750,1204),(800,1223),(850,1239),(900,1272),(930,1283),(950,1277),(1080,1279)]
LO=[(600,0),(800,0),(816,498),(900,505),(930,489),(960,473),(1000,461),(1010,440),(1018,0),(1080,0)]; RO=[(600,1920),(800,1920),(816,1433),(850,1431),(900,1427),(930,1446),(960,1456),(1000,1452),(1010,1472),(1018,1920),(1080,1920)]
GL=[[(756,626),(785,655),(830,667),(880,671),(942,673),(950,690),(945,705),(925,720),(880,725),(835,723),(800,713),(768,694)],[(996,679),(1060,673),(1110,665),(1150,651),(1176,636),(1182,660),(1162,682),(1122,704),(1080,716),(1030,721),(1010,715),(996,700)]]; BR=[(940,674),(1002,674),(1002,703),(940,703)]
TM=[[(722,585),(722,440),(742,420),(770,398),(800,392),(800,430),(784,452),(756,456),(752,585)],[(1174,585),(1176,470),(1160,446),(1130,430),(1116,394),(1146,392),(1184,428),(1200,470),(1200,585)]]
def hands36(k,b):
    fg,a=k; h=np.maximum(side(LB,1)*side(LO,-1),side(RB,-1)*side(RO,1))*np.clip((Y[:,None]-552)/8,0,1); g=np.maximum(np.maximum(poly(GL[0]),poly(GL[1])),poly(BR,2.)*.86)
    # the arms of the frame are black on skin or on nothing: as much of them as it is darker than what is there without them
    Lb=b[0].mean(2)*b[1]+250*(1-b[1]); L=fg.mean(2)*a+250*(1-a); t=np.clip((Lb-L-18)/np.maximum(Lb-46,30),0,1)*np.maximum(poly(TM[0],1.),poly(TM[1],1.))*np.clip((150-L)/45,0,1); s1=cv2.morphologyEx((t>.45).astype('uint8'),cv2.MORPH_OPEN,el(7)); n,cc,st,_=cv2.connectedComponentsWithStats(s1); s1=np.isin(cc,[j for j in range(1,n) if st[j,4]>400]).astype('uint8'); t=np.minimum(np.maximum(t,cv2.GaussianBlur(s1.astype('f4'),(0,0),1.)),np.clip(cv2.GaussianBlur(cv2.dilate(s1,el(3)).astype('f4'),(0,0),1.1)*1.05,0,1)); tc=np.where((t>.02)[...,None],(fg*a[...,None]+250*(1-a[...,None])-(1-t[...,None])*(b[0]*b[1][...,None]+250*(1-b[1][...,None])))/np.maximum(t,.12)[...,None],fg).clip(0,70)
    q=np.maximum(h,g)*a; A=np.maximum(q,t); return np.where((t>q)[...,None],tc,fg).astype('f4'),A.astype('f4')
def over(L,B):
    a=L[1]+B[1]*(1-L[1]); p=L[0]*L[1][...,None]+B[0]*(B[1]*(1-L[1]))[...,None]; return p/np.maximum(a,1e-3)[...,None],a
def blur(L,dx,dy):
    n=int(np.hypot(dx,dy))
    if n<2: return L
    k=np.zeros((2*n+3,2*n+3),'f4'); c=n+1; cv2.line(k,(int(round(c-dx/2)),int(round(c-dy/2))),(int(round(c+dx/2)),int(round(c+dy/2))),1.,1,cv2.LINE_AA); k/=k.sum(); p=cv2.filter2D(L[0]*L[1][...,None],-1,k,borderType=cv2.BORDER_CONSTANT); a=cv2.filter2D(L[1],-1,k,borderType=cv2.BORDER_CONSTANT); return p/np.maximum(a,1e-3)[...,None],a
