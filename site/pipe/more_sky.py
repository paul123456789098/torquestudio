# the first screen gets more sky: the same evening, the same lens, only the frame is taller. the sky over the frame is read from the panorama the scene was lit with
import sys; from assets import *; from night import rot; from steady import layers
import OpenEXR
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'
_S=None
def sky_dir(d):
    global _S
    if _S is None:
        with OpenEXR.File('/home/claude/work/film/sky_sunset.exr') as f: _S=np.asarray(f.channels()['RGB'].pixels).astype('f')
    H,W=_S.shape[:2]; az=np.degrees(np.arctan2(d[...,1],d[...,0])); el=np.degrees(np.arcsin(np.clip(d[...,2],-1,1))); u=((180-az)%360)/360*W-.5; v=(90-el)/180*H-.5
    S=np.concatenate([_S[:,-8:],_S,_S[:,:8]],1); return cv2.remap(S,(u+8).astype('f'),v.astype('f'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def dirs(c,W,rows,H):
    # lines of sight through pixels of a frame W by H, for any rows, also above it
    t=18/c[7]; x=((np.arange(W)+.5)/W*2-1)*t; y=(1-(rows+.5)/H*2)*t*H/W; X,Y=np.meshgrid(x,y); D=np.stack([X,Y,-np.ones_like(X)],-1)@rot(c[3:7]); return D/np.linalg.norm(D,axis=-1,keepdims=True)
def up(name,f,frame,W=2560,H=1400,above=1700,over=110,out=2048,q=84,hz=None,lift=1.6):
    # the piece of sky over a frame, printed exactly like the frame, with a little of the frame itself to join on
    cam=json.load(open(CAMS+'cam_b.json'))['cam'][f]; x,m=frame; x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA) if x.shape[1]!=W else x; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST) if m.shape[1]!=W else m
    s=sky_dir(dirs(cam,W,np.arange(-above,0),H)).astype('f')*.58; X=np.vstack([s,x]); M_=np.vstack([np.ones_like(s[...,0]),m]); G_=F.glare(F.air(X,M_,AIR,.5,206,hz=hz) if hz is not None else X,M_); xx=(np.arange(W,dtype='f')+.5)/W-.5; vg=lambda yy:1-.32*np.clip(xx[None]**2*3.3+yy[:,None]**2,0,1)**1.1*1.5; q_=(np.arange(H+above,dtype='f')+.5-above)/H-.5; open_=np.ones((H+above,1),'f') if not lift else 1; k_=vg(np.maximum(q_,-.5)*np.where(q_<-.5,np.clip(1-(-.5-q_)*lift,0,1),1))/vg(q_); y=F.film(G_*k_[...,None],EVB,frame=(above,H)); y0=F.film(F.glare(F.air(x,m,AIR,.5,206,hz=hz) if hz is not None else F.air(x,m,AIR,.5,206),m),EVB)
    a=y[above:above+over]; b=y0[:over]; w=m[:over]>.995; print(name,'joint: difference',np.round(np.abs(a-b)[w].mean()*255,2),'levels, at the edge',np.round(np.abs(y[above-1]-y0[0])[w[0]].mean()*255,2)); np.save('/home/claude/work/film/'+name+'.npy',y[:above].astype('f2')); z=y[:above+over]; z[above:above+over]=np.where(w[...,None],b,z[above:above+over]); h=round((above+over)*out/W); z=cv2.resize(z,(out,h),interpolation=cv2.INTER_AREA); cv2.imwrite(OUT+name+'.webp',F.u8(z,3)[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q]); cv2.imwrite('/tmp/'+name+'.jpg',np.vstack([(z*255).astype('uint8'),cv2.resize(F.u8(y0[over:],1),(out,round((H-over)*out/W)),interpolation=cv2.INTER_AREA)])[:,:,::-1],[1,88])
    v0=-above/H; v1=over/H; r=[18/cam[7],W/H,1/(v1-v0),-v0/(v1-v0)]; print(name,os.path.getsize(OUT+name+'.webp')//1000,'KB',np.round(r,4)); return dict(f=f,r=[round(float(q),6) for q in r])
if __name__=='__main__':
    hz=np.load('/tmp/hzA.npy'); a,n,m=layers(U+'AP_-120.exr'); n=np.minimum(n,4*a+.3); P=np.maximum(a+(n-a)*.35,0); o={}
    o['up_a']=up('up_a',0,(P,m),hz=hz); x,m=F.load(U+'B_0216.exr'); o['up_b']=up('up_b',216,(x,m)); meta=json.load(open(MP)); meta['up']=o; json.dump(meta,open(MP,'w'),separators=(',',':')); print(o)
