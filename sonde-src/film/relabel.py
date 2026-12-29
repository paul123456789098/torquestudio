# the name on the pulled server sits higher and smaller, so the tail of its g is whole. The side faces the lens squarely, so this is a flat move:
# paint and print keep the light they had in every layer. relabel.py <old> <result>
import sys,numpy as np,cv2,OpenEXR,shutil,os
sys.path.insert(0,'/home/claude/work/film'); from pack import parts,OUT
from PIL import Image,ImageDraw,ImageFont
old,res=sys.argv[1:3]; A=parts(old); K=A['key']; Y0,Y1,X0,X1=1186,1301,800,1235; k=K[Y0:Y1,X0:X1]
r=k[...,1]/np.maximum(k[...,0],1e-6); lo,hi=np.percentile(r,20),np.percentile(r,99); m=np.clip((r-lo)/(hi-lo),0,1); print('paint',lo,'print',hi)
ink=cv2.erode((m>.93).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); any_=cv2.dilate(np.roll((m>.05).astype(np.uint8),(1,1),(0,1)),np.ones((11,11),np.uint8)).astype(np.float32); paint=1-any_; paint[-2:]=0; paint[:2]=0
yy=np.arange(Y0,Y1)[:,None]; name=any_*(yy>1230)*((lambda x:(x>834)&(x<1162))(np.arange(X0,X1)[None]))
def field(a,w,S):
    o=None
    for s in S:
        n=cv2.GaussianBlur(a*w[...,None],(0,0),s,borderType=cv2.BORDER_REFLECT); d=cv2.GaussianBlur(w,(0,0),s,borderType=cv2.BORDER_REFLECT)[...,None]; q=n/np.maximum(d,1e-6); c=np.clip(d/.18,0,1)
        o=q if o is None else o*(1-c)+q*c
    return o
# the new name
Q=16; asc=41.; f=ImageFont.truetype('/home/claude/work/film/SG600.ttf',1000); b=f.getbbox('l',anchor='ls'); size=asc*Q/(-b[1]/1000); f=ImageFont.truetype('/home/claude/work/film/SG600.ttf',round(size)); W=f.getlength('ledger-db')/Q; x=(846+1145)/2-W/2-X0; y=1276.-Y0
im=Image.new('L',((X1-X0)*Q,(Y1-Y0)*Q),0); ImageDraw.Draw(im).text((x*Q,y*Q),'ledger-db',fill=255,font=f,anchor='ls'); t=cv2.resize(np.asarray(im,np.float32)/255,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); t=cv2.GaussianBlur(t,(0,0),.62); ys=np.where(t.max(1)>.5)[0]; xs=np.where(t.max(0)>.5)[0]; print('name: rows',ys[0]+Y0,ys[-1]+Y0,'cols',xs[0]+X0,xs[-1]+X0,'panel ends',Y1)
H=[]; f_=lambda c:np.ascontiguousarray(c.astype(np.float16))
for n,a in A.items():
    if a.ndim==3 and a.shape[2]==3:
        a=a.copy(); c=a[Y0:Y1,X0:X1]; P=field(c,paint,(22.,9.,4.5)); I=field(c,ink,(60.,26.,12.)); e=cv2.GaussianBlur(name,(0,0),.9)[...,None]; e=np.where(name[...,None]>0,1.,e); q=c*(1-e)+P*e; s=np.roll(cv2.GaussianBlur(t,(0,0),.8),(1,1),(0,1))[...,None]*.16; q=q*(1-s*(1-t[...,None])); a[Y0:Y1,X0:X1]=q*(1-t[...,None])+I*t[...,None]
        for y_ in range(Y1-1,Y1+3): u=np.linspace(0,1,64)[:,None]; a[y_,924:988]=a[y_,916:924].mean(0)*(1-u)+a[y_,988:996].mean(0)*u if y_>=Y1 else a[y_,924:988]
    H.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{n+'.V':f_(a)} if a.ndim==2 else {n+'.'+c:f_(a[...,i]) for i,c in enumerate('RGB')},n)); A[n]=a
OpenEXR.File(H).write(OUT+res+'.exr')
for x_ in('.json','_z.exr'): shutil.copyfile(OUT+old+x_,OUT+res+x_)
r=A['key'][1170:1320,820:1180]; g=np.clip(r/np.percentile(r,99.5),0,1)**(1/2.2); r=(A['night']+A['z5'])[1170:1320,820:1180]; g2=np.clip(r/np.percentile(r,99.5),0,1)**(1/2.2); cv2.imwrite('/tmp/st/lab1.png',cv2.resize((np.vstack([g,g2])[...,::-1]*255).astype(np.uint8),None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)); print(res,'ok')
