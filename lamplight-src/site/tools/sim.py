# offline check of the light mix: same maths as the site shader
import OpenEXR, numpy as np, json, sys, cv2
def load(p):
    f=OpenEXR.File(p,separate_channels=True); return {k:v.pixels for q in f.parts for k,v in q.channels.items()}
def grp(c,n): return np.stack([c[f'{n}.{x}'] for x in 'RGB'],-1).astype(np.float32)
A1=np.array([[0.856627153315983,0.0951212405381588,0.0482516061458583],[0.137318972929847,0.761241990602591,0.101439036467562],[0.11189821299995,0.0767994186031903,0.811302368396859]])
A2=np.array([[1.1271005818144368,-0.11060664309660323,-0.016493938717834573],[-0.1413297634984383,1.157823702216272,-0.016493938717834257],[-0.14132976349843826,-0.11060664309660294,1.2519364065950405]])
R1=np.array([[0.6274,0.3293,0.0433],[0.0691,0.9195,0.0113],[0.0164,0.0880,0.8956]]); R2=np.array([[1.6605,-0.5876,-0.0728],[-0.1246,1.1329,-0.0083],[-0.0182,-0.1006,1.1187]])
def agx(c,exp=1.0):
    x=np.maximum(c*exp,0)@R1.T@A1.T; x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/(4.026069+12.47393),0,1); x2=x*x; x4=x2*x2
    y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; y=y@A2.T; y=np.maximum(y,0)**2.2; y=y@R2.T; y=np.clip(y,0,1); return np.where(y<.0031308,y*12.92,1.055*np.maximum(y,1e-9)**(1/2.4)-.055)
def world(z,cam):
    H,W=z.shape; m=np.array(cam['m']); t=np.tan(cam['angle']/2); x=((np.arange(W)+.5)/W*2-1)*t*W/H; y=(1-(np.arange(H)+.5)/H*2)*t; X,Y=np.meshgrid(x,y); P=np.stack([X*z,Y*z,-z,np.ones_like(z)],-1); return (P@m.T)[...,:3]
def art(name): 
    a=cv2.imread(f'/home/claude/work/blend/tex/g_{name}.jpg')[:,:,::-1].astype(np.float32)/255; return np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
def cookie(P,lamp,yaw,pitch,hw,img,warm=(1,.62,.30),leak=.055):
    d=P-np.array(lamp); y,p=np.radians(yaw),np.radians(pitch); f=np.array([np.sin(y)*np.cos(p),np.cos(y)*np.cos(p),np.sin(p)]); r=np.array([np.cos(y),-np.sin(y),0]); u=np.cross(r,f)
    df=d@f; px=(d@r)/np.maximum(df,1e-4)/hw; py=(d@u)/np.maximum(df,1e-4)/(hw/1.5); ok=(df>0)&(abs(px)<1)&(abs(py)<1)
    H,W=img.shape[:2]; s=cv2.remap(img,((px+1)/2*W-.5).astype(np.float32),((1-py)/2*H-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    ed=np.clip((1-abs(px))/.02,0,1)*np.clip((1-abs(py))/.03,0,1); c3=abs(((px+1)*1.5)%1-.5); bars=np.clip((.5-c3)/.012,0,1)
    c=s*(ok*ed*bars)[...,None]; w=np.array(warm); return c+leak*w*(1-(ok*ed)[...,None]*.6)
if __name__=='__main__':
    st=sys.argv[1]; d='/tmp/pv/'; a=load(d+st+'_s.exr'); w=load(d+st+'_w.exr'); cam=json.load(open(d+st+'_cam.json'))
    amb,pr,sg=grp(a,'amb'),grp(a,'prac'),grp(a,'sign'); wd,wi=grp(w,'wd'),grp(w,'wi'); z=a['z.V'] if 'z.V' in a else a[[k for k in a if k.startswith('z')][0]]
    print('levels amb %.4f prac %.4f sign %.4f wd %.4f wi %.4f'%tuple(float(np.median(q)) for q in (amb,pr,sg,wd,wi)), 'z',z.min(),np.median(z))
    P=world(np.minimum(z,200),cam); rows=[]
    yaw=float(sys.argv[2]); pit=float(sys.argv[3]); hw=float(sys.argv[4]); kl=float(sys.argv[5])
    for g in sys.argv[6:]:
        im=art(g); c=cookie(P,(0,0,1.76),yaw,pit,hw,im); av=im.mean((0,1))
        d2=((P-np.array([0,0,1.76]))**2).sum(-1,keepdims=True); comp=np.clip(d2/90,0.05,6)**.75
        col=amb*.9+pr*.55+sg+kl*(wd*comp*c*2.4+wi*(av*1.2+.03)*np.clip(comp,0,2))
        rows.append(np.clip(agx(col,4.2)*255,0,255).astype(np.uint8)[:,:,::-1])
    base=np.clip(agx(amb*.9+pr*.55+sg,4.2)*255,0,255).astype(np.uint8)[:,:,::-1]
    cv2.imwrite(d+st+'_sim.jpg',np.vstack([base]+rows),[cv2.IMWRITE_JPEG_QUALITY,90])
