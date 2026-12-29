# the distance maps once more, for the one file: read back exactly from the kept frames, cleaned where the eye has nothing to gain, written with calmer teeth
import sys,subprocess,numpy as np,cv2,json
DW,DH=1024,560
def q_of(b,dw,nf=16):
    a=b[:,:dw,0]/255.; bl=b[:,:dw,2]/255.; t=b[:,dw:2*dw,0]/255.; x=a*nf; u=.5-.5*t; v=.5+.5*t; q1=np.round(x-u)+u; q2=np.round(x-v)+v; k1=np.abs(q1-x)*12; k2=np.abs(q2-x)*12
    z=(bl-a)/.6; w=a<.39; f=lambda q:np.minimum(np.abs(np.abs(2*np.mod(q+.25,1)-1)-z),.4)*7*w; k1=k1+f(q1); k2=k2+f(q2); g=np.where(k1<k2,q1,q2)/nf; g=np.where(np.abs(g-a)>.013,a,g); return np.where(a<.030,0,g).astype('f')
def back(q,nf):
    c=np.clip(q*255+.5,0,255).astype('uint8'); t=np.abs(2*np.mod(q*nf,1)-1); z=np.abs(2*np.mod(q*nf+.25,1)-1); far=q<.001; t=np.where(far,1,t); z=np.where(far|(c>=99),0,z); y=c.astype('f'); k=np.stack([y,y-15.45*z,y+153*z],-1); o=np.zeros((q.shape[0],q.shape[1]*2,3),'uint8'); w=q.shape[1]; o[:,:w]=np.clip(k+.5,0,255); o[:,w:]=np.clip(t*255+.5,0,255)[...,None]; return o
def night(q):
    # what is far: the sky and the stand, seen through the net and the rain, without either. the net was never nearer than the stand in this map, so nothing is lost
    near=q>.135; e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); f=np.where(near,-1,q).astype('f')
    for _ in range(8):
        h=f<0
        if not h.any(): break
        f=np.where(h,cv2.dilate(f,e),f)
    f=np.maximum(f,0); m=(np.clip(f/.2,0,1)*255+.5).astype('uint8'); m=cv2.medianBlur(cv2.medianBlur(m,31),31); st=(m/255*.2)>.062; st=cv2.medianBlur(st.astype('uint8'),21)>0; w=(st&(f>.066)&(np.abs(f-m/255*.2)<.012)).astype('f'); s=cv2.GaussianBlur(f*w,(0,0),6)/np.maximum(cv2.GaussianBlur(w,(0,0),6),1e-3); s=np.where(cv2.GaussianBlur(w,(0,0),6)>.02,s,m/255*.2); far=np.where(st,s,0)
    n=cv2.medianBlur(cv2.medianBlur(q.astype('f'),5),5); return np.where(near&(n>.135),n,np.where(near,q,far)).astype('f')
def frames(p,dw,dh,y):
    c=subprocess.Popen(['ffmpeg','-loglevel','error','-i',p,'-vf',f'crop={2*dw}:{dh}:0:{y},format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
    while True:
        b=c.stdout.read(2*dw*dh*3)
        if len(b)<2*dw*dh*3: break
        yield np.frombuffer(b,'u1').reshape(dh,2*dw,3)
if __name__=='__main__':
    src,out,nf,mode=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{2*DW}x{DH}','-r','24','-i','-','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-g','1','-an',out],stdin=subprocess.PIPE)
    for b in frames(src,DW,DH,1128):
        q=q_of(b.astype('f'),DW)
        if mode=='night': q=night(q)
        p.stdin.write(back(q,nf).tobytes())
    p.stdin.close(); p.wait(); print(out,'ok')
